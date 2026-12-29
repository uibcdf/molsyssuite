"""Check PyUnitWizard in the running client or audit member manifests offline."""

from __future__ import annotations

import argparse
import hashlib
import importlib
import importlib.metadata
import json
import subprocess
import sys
import tomllib
from datetime import UTC, datetime
from pathlib import Path
from urllib.parse import unquote, urlsplit

from packaging.requirements import Requirement
from packaging.specifiers import SpecifierSet
from packaging.utils import canonicalize_name
from packaging.version import Version

ROOT = Path(__file__).resolve().parents[2]
PROVIDER = "pyunitwizard"


def _policy() -> dict:
    return tomllib.loads((ROOT / "suite.toml").read_text(encoding="utf-8"))


def _minimum(policy: dict) -> Version:
    return Version(policy["policies"]["quantity-boundaries"]["pyunitwizard-minimum"])


def _editable_source(url: str, origin: Path) -> dict:
    """Read the checkout behind the PEP 610 origin without refreshing its stamp."""
    from versioningit import get_version
    from versioningit.errors import Error

    parsed = urlsplit(url)
    if (
        parsed.scheme != "file"
        or parsed.netloc not in {"", "localhost"}
        or not parsed.path.startswith("/")
        or parsed.query
        or parsed.fragment
    ):
        raise ValueError("expected a local editable directory URL")
    root = Path(unquote(parsed.path)).resolve(strict=True)
    if origin not in (
        root / PROVIDER / "__init__.py",
        root / "src" / PROVIDER / "__init__.py",
    ):
        raise ValueError("import does not match the editable directory")
    top, head = subprocess.check_output(
        ["git", "rev-parse", "--show-toplevel", "HEAD"],
        cwd=root,
        text=True,
        stderr=subprocess.PIPE,
        timeout=10,
    ).splitlines()
    if Path(top).resolve() != root:
        raise ValueError("editable directory is not its own Git checkout")
    try:
        version = get_version(root, write=False, fallback=False)
    except Error as error:
        raise ValueError(f"cannot determine editable version: {error}") from error
    return {"commit": head, "source_version": version}


def _production_record(origin: Path) -> dict:
    """Match the import to the single local Conda record for the candidate profile."""
    prefix = Path(sys.prefix).resolve()
    if not origin.is_relative_to(prefix):
        raise ValueError("production import is outside this Python prefix")
    records = [
        json.loads(path.read_text(encoding="utf-8"))
        for path in (prefix / "conda-meta").glob("pyunitwizard-*.json")
    ]
    matches = [record for record in records if record["name"] == PROVIDER]
    if len(matches) != 1:
        raise ValueError("production requires exactly one PyUnitWizard Conda record")
    record = matches[0]
    version, build, subdir = record["version"], record["build"], record["subdir"]
    base = f"https://conda.anaconda.org/uibcdf/{subdir}/pyunitwizard-{version}-{build}"
    if subdir not in {"noarch", "linux-64"} or record["url"] not in {
        base + ".conda",
        base + ".tar.bz2",
    }:
        raise ValueError("expected a main-channel uibcdf build for this profile")
    files = record.get("files")
    if (
        not isinstance(files, list)
        or origin.relative_to(prefix).as_posix() not in files
    ):
        raise ValueError("PyUnitWizard Conda record does not list the loaded file")
    return {"conda_version": version, "conda_build": build}


def runtime_report(*, production: bool = False) -> dict:
    """Inspect this interpreter, including a previously imported module in a kernel."""
    minimum = _minimum(_policy())
    errors = []
    result = {
        "minimum": str(minimum),
        "interpreter": sys.executable,
        "errors": errors,
    }
    try:
        module = importlib.import_module(PROVIDER)
        result["module_version"] = getattr(module, "__version__", None)
        origin = Path(module.__file__).resolve(strict=True)
        result["origin"] = str(origin)
        dist = importlib.metadata.distribution(PROVIDER)
        result["distribution_version"] = dist.version
        direct = json.loads(dist.read_text("direct_url.json") or "{}")
        editable = direct.get("dir_info", {}).get("editable", False)
        if not isinstance(editable, bool):
            raise TypeError("invalid editable flag")
        result["editable"] = editable
        if editable:
            if production:
                errors.append("production requires a non-editable installation")
            result.update(_editable_source(direct["url"], origin))
        else:
            expected = Path(dist.locate_file("pyunitwizard/__init__.py")).resolve()
            if origin != expected:
                errors.append("import does not match the installed distribution")
            if production:
                result.update(_production_record(origin))
    except (
        OSError,
        ImportError,
        AttributeError,
        KeyError,
        RuntimeError,
        TypeError,
        ValueError,
        subprocess.SubprocessError,
    ) as error:
        errors.append(f"cannot verify PyUnitWizard: {error}")

    versions = set()
    for field in (
        "module_version",
        "distribution_version",
        "source_version",
        "conda_version",
    ):
        if field not in result:
            continue
        raw = result[field]
        try:
            version = Version(raw)
        except (TypeError, ValueError):
            result[field] = None
            errors.append(f"unknown {field}: {raw!r}")
            continue
        versions.add(version)
        if version < minimum:
            errors.append(f"{field} {raw} is below {minimum}")
    if len(versions) > 1:
        errors.append("PyUnitWizard versions disagree")
    return result


def _declarations(project: dict, name: str, minimum: Version) -> list[dict]:
    # Keep suite-only tools out of the production interpreter.
    if __package__:
        from .dependency_constraints import release_range
    else:
        from dependency_constraints import release_range

    if canonicalize_name(project["name"]) != name:
        raise ValueError("unexpected project name")
    if {"dependencies", "optional-dependencies"}.intersection(
        project.get("dynamic", [])
    ):
        raise ValueError("dynamic dependencies need review")
    groups = {"required": project.get("dependencies", [])}
    for extra, items in project.get("optional-dependencies", {}).items():
        groups[f"extra:{extra}"] = items
    records = []
    required = SpecifierSet()
    for scope, items in groups.items():
        if not isinstance(items, list):
            raise TypeError(f"invalid {scope} dependencies")
        matches = [
            req
            for req in map(Requirement, items)
            if canonicalize_name(req.name) == PROVIDER
        ]
        if not matches:
            continue
        if len(matches) != 1 or matches[0].marker or matches[0].url:
            raise ValueError(
                f"{scope} needs review for duplicate, conditional or URL requirements"
            )
        requirement = matches[0]
        # Activating an extra retains every unconditional base requirement.
        if scope == "required":
            required = requirement.specifier
        lo, _, hi, closed = release_range(required & requirement.specifier)
        if hi is not None and (hi < minimum or (hi == minimum and not closed)):
            state = "incompatible"
        elif lo is None or lo < minimum:
            state = "allows-older"
        else:
            state = "covered"
        records.append(
            {"scope": scope, "requirement": str(requirement), "state": state}
        )
    return records


def manifest_report(workspace: Path) -> dict:
    """Inspect registered clients without importing them or inferring runtime adoption."""
    if __package__:
        from .check_vendored_guides import _workspace_repository
    else:
        from check_vendored_guides import _workspace_repository

    policy = _policy()
    minimum = _minimum(policy)
    other = policy["policies"]["quantity-boundaries"]["pyunitwizard-other-uses"]
    expected = {}
    for edge in policy["dependency-graph"]["edges"]:
        if edge["provider"] == PROVIDER and edge["kind"] == "runtime":
            scopes = {f"extra:{extra}" for extra in edge.get("extras", [])}
            if not edge["optional"]:
                scopes.add("required")
            expected[edge["consumer"]] = scopes
    today = datetime.now(UTC).date()
    exceptions = {
        item["repository"]: item["issue"]
        for item in policy.get("dependency-manifest-exceptions", [])
        if item.get("missing-only") and item["expires-on"] >= today
    }
    members = {}
    for member in policy["members"]:
        name, repo = member["name"], member["repository"]
        if name == PROVIDER:
            continue
        row = {"declarations": [], "other_use": other.get(name)}
        members[name] = row
        if "python-package" not in member["capabilities"]:
            row["state"] = "outside-python-profile"
            continue
        root = _workspace_repository(workspace, repo)
        path = root / "pyproject.toml"
        if repo in exceptions and root.is_dir() and not path.exists():
            row.update(state="manifest-exception", issue=exceptions[repo])
            continue
        try:
            content = path.read_bytes()
            row["sha256"] = hashlib.sha256(content).hexdigest()
            project = tomllib.loads(content.decode("utf-8"))["project"]
            records = _declarations(project, name, minimum)
            row["declarations"] = records
            if repo in exceptions:
                raise ValueError("manifest present, retire the missing-only exception")
            if {d["scope"] for d in records} != expected.get(name, set()):
                raise ValueError("PyUnitWizard scopes differ from the dependency graph")
            states = {d["state"] for d in records}
            row["state"] = next(
                (s for s in ("incompatible", "allows-older", "covered") if s in states),
                "not-declared",
            )
        except (OSError, KeyError, ValueError, TypeError, AttributeError) as error:
            row.update(state="review", reason=str(error))
    failed = [
        name
        for name, row in members.items()
        if row["state"] in {"allows-older", "incompatible", "review"}
    ]
    return {"minimum": str(minimum), "members": members, "needs_attention": failed}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    runtime = commands.add_parser("runtime", help="inspect this interpreter")
    runtime.add_argument(
        "--production",
        action="store_true",
        help="require the suite production profile's installed uibcdf Conda package",
    )
    manifests = commands.add_parser(
        "manifests", help="inspect sibling pyproject.toml files"
    )
    manifests.add_argument("workspace", type=Path)
    args = parser.parse_args()
    if args.command == "runtime":
        result = runtime_report(production=args.production)
        failed = result["errors"]
    else:
        result = manifest_report(args.workspace)
        failed = result["needs_attention"]
    print(json.dumps(result, indent=2))
    return int(bool(failed))


if __name__ == "__main__":
    raise SystemExit(main())
