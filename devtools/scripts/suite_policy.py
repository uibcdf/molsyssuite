"""Load MolSysSuite-owned member policy without fetching MOLI."""

from __future__ import annotations

import copy
import re
import subprocess
import tomllib
from datetime import UTC, date, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
POLICY_CALLER_PREFIX = (
    "uibcdf/molsyssuite/.github/workflows/check-python-repository.yaml@"
)
TYPESCRIPT_CALLER_PREFIX = (
    "uibcdf/molsyssuite/.github/workflows/check-typescript-repository.yaml@"
)


REVIEW_ISSUE = re.compile(
    r"(?:uibcdf/(?P<github>[A-Za-z0-9_.-]+)#|"
    r"https://git\.uibcdf\.org/MolI/(?P<forgejo>[A-Za-z0-9_.-]+)/issues/)"
    r"[1-9][0-9]*"
)


def review_issue_repository(issue: str) -> str | None:
    """Resolve ownership from the historical shorthand or exact internal issue URL."""
    match = REVIEW_ISSUE.fullmatch(issue)
    if match is None:
        return None
    return "uibcdf/" + (match["github"] or match["forgejo"]).lower()


def required_policy_callers(member: dict) -> tuple[str, ...]:
    """Select real gate kinds from capabilities, preserving the umbrella route."""
    caps = member.get("capabilities", [])
    if "typescript-package" in caps:
        return (
            (TYPESCRIPT_CALLER_PREFIX, POLICY_CALLER_PREFIX)
            if "python-package" in caps
            else (TYPESCRIPT_CALLER_PREFIX,)
        )
    return (POLICY_CALLER_PREFIX,)


def requires_latest_policy(policy: dict) -> bool:
    """Read the live adoption rule without changing frozen compatibility lists."""
    return (
        policy.get("policies", {})
        .get("adoption-lifecycle", {})
        .get("require-latest-policy", False)
        is True
    )


def policy_caller_releases(
    documents: list[str],
    *,
    prefixes: tuple[str, ...] | None = None,
    admission_sha: str | None = None,
) -> list[str]:
    """Read reusable-job calls and optionally verify each job's admission input."""
    import yaml

    class UniqueLoader(yaml.BaseLoader):
        pass

    def mapping(loader, node):
        result = {}
        for key_node, value_node in node.value:
            key = loader.construct_object(key_node)
            if key in result:
                raise ValueError("ambiguous duplicate workflow key")
            result[key] = loader.construct_object(value_node)
        return result

    UniqueLoader.add_constructor(
        yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, mapping
    )
    prefixes = prefixes or (
        POLICY_CALLER_PREFIX,
        TYPESCRIPT_CALLER_PREFIX,
    )
    releases = set()
    for text in documents:
        try:
            document = yaml.load(text, Loader=UniqueLoader)
        except yaml.YAMLError as error:
            raise ValueError("workflow YAML could not be inspected") from error
        if document is None:
            continue
        if not isinstance(document, dict) or not isinstance(
            document.get("jobs", {}), dict
        ):
            raise TypeError("workflow jobs must be a mapping")
        for job in document.get("jobs", {}).values():
            if not isinstance(job, dict):
                raise TypeError("workflow job must be a mapping")
            uses = job.get("uses", "")
            if not isinstance(uses, str):
                continue
            for prefix in prefixes:
                if not uses.startswith(prefix):
                    continue
                inputs = job.get("with")
                if admission_sha is not None and (
                    not isinstance(inputs, dict)
                    or inputs.get("admission_sha") != admission_sha
                ):
                    raise ValueError(
                        f"{uses} has a missing or different with.admission_sha "
                        f"for the audited commit {admission_sha}"
                    )
                releases.add(uses.removeprefix(prefix))
    return sorted(releases)


def active_policy_exception(policy: dict, repository: str) -> dict | None:
    """Receive one complete, unexpired owner exception; ambiguity fails closed."""
    matches = [
        item
        for item in policy.get("adoption-exceptions", [])
        if item.get("kind") == "policy"
        and item.get("item") == "policy-caller"
        and item.get("repository") == repository
    ]
    if len(matches) != 1:
        return None
    item = matches[0]
    try:
        expires = date.fromisoformat(str(item.get("expires-on", "")))
    except ValueError:
        return None
    if (
        expires < datetime.now(UTC).date()
        or not re.fullmatch(
            r"uibcdf/[A-Za-z0-9_.-]+#[1-9][0-9]*", str(item.get("issue", ""))
        )
        or not str(item.get("reason", "")).strip()
        or not str(item.get("removal-condition", "")).strip()
    ):
        return None
    return item


def latest_policy_mismatch(
    policy: dict,
    repository: str,
    documents: list[str],
    *,
    admission_sha: str | None = None,
) -> str:
    """Return an adoption failure independently of older capability compatibility."""
    if not requires_latest_policy(policy):
        return ""
    try:
        releases = policy_caller_releases(documents, admission_sha=admission_sha)
    except (TypeError, ValueError) as error:
        return str(error)
    expected = str(policy["governance"]["policy-release"])
    member = next(
        (m for m in policy.get("members", []) if m["repository"] == repository), {}
    )
    kinds_current = all(
        policy_caller_releases(documents, prefixes=(prefix,)) == [expected]
        for prefix in required_policy_callers(member)
    )
    if (releases == [expected] and kinds_current) or active_policy_exception(
        policy, repository
    ):
        return ""
    return f"adopt latest published policy {expected}; observed {','.join(releases) or '<missing>'}"


def _require_central_origin(root: Path) -> None:
    """Require the official Forgejo repository or its historical GitHub equivalent."""
    origin = (
        subprocess.check_output(
            ["git", "-C", str(root), "remote", "get-url", "origin"],
            text=True,
            stderr=subprocess.PIPE,
            timeout=30,
        )
        .strip()
        .casefold()
        .removesuffix(".git")
    )
    if origin not in {
        "https://git.uibcdf.org/moli/molsyssuite",
        "ssh://git@git.uibcdf.org:2222/moli/molsyssuite",
        "ssh://git@192.168.0.100:2222/moli/molsyssuite",
        "https://github.com/uibcdf/molsyssuite",
        "git@github.com:uibcdf/molsyssuite",
        "ssh://git@github.com/uibcdf/molsyssuite",
    }:
        raise ValueError("origin must point to the central MolSysSuite repository")


def published_policy_target() -> dict[str, str]:
    """Resolve immutable policy tags from the central checkout's origin."""
    _require_central_origin(ROOT)
    completed = subprocess.run(
        [
            "git",
            "-C",
            str(ROOT),
            "ls-remote",
            "--tags",
            "origin",
            "refs/tags/policy-v*",
        ],
        capture_output=True,
        text=True,
        timeout=60,
        check=True,
    )
    refs = {}
    for line in completed.stdout.splitlines():
        fields = line.split()
        if len(fields) != 2 or not re.fullmatch(r"[0-9a-f]{40}", fields[0]):
            raise ValueError("invalid published policy reference response")
        sha, ref = fields
        if ref in refs:
            raise ValueError("duplicate published policy reference")
        refs[ref] = sha
    versions = {}
    for ref in refs:
        match = re.fullmatch(r"refs/tags/(policy-v([0-9]+)\.([0-9]+)\.([0-9]+))", ref)
        if match:
            versions[tuple(map(int, match.groups()[1:]))] = match.group(1)
    if not versions:
        raise ValueError("no published policy tags observed")
    release = versions[max(versions)]
    ref = "refs/tags/" + release
    return {
        "release": release,
        "tag_sha": refs[ref],
        "commit": refs.get(ref + "^{}", refs[ref]),
    }


MEMBER_POLICIES = {
    "repository-badges": (),
    "python": ("requires-python", "development-version", "ci-versions"),
    "python-ci": (
        "review-table",
        "routine-python",
        "routine-events",
        "routine-os",
        "pull-request-test-level",
        "skip-ci-recovery",
        "full-matrix-frequency",
        "full-matrix-os",
        "baseline-os",
        "optional-os",
        "claimed-non-linux-frequency",
        "release-installed-matrix",
        "manual-dispatch",
    ),
    "python-quality": (
        "formatter",
        "linter",
        "test-runner",
        "ruff-version",
        "target-version",
        "required-lint-rules",
    ),
    "python-support-libraries": ("libraries", "review-field"),
    "python-developer-tools": ("tools", "review-field"),
    "python-distribution": (
        "primary-public-channel",
        "third-party-channel",
        "pypi-route",
        "review-field",
    ),
    "release-version": ("format", "pattern", "public-prereleases"),
    "zenodo-archival": (),
}


def effective_registry(suite: dict[str, object]) -> dict[str, object]:
    """Return the suite's normative member registry with derived parser values."""

    effective = copy.deepcopy(suite)
    governance = effective["governance"]
    owner = governance["repository"]
    if governance.get("engineering-baseline-owner") != owner:
        raise ValueError(
            "suite.toml: MolSysSuite must own its member engineering baseline"
        )
    policies = effective["policies"]
    if any(
        "typescript-package" in member.get("capabilities", [])
        for member in effective.get("members", [])
    ):
        typed = policies.get("typescript", {})
        if typed.get("owner") != owner or any(
            not typed.get(key)
            for key in ("node", "typescript", "prettier", "validator", "starter")
        ):
            raise ValueError(
                "suite.toml: TypeScript capability requires its consumed owned engineering profile"
            )
    for name, required in MEMBER_POLICIES.items():
        policy = policies[name]
        if policy.get("owner") != owner:
            raise ValueError(f"suite.toml: {name} must be owned by {owner}")
        if any(
            key in policy for key in ("inheritance", "upstream-policy", "suite-profile")
        ):
            raise ValueError(
                f"suite.toml: {name} still delegates member policy to MOLI"
            )
        missing = [key for key in required if key not in policy]
        if missing:
            raise ValueError(
                f"suite.toml: {name} lacks local values: {', '.join(missing)}"
            )

    transition = policies["python"].get("transition", {})
    for key in ("target-requires-python", "target-ci-versions"):
        if key not in transition:
            raise ValueError(f"suite.toml: python.transition lacks local {key}")

    release = policies["release-version"]
    pattern = release["pattern"]
    if (
        not isinstance(pattern, str)
        or not pattern.startswith("^")
        or not pattern.endswith("$")
    ):
        raise ValueError("suite.toml: release-version pattern must be anchored")
    try:
        if re.fullmatch(pattern, "1.2.3") is None or re.fullmatch(pattern, "01.2.3"):
            raise ValueError(
                "suite.toml: release-version pattern must accept canonical X.Y.Z"
            )
    except re.error as error:
        raise ValueError("suite.toml: release-version pattern is invalid") from error
    release["versioningit-pattern"] = f"^(?P<version>{pattern[1:-1]})$"
    return effective


def load_effective_registry() -> dict[str, object]:
    suite = tomllib.loads((ROOT / "suite.toml").read_text(encoding="utf-8"))
    return effective_registry(suite)


def registry_at_commit(root: Path, commit: str) -> dict[str, object]:
    """Read committed registry data, never files or code from its working tree."""
    if re.fullmatch(r"[0-9a-f]{40}", commit) is None:
        raise ValueError("admission_sha must be a full lowercase 40-character commit")
    try:
        resolved = subprocess.check_output(
            ["git", "-C", str(root), "rev-parse", f"{commit}^{{commit}}"],
            text=True,
            stderr=subprocess.PIPE,
            timeout=30,
        ).strip()
        if resolved != commit:
            raise ValueError("admission identity is not the requested commit")
        text = subprocess.check_output(
            ["git", "-C", str(root), "show", f"{commit}:suite.toml"],
            text=True,
            stderr=subprocess.PIPE,
            timeout=30,
        )
        registry = tomllib.loads(text)
    except (subprocess.SubprocessError, tomllib.TOMLDecodeError) as error:
        raise ValueError("cannot read the committed admission registry") from error
    if registry.get("governance", {}).get("repository") != "uibcdf/molsyssuite":
        raise ValueError("admission registry must belong to uibcdf/molsyssuite")
    return registry


def registry_at_policy_tag(
    release: str, *, published: dict[str, str] | None = None
) -> dict:
    """Read only tagged registry data. Online callers supply the verified remote refs."""
    if re.fullmatch(r"policy-v[0-9]+\.[0-9]+\.[0-9]+", release) is None:
        raise ValueError("policy release must be a versioned policy tag")
    if published is not None and published["release"] != release:
        raise ValueError("registered target differs from latest published policy")
    ref = f"refs/tags/{release}"
    try:
        tag, commit = subprocess.check_output(
            ["git", "-C", str(ROOT), "rev-parse", ref, f"{ref}^{{commit}}"],
            text=True,
            stderr=subprocess.PIPE,
            timeout=30,
        ).splitlines()
    except subprocess.SubprocessError as error:
        raise ValueError(
            f"fetch the missing policy tag {release} before use"
        ) from error
    if published is not None and (tag, commit) != (
        published["tag_sha"],
        published["commit"],
    ):
        raise ValueError(f"local tag or commit differs from published {release}")
    policy = effective_registry(registry_at_commit(ROOT, commit))
    if policy["governance"]["policy-release"] != release:
        raise ValueError("published tag does not declare the requested policy release")
    return policy


def apply_admission(policy: dict, admission: dict, repository: str) -> dict:
    """Add only the requested identity/classification; keep all frozen rules."""
    wanted = repository.casefold()
    candidates = [
        row
        for row in admission.get("members", [])
        if str(row.get("repository", "")).casefold() == wanted
    ]
    if len(candidates) != 1:
        raise ValueError("admission must register the requested member exactly once")
    result = copy.deepcopy(policy)
    if any(str(row["repository"]).casefold() == wanted for row in policy["members"]):
        return result
    source = candidates[0]
    name = source.get("name")
    if (
        not isinstance(name, str)
        or re.fullmatch(r"[a-z][a-z0-9-]*", name) is None
        or wanted != f"uibcdf/{name}"
        or any(str(row["name"]).casefold() == name for row in policy["members"])
    ):
        raise ValueError("admission has an invalid or conflicting member identity")
    classification = policy["policies"]["member-classification"]
    row = {"name": name, "repository": f"uibcdf/{name}"}
    for key, vocabulary in (
        ("role", "roles"),
        ("membership", "memberships"),
        ("maturity", "maturities"),
        ("development-mode", "development-modes"),
    ):
        value = source.get(key)
        if not isinstance(value, str) or value not in classification[vocabulary]:
            raise ValueError(f"admission {key} is outside the frozen vocabulary")
        row[key] = value
    capabilities = source.get("capabilities")
    if (
        not isinstance(capabilities, list)
        or not capabilities
        or any(not isinstance(value, str) for value in capabilities)
        or len(capabilities) != len(set(capabilities))
        or any(value not in classification["capabilities"] for value in capabilities)
    ):
        raise ValueError("admission capabilities are outside the frozen vocabulary")
    row["capabilities"] = list(capabilities)
    result["members"].append(row)
    return result


def admission_at_commit(root: Path, commit: str) -> dict:
    """Require admission data from published central main history."""
    registry = registry_at_commit(root, commit)
    try:
        _require_central_origin(root)
        subprocess.run(
            [
                "git",
                "-C",
                str(root),
                "merge-base",
                "--is-ancestor",
                commit,
                "refs/remotes/origin/main",
            ],
            check=True,
            capture_output=True,
            timeout=30,
        )
    except subprocess.SubprocessError as error:
        raise ValueError(
            "admission commit must be published in central main history; fetch that history"
        ) from error
    return registry
