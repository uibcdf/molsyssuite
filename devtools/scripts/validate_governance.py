"""Validate MolSysSuite governance records without network access."""

from __future__ import annotations

import re
import sys
import tomllib
from pathlib import Path

if not __package__:  # Resolve this checkout before any installed devtools package.
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

try:
    from devtools.scripts import (
        adoption_status,
        agent_instructions,
        audit_zenodo,
        dependency_graph,
        devguide_index,
        python_ci_status,
        python_distribution_status,
        python_ecosystem_status,
        suite_policy,
    )
    from devtools.scripts.devguide_reports import ROOT, validate_all
except ImportError:
    import adoption_status
    import agent_instructions
    import audit_zenodo
    import dependency_graph
    import devguide_index
    import python_ci_status
    import python_distribution_status
    import python_ecosystem_status
    import suite_policy
    from devguide_reports import ROOT, validate_all


def _member_reviews(members: set[str], inventory: Path) -> tuple[dict, list[str]]:
    """Load one review per registered member and report registry drift."""
    try:
        records = tomllib.loads(inventory.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        return {}, [f"{inventory.name}: cannot read review inventory: {error}"]

    errors = []
    for name in sorted(members - records.keys()):
        errors.append(f"{inventory.name}: missing review for {name}")
    for name in sorted(records.keys() - members):
        errors.append(f"{inventory.name}: unregistered member {name}")
    return {name: records[name] for name in sorted(members & records.keys())}, errors


def _development_data_findings(members: set[str], inventory: Path) -> list[str]:
    """Check member coverage and review routes without accessing shared inputs."""
    records, errors = _member_reviews(members, inventory)
    for name, row in records.items():
        prefix = f"{inventory.name}: {name}"
        if not isinstance(row, dict) or row.get("source") not in (
            "repository",
            "shared",
        ):
            errors.append(f"{prefix}: expected repository or shared source")
            continue
        fields = ("workflow", "record")
        if row["source"] == "shared":
            fields += ("follow_up",)
        else:
            fields += ("recheck",)
        for field in fields:
            value = row.get(field)
            if not isinstance(value, str) or not value.strip():
                errors.append(f"{prefix}: missing {field}")
            elif field == "follow_up" and (
                not value.startswith("https://")
                or suite_policy.review_issue_repository(value) is None
            ):
                errors.append(f"{prefix}: follow_up must link an owning Forgejo issue")
    return errors


def _recorda_review_findings(
    repositories: dict[str, str], inventory: Path
) -> list[str]:
    """Require a disposition for each member without importing a provider."""
    records, errors = _member_reviews(set(repositories), inventory)
    for name, row in records.items():
        prefix = f"{inventory.name}: {name}"
        if not isinstance(row, dict) or row.get("status") not in (
            "outside",
            "pending",
            "deferred",
            "source",
            "delegated",
            "installed",
        ):
            errors.append(f"{prefix}: unknown Recorda review status")
            continue
        fields = ("family", "basis", "recheck", "record", "owner_issue")
        if row["status"] in ("source", "delegated", "installed"):
            fields += ("provider", "evidence")
        for field in fields:
            value = row.get(field)
            if not isinstance(value, str) or not value.strip():
                errors.append(f"{prefix}: missing {field}")
            elif field == "owner_issue" and (
                not value.startswith("https://")
                or suite_policy.review_issue_repository(value) != repositories[name]
            ):
                errors.append(
                    f"{prefix}: owner_issue must link this member's Forgejo issue"
                )
            elif field == "evidence" and (
                not value.startswith("devguide/")
                or ".." in Path(value).parts
                or not (ROOT / value).is_file()
            ):
                errors.append(f"{prefix}: missing local verification record")
    return errors


def _validate_registry() -> list[str]:
    path = ROOT / "suite.toml"
    if not path.exists():
        return ["suite.toml is missing"]
    raw = tomllib.loads(path.read_text(encoding="utf-8"))
    errors: list[str] = []
    try:
        data = suite_policy.effective_registry(raw)
    except (KeyError, ValueError, OSError, tomllib.TOMLDecodeError) as error:
        return [f"suite.toml: member policy: {error}"]
    members = data.get("members", [])
    names = [member.get("name") for member in members]
    repositories = [member.get("repository") for member in members]
    policies = data.get("policies", {})
    governance = data.get("governance", {})
    transition_compatible = set(
        governance.get("transition-compatible-policy-releases", [])
    )
    if not transition_compatible.issubset(
        set(governance.get("compatible-policy-releases", []))
    ):
        errors.append(
            "suite.toml: transition-compatible releases must also be compatible releases"
        )
    classification = policies.get("member-classification", {})
    accepted_values = {
        "role": set(classification.get("roles", [])),
        "membership": set(classification.get("memberships", [])),
        "maturity": set(classification.get("maturities", [])),
        "development-mode": set(classification.get("development-modes", [])),
    }
    accepted_capabilities = set(classification.get("capabilities", []))
    if len(names) != len(set(names)):
        errors.append("suite.toml: member names must be unique")
    if len(repositories) != len(set(repositories)):
        errors.append("suite.toml: member repositories must be unique")
    for member in members:
        name = member.get("name")
        if member.get("repository") != f"uibcdf/{name}":
            errors.append(f"suite.toml: repository does not match member {name!r}")
        for field, accepted in accepted_values.items():
            if member.get(field) not in accepted:
                errors.append(
                    f"suite.toml: member {name!r} has unknown {field} "
                    f"{member.get(field)!r}"
                )
        capabilities = member.get("capabilities", [])
        if not capabilities:
            errors.append(f"suite.toml: member {name!r} has no capabilities")
        unknown = set(capabilities) - accepted_capabilities
        if unknown:
            errors.append(
                f"suite.toml: member {name!r} has unknown capabilities "
                + ", ".join(sorted(unknown))
            )

    for initiative_name, initiative in data.get("initiatives", {}).items():
        if initiative.get("status") not in {
            "planned",
            "active",
            "paused",
            "completed",
            "cancelled",
        }:
            errors.append(
                f"suite.toml: initiative {initiative_name!r} has invalid status"
            )
        priority_members = initiative.get("priority-members", [])
        if len(priority_members) != len(set(priority_members)):
            errors.append(
                f"suite.toml: initiative {initiative_name!r} repeats priority members"
            )
        unknown = set(priority_members) - set(names)
        if unknown:
            errors.append(
                f"suite.toml: initiative {initiative_name!r} has unknown members "
                + ", ".join(sorted(unknown))
            )

    for name, policy in policies.items():
        if policy.get("status") != "accepted":
            errors.append(f"suite.toml: policy {name!r} is not accepted")
        if not policy.get("applies-to"):
            errors.append(f"suite.toml: policy {name!r} has no applicability selector")
        for selector in policy.get("applies-to", []):
            if selector.startswith("capability:"):
                capability = selector.removeprefix("capability:")
                if capability not in accepted_capabilities:
                    errors.append(
                        f"suite.toml: policy {name!r} selects unknown capability "
                        f"{capability!r}"
                    )
        issue = policy.get("issue", "")
        if (
            not isinstance(issue, str)
            or suite_policy.review_issue_repository(issue) != "uibcdf/molsyssuite"
        ):
            errors.append(f"suite.toml: policy {name!r} has no central issue")
        normative = policy.get("normative", "")
        if not normative or not (ROOT / normative).is_file():
            errors.append(
                f"suite.toml: policy {name!r} has no existing normative record"
            )
    python_policy = policies.get("python", {})
    transition = python_policy.get("transition", {})
    if transition:
        if transition.get("status") != "active":
            errors.append("suite.toml: Python transition must be active")
        if transition.get("issue") != "uibcdf/molsyssuite#29":
            errors.append("suite.toml: Python transition has no owning issue")
        if not transition.get("target-requires-python"):
            errors.append("suite.toml: Python transition has no target range")
        if "3.14" not in transition.get("target-ci-versions", []):
            errors.append("suite.toml: Python transition does not test Python 3.14")
        components = transition.get("components", [])
        component_names = [component.get("name") for component in components]
        if len(component_names) != len(set(component_names)):
            errors.append("suite.toml: Python transition components must be unique")
        by_name = {member.get("name"): member for member in members}
        for component in components:
            name = component.get("name")
            member = by_name.get(name)
            if member is None or "python-package" not in member.get("capabilities", []):
                errors.append(
                    f"suite.toml: Python transition component {name!r} is not a Python member"
                )
            if component.get("state") not in {"authorized", "admitted"}:
                errors.append(
                    f"suite.toml: Python transition component {name!r} has invalid state"
                )
            if not str(component.get("issue", "")).startswith(f"uibcdf/{name}#"):
                errors.append(
                    f"suite.toml: Python transition component {name!r} has no local issue"
                )
            compatible = component.get("compatible-policy-releases")
            if compatible is not None and (
                not isinstance(compatible, list)
                or len(compatible) != len(set(compatible))
                or not set(compatible).issubset(transition_compatible)
            ):
                errors.append(
                    f"suite.toml: Python transition component {name!r} has invalid compatible releases"
                )
    zenodo_policy = policies.get("zenodo-archival", {})
    inventory_path = ROOT / str(zenodo_policy.get("inventory", ""))
    if not inventory_path.is_file():
        errors.append("suite.toml: Zenodo policy has no existing inventory")
    else:
        inventory = tomllib.loads(inventory_path.read_text(encoding="utf-8"))
        errors.extend(audit_zenodo.validate_inventory(data, inventory))
    errors.extend(adoption_status.validate_exceptions(data))
    errors.extend(agent_instructions.validate_exceptions(data))
    errors.extend(
        f"{finding.code}: {finding.message}"
        for finding in agent_instructions.common_policy_findings(
            data, (ROOT / "MOLSYSSUITE_GUIDE.md").read_text()
        )
    )
    errors.extend(
        f"{f.code}: {f.message}"
        for f in agent_instructions.check(ROOT, data, "uibcdf/molsyssuite")
    )
    errors.extend(python_ci_status.validate(data))
    errors.extend(python_ecosystem_status.validate(data))
    errors.extend(python_distribution_status.validate(data))
    errors.extend(dependency_graph.validate(data))
    quantities = policies.get("quantity-boundaries", {})
    floor = quantities.get("pyunitwizard-minimum")
    if not isinstance(floor, str) or not re.fullmatch(
        policies["release-version"]["pattern"], floor
    ):
        errors.append("suite.toml: PyUnitWizard needs a minimum release version")
    uses = quantities.get("pyunitwizard-other-uses")
    if not isinstance(uses, dict) or any(
        name not in names
        or name == "pyunitwizard"
        or not isinstance(use, str)
        or not use.strip()
        for name, use in uses.items()
    ):
        errors.append(
            "suite.toml: each additional PyUnitWizard use needs a registered client and scope"
        )
    errors.extend(
        _development_data_findings(
            {name for name in names if isinstance(name, str)},
            ROOT / "devguide/development_data.toml",
        )
    )
    review = policies.get("recorda-review", {})
    if review.get("inventory") != "devguide/recorda_reviews.toml":
        errors.append("suite.toml: missing Recorda review inventory")
    else:
        errors.extend(
            _recorda_review_findings(
                {
                    name: repo
                    for name, repo in zip(names, repositories, strict=True)
                    if isinstance(name, str) and isinstance(repo, str)
                },
                ROOT / review["inventory"],
            )
        )
    if not errors:
        errors.extend(
            dependency_graph.view_findings(
                data, ROOT / "devguide/component_dependencies.md"
            )
        )
    return errors


def validate() -> list[str]:
    _, errors = validate_all()
    errors.extend(_validate_registry())
    try:
        stale = devguide_index.process(check=True)
    except ValueError as error:
        errors.extend(str(error).splitlines())
    else:
        errors.extend(f"{path}: generated index is stale" for path in stale)

    for route in (ROOT / "AGENTS.md", ROOT / "devguide" / "README.md"):
        if "reporting_protocol.md" not in route.read_text(encoding="utf-8"):
            errors.append(
                f"{route.relative_to(ROOT)}: does not route to the reporting protocol"
            )
    return errors


def main() -> int:
    errors = validate()
    if errors:
        print("Governance validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print("Governance validation passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
