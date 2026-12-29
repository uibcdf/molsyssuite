from __future__ import annotations

import copy
import io
import json
import os
import re
import subprocess
import sys
import tempfile
import tomllib
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

from devtools.scripts import (
    adoption_status,
    audit_zenodo,
    bootstrap_component,
    check_repository,
    check_vendored_guides,
    component_issue_labels,
    devguide_index,
    devguide_reports,
    repository_badges,
    suite_policy,
    suite_status,
    sync_vendored_guides,
)

ROOT = Path(__file__).resolve().parents[1]


class GovernanceTests(unittest.TestCase):
    def test_offline_governance_guard(self):
        with tempfile.TemporaryDirectory() as temporary:
            foreign = Path(temporary) / "devtools" / "scripts"
            foreign.mkdir(parents=True)
            completed = subprocess.run(
                [sys.executable, "devtools/scripts/validate_governance.py"],
                cwd=ROOT,
                env={**os.environ, "PYTHONPATH": temporary},
                capture_output=True,
                check=False,
                text=True,
                timeout=60,
            )
        self.assertEqual(completed.returncode, 0, completed.stdout + completed.stderr)

    def test_archive_index_checks_all_closures_and_preserves_notes(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            readme = root / "README.md"
            notes = "Historical closure notes\n"
            original = f"{devguide_index.BEGIN}\n{devguide_index.END}\n{notes}"
            readme.write_text(original)
            reports = [
                devguide_reports.Report(
                    path=root / "history" / f"{status}.md",
                    fields={
                        "status": status,
                        "closed": "2026-12-01",
                        "issue": "https://git.uibcdf.org/MolI/MolSysSuite/issues/17",
                        "summary": f"Example {status}",
                    },
                    kind="archive",
                    archived=True,
                )
                for status in devguide_reports.CLOSED_STATUSES
            ]
            with (
                mock.patch.object(devguide_index, "ROOT", root),
                mock.patch.object(devguide_index, "QUEUES", {"archive": readme}),
                mock.patch.object(
                    devguide_index, "validate_all", return_value=(reports, [])
                ),
            ):
                self.assertEqual(devguide_index.process(check=True), ["README.md"])
                self.assertEqual(readme.read_text(), original)
                self.assertEqual(devguide_index.process(check=False), ["README.md"])
                self.assertEqual(devguide_index.process(check=True), [])
            updated = readme.read_text()
            self.assertTrue(updated.endswith(notes))
            for report in reports:
                self.assertIn(f"(history/{report.path.name})", updated)
            self.assertIn(
                "[#17](https://git.uibcdf.org/MolI/MolSysSuite/issues/17)", updated
            )

    def test_registry_contains_the_agreed_members(self):
        data = tomllib.loads((ROOT / "suite.toml").read_text(encoding="utf-8"))
        actual = {member["name"] for member in data["members"]}
        expected = {
            "smonitor",
            "argdigest",
            "depdigest",
            "pyunitwizard",
            "pytest-receptor",
            "gh-run-receptor",
            "molsysmt",
            "molsysviewer",
            "topomt",
            "pharmacophoremt",
            "elastnetmt",
            "lindelint",
            "ackredit",
            "bindingmt",
            "molsys-ai",
            "opencastp",
            "peptidemt",
            "allomt",
            "molsyssketcher",
            "landscapemt",
            "viablemt",
            "membranemt",
            "truxy",
            "modelmt",
            "metabasis",
            "proteinmt",
        }
        self.assertEqual(actual, expected)

    def test_incubating_python_members_have_local_review_routes_and_guides(self):
        data = tomllib.loads((ROOT / "suite.toml").read_text())
        members = {row["name"]: row for row in data["members"]}
        guides = {g["filename"]: g["consumers"] for g in data["guides"]}
        for name, issue in (
            ("truxy", 17),
            ("modelmt", 1),
            ("metabasis", 1),
            ("proteinmt", 1),
        ):
            with self.subTest(name=name):
                member = members[name]
                repo = member["repository"]
                self.assertEqual(
                    member["role"],
                    "support-library" if name == "truxy" else "scientific-component",
                )
                self.assertEqual(
                    member["membership"], "auxiliary" if name == "truxy" else "primary"
                )
                self.assertEqual(member["maturity"], "incubating")
                self.assertEqual(member["development-mode"], "active")
                self.assertEqual(member["capabilities"], ["python-package"])
                self.assertIn(repo, guides["MOLSYSSUITE_GUIDE.md"])
                for key in (
                    "python-ecosystem-reviews",
                    "python-ci-reviews",
                    "python-distribution-reviews",
                ):
                    review = next(row for row in data[key] if row["repository"] == repo)
                    self.assertEqual(
                        review["review-issue"],
                        f"https://git.uibcdf.org/MolI/{name}/issues/{issue}",
                    )
        for tool in ("ARGDIGEST", "DEPDIGEST", "SMONITOR", "PYUNITWIZARD", "ACKREDIT"):
            self.assertIn("uibcdf/metabasis", guides[f"{tool}_GUIDE.md"])
        for tool in ("ARGDIGEST", "DEPDIGEST", "SMONITOR", "PYUNITWIZARD"):
            self.assertIn("uibcdf/modelmt", guides[f"{tool}_GUIDE.md"])

    def test_platform_architecture_is_owned_by_moli_not_suite_registry(self):
        data = tomllib.loads((ROOT / "suite.toml").read_text(encoding="utf-8"))
        self.assertNotIn("architecture", data)
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertNotIn("devguide/architecture/", readme)

    def test_member_policy_is_local_and_platform_reference_is_context(self):
        data = tomllib.loads((ROOT / "suite.toml").read_text(encoding="utf-8"))
        self.assertEqual(
            data["governance"]["engineering-baseline-owner"], "uibcdf/molsyssuite"
        )
        lifecycle = (ROOT / "devguide/adoption_lifecycle.md").read_text(
            encoding="utf-8"
        )
        self.assertIn(
            "not a source of member engineering values", " ".join(lifecycle.split())
        )
        guide = (ROOT / "MOLSYSSUITE_GUIDE.md").read_text(encoding="utf-8")
        self.assertIn(
            "The current central member-policy release is recorded in `suite.toml`.",
            " ".join(guide.split()),
        )
        self.assertIn(
            "not a source of member engineering values", " ".join(guide.split())
        )
        for filename in (
            "python_policy.md",
            "python_ci_policy.md",
            "python_tooling_policy.md",
            "python_ecosystem_policy.md",
            "release_version_policy.md",
            "python_distribution_policy.md",
        ):
            with self.subTest(filename=filename):
                content = (ROOT / "devguide" / filename).read_text(encoding="utf-8")
                self.assertNotIn("effective MOLI", content)
                self.assertNotIn("inherited MOLI", content)

    def test_component_ambassador_routes_to_moli_architecture(self):
        guide = (ROOT / "MOLSYSSUITE_GUIDE.md").read_text(encoding="utf-8")
        normalized = " ".join(guide.split())
        self.assertIn("uibcdf/moli/blob/main/architecture_1.0/README.md", normalized)
        self.assertNotIn("devguide/architecture/", normalized)

    def test_public_readme_separates_registered_members_from_moli_concepts(self):
        data = tomllib.loads((ROOT / "suite.toml").read_text(encoding="utf-8"))
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        section = readme.split("## Registered MolSysSuite components\n", 1)[1]
        section = section.split("\n## ", 1)[0]
        listed = set(
            re.findall(
                r"https://(?:github\.com/uibcdf|git\.uibcdf\.org/MolI)/([a-z0-9-]+)",
                section,
            )
        )

        self.assertEqual(listed, {member["name"] for member in data["members"]})
        self.assertIn("uibcdf/moli/blob/main/architecture_1.0/README.md", readme)
        self.assertNotIn("The Brain", readme)
        self.assertNotIn("conda install molsyssuite ", readme)

    def test_registry_separates_identity_state_and_work_priority(self):
        data = tomllib.loads((ROOT / "suite.toml").read_text(encoding="utf-8"))
        self.assertEqual(data["schema-version"], 2)
        classification = data["policies"]["member-classification"]
        self.assertEqual(
            classification["roles"],
            [
                "scientific-component",
                "support-library",
                "developer-tool",
                "specialist-subsystem",
            ],
        )
        self.assertEqual(classification["memberships"], ["primary", "auxiliary"])
        self.assertEqual(
            classification["maturities"], ["incubating", "stabilizing", "stable"]
        )
        self.assertEqual(classification["development-modes"], ["active", "maintenance"])
        self.assertEqual(
            classification["capabilities"],
            ["python-package", "typescript-package", "governed-subsystem"],
        )

        members = {member["name"]: member for member in data["members"]}
        for member in members.values():
            self.assertIn(member["role"], classification["roles"])
            self.assertIn(member["membership"], classification["memberships"])
            self.assertIn(member["maturity"], classification["maturities"])
            self.assertIn(
                member["development-mode"], classification["development-modes"]
            )
            self.assertTrue(
                set(member["capabilities"]) <= set(classification["capabilities"])
            )

        self.assertEqual(members["lindelint"]["membership"], "auxiliary")
        self.assertEqual(
            {
                name
                for name, member in members.items()
                if member["maturity"] == "incubating"
            },
            {
                "topomt",
                "pharmacophoremt",
                "elastnetmt",
                "ackredit",
                "bindingmt",
                "molsys-ai",
                "opencastp",
                "peptidemt",
                "allomt",
                "molsyssketcher",
                "landscapemt",
                "viablemt",
                "membranemt",
                "truxy",
                "modelmt",
                "metabasis",
                "proteinmt",
            },
        )
        self.assertEqual(
            {member["development-mode"] for member in members.values()}, {"active"}
        )

        stabilization = data["initiatives"]["stabilization"]
        self.assertEqual(stabilization["status"], "active")
        self.assertEqual(
            stabilization["priority-members"],
            [
                "smonitor",
                "argdigest",
                "depdigest",
                "pyunitwizard",
                "molsysmt",
                "molsysviewer",
            ],
        )

    def test_opencastp_admission_preserves_review_ownership_and_bounded_claims(self):
        data = tomllib.loads((ROOT / "suite.toml").read_text(encoding="utf-8"))
        member = next(m for m in data["members"] if m["name"] == "opencastp")
        self.assertEqual(
            member,
            {
                "name": "opencastp",
                "repository": "uibcdf/opencastp",
                "role": "support-library",
                "membership": "auxiliary",
                "maturity": "incubating",
                "development-mode": "active",
                "capabilities": ["python-package"],
                "zenodo-archival": "optional",
            },
        )
        reviews = {
            kind: next(
                review
                for review in data[kind]
                if review["repository"] == member["repository"]
            )
            for kind in (
                "python-ecosystem-reviews",
                "python-ci-reviews",
                "python-distribution-reviews",
            )
        }
        ecosystem = reviews["python-ecosystem-reviews"]
        self.assertEqual(ecosystem["support-libraries"], "pending")
        self.assertEqual(ecosystem["developer-tools"], "pending")
        self.assertEqual(ecosystem["review-issue"], "uibcdf/opencastp#2")
        ci = reviews["python-ci-reviews"]
        self.assertEqual(ci["state"], "partial")
        self.assertEqual(ci["routine-test-level"], "full")
        self.assertTrue(ci["platform-claims-reviewed"])
        self.assertEqual(ci["platform-claims"], [])
        self.assertEqual(ci["review-issue"], "uibcdf/opencastp#3")
        distribution = reviews["python-distribution-reviews"]
        self.assertEqual(distribution["state"], "partial")
        self.assertEqual(distribution["ci-recipe"], "partial")
        self.assertEqual(distribution["publication-access"], "unknown")
        self.assertEqual(distribution["review-issue"], "uibcdf/opencastp#2")
        self.assertIn("uibcdf/opencastp#23", distribution["evidence"])
        self.assertIn("no scientific gate or debt is cleared", distribution["evidence"])

    def test_ackredit_is_registered_as_incubating_support_library(self):
        data = tomllib.loads((ROOT / "suite.toml").read_text(encoding="utf-8"))
        member = next(
            member for member in data["members"] if member["name"] == "ackredit"
        )
        self.assertEqual(
            member,
            {
                "name": "ackredit",
                "repository": "uibcdf/ackredit",
                "role": "support-library",
                "membership": "primary",
                "maturity": "incubating",
                "development-mode": "active",
                "capabilities": ["python-package"],
                "zenodo-archival": "optional",
            },
        )
        guides = {guide["filename"]: guide for guide in data["guides"]}
        self.assertEqual(
            guides["ACKREDIT_GUIDE.md"],
            {
                "filename": "ACKREDIT_GUIDE.md",
                "owner": "uibcdf/ackredit",
                "source": "standards/ACKREDIT_GUIDE.md",
                "consumers": [
                    "uibcdf/pyunitwizard",
                    "uibcdf/molsysmt",
                    "uibcdf/molsysviewer",
                    "uibcdf/topomt",
                    "uibcdf/pharmacophoremt",
                    "uibcdf/elastnetmt",
                    "uibcdf/peptidemt",
                    "uibcdf/allomt",
                    "uibcdf/molsyssketcher",
                    "uibcdf/metabasis",
                ],
            },
        )
        for filename in (
            "MOLSYSSUITE_GUIDE.md",
            "SMONITOR_GUIDE.md",
            "DEPDIGEST_GUIDE.md",
            "GH_RUN_RECEPTOR_GUIDE.md",
        ):
            self.assertIn("uibcdf/ackredit", guides[filename]["consumers"])
        self.assertNotIn(
            "ackredit", data["initiatives"]["stabilization"]["priority-members"]
        )
        self.assertIn(
            "ackredit",
            {
                component["name"]
                for component in data["policies"]["python"]["transition"]["components"]
            },
        )

    def test_pytest_receptor_guide_targets_measured_consumers(self):
        data = tomllib.loads((ROOT / "suite.toml").read_text(encoding="utf-8"))
        guides = {guide["filename"]: guide for guide in data["guides"]}

        self.assertEqual(
            guides["PYTEST_RECEPTOR_GUIDE.md"],
            {
                "filename": "PYTEST_RECEPTOR_GUIDE.md",
                "owner": "uibcdf/pytest-receptor",
                "source": "standards/PYTEST_RECEPTOR_GUIDE.md",
                "consumers": [
                    "uibcdf/smonitor",
                    "uibcdf/argdigest",
                    "uibcdf/depdigest",
                    "uibcdf/pyunitwizard",
                    "uibcdf/molsysmt",
                    "uibcdf/molsysviewer",
                    "uibcdf/gh-run-receptor",
                    "uibcdf/bindingmt",
                    "uibcdf/ackredit",
                    "uibcdf/opencastp",
                    "uibcdf/peptidemt",
                    "uibcdf/allomt",
                    "uibcdf/molsyssketcher",
                    "uibcdf/truxy",
                    "uibcdf/modelmt",
                ],
            },
        )

    def test_dockingmt_is_registered_as_incubating_scientific_component(self):
        """Preserve the archived admission guard for the continuing member."""
        self.test_bindingmt_is_registered_as_incubating_scientific_component()

    def test_bindingmt_is_registered_as_incubating_scientific_component(self):
        data = tomllib.loads((ROOT / "suite.toml").read_text(encoding="utf-8"))
        member = next(
            member for member in data["members"] if member["name"] == "bindingmt"
        )
        self.assertEqual(
            member,
            {
                "name": "bindingmt",
                "repository": "uibcdf/bindingmt",
                "role": "scientific-component",
                "membership": "primary",
                "maturity": "incubating",
                "development-mode": "active",
                "capabilities": ["python-package"],
                "zenodo-archival": "optional",
            },
        )
        guides = {guide["filename"]: guide for guide in data["guides"]}
        for filename in (
            "MOLSYSSUITE_GUIDE.md",
            "SMONITOR_GUIDE.md",
            "DEPDIGEST_GUIDE.md",
            "ARGDIGEST_GUIDE.md",
            "PYUNITWIZARD_GUIDE.md",
            "GH_RUN_RECEPTOR_GUIDE.md",
        ):
            self.assertIn("uibcdf/bindingmt", guides[filename]["consumers"])
        self.assertNotIn(
            "bindingmt", data["initiatives"]["stabilization"]["priority-members"]
        )
        qualification = {
            component["name"]: component["state"]
            for component in data["policies"]["python"]["transition"]["components"]
        }
        self.assertEqual(qualification["bindingmt"], "authorized")
        self.assertNotIn("dockingmt", {row["name"] for row in data["members"]})
        self.assertEqual(len(data["members"]), 26)
        self.assertEqual(
            check_repository.accepted_quality_callers(
                suite_policy.effective_registry(data), member
            ),
            ["policy-v1.6.0", "policy-v1.5.12"],
        )

    def test_molsys_ai_is_registered_as_specialist_subsystem(self):
        data = tomllib.loads((ROOT / "suite.toml").read_text(encoding="utf-8"))
        member = next(
            member for member in data["members"] if member["name"] == "molsys-ai"
        )
        self.assertEqual(member["repository"], "uibcdf/molsys-ai")
        self.assertEqual(member["role"], "specialist-subsystem")
        self.assertEqual(member["membership"], "primary")
        self.assertEqual(member["maturity"], "incubating")
        self.assertEqual(member["capabilities"], ["governed-subsystem"])
        self.assertEqual(member["internal-governance"], "uibcdf/molsys-ai")
        self.assertEqual(member["internal-registry"], "molsys-ai.toml")

    def test_report_template_cannot_impersonate_a_real_issue(self):
        template = (ROOT / "devguide/templates/report.md").read_text(encoding="utf-8")
        self.assertIn("issue: uibcdf/molsyssuite#000", template)

    def test_python_support_policy_is_exact(self):
        data = suite_policy.load_effective_registry()
        policy = data["policies"]["python"]
        self.assertEqual(policy["requires-python"], ">=3.11,<3.15")
        self.assertEqual(policy["development-version"], "3.14")
        self.assertEqual(policy["ci-versions"], ["3.11", "3.12", "3.13", "3.14"])

    def test_every_python_member_requires_314_without_inheriting_admission(self):
        data = suite_policy.load_effective_registry()
        for member in data["members"]:
            if "python-package" not in member.get("capabilities", []):
                continue
            with self.subTest(repository=member["repository"]):
                required_range, versions, _ = check_repository._python_contract(
                    data, member
                )
                self.assertEqual(required_range, ">=3.11,<3.15")
                self.assertEqual(versions, ["3.11", "3.12", "3.13", "3.14"])
        # Missing cohort membership cannot waive adoption or certify delivery.
        member = check_repository._member(data, "uibcdf/topomt")
        self.assertIsNone(check_repository._python_contract(data, member)[2])
        self.assertNotIn(
            "%7C%203.14", repository_badges.render_snippet(data, member["repository"])
        )

    def test_python_quality_policy_keeps_a_small_common_core(self):
        data = suite_policy.load_effective_registry()
        policy = data["policies"]["python-quality"]
        self.assertEqual(policy["formatter"], "ruff")
        self.assertEqual(policy["linter"], "ruff")
        self.assertEqual(policy["ruff-version"], "0.16.5")
        self.assertEqual(policy["test-runner"], "pytest")
        self.assertEqual(policy["type-checker"], "repository-local")
        self.assertEqual(policy["required-lint-rules"], ["E4", "E7", "E9", "F", "I"])

    def test_python_ecosystem_rules_are_owned_by_suite(self):
        raw = tomllib.loads((ROOT / "suite.toml").read_text(encoding="utf-8"))
        for name, key, values in (
            (
                "python-support-libraries",
                "libraries",
                ["argdigest", "depdigest", "smonitor", "pyunitwizard"],
            ),
            ("python-developer-tools", "tools", ["pytest-receptor", "gh-run-receptor"]),
        ):
            with self.subTest(name=name):
                local = raw["policies"][name]
                self.assertEqual(local["owner"], "uibcdf/molsyssuite")
                self.assertEqual(local["applies-to"], ["capability:python-package"])
                self.assertEqual(local[key], values)
                self.assertNotIn("upstream-policy", local)

    def test_public_release_version_policy_is_exact_and_prospective(self):
        data = suite_policy.load_effective_registry()
        policy = data["policies"]["release-version"]

        self.assertEqual(policy["issue"], "uibcdf/molsyssuite#32")
        self.assertEqual(policy["applies-to"], ["repository"])
        self.assertEqual(
            policy["pattern"],
            r"^(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)$",
        )
        self.assertEqual(
            policy["versioningit-pattern"],
            (
                r"^(?P<version>(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)"
                r"\.(0|[1-9][0-9]*))$"
            ),
        )
        self.assertFalse(policy["public-prereleases"])
        self.assertEqual(policy["archive-tag-prefix"], "archive/")
        self.assertEqual(policy["archive-required-policy-release"], "policy-v1.5.7")
        self.assertEqual(policy["archive-policy-issue"], "uibcdf/molsyssuite#84")
        self.assertEqual(
            {entry["repository"] for entry in policy["legacy-tags"]},
            {"uibcdf/pyunitwizard", "uibcdf/molsysmt"},
        )

    def test_zenodo_policy_and_inventory_cover_every_member(self):
        data = tomllib.loads((ROOT / "suite.toml").read_text(encoding="utf-8"))
        policy = data["policies"]["zenodo-archival"]
        inventory = tomllib.loads(
            (ROOT / policy["inventory"]).read_text(encoding="utf-8")
        )
        self.assertEqual(policy["issue"], "uibcdf/molsyssuite#24")
        self.assertEqual(policy["applies-to"], ["repository"])
        self.assertEqual(
            {item["repository"] for item in inventory["components"]},
            {member["repository"] for member in data["members"]},
        )
        self.assertEqual(audit_zenodo.validate_inventory(data, inventory), [])

    def test_verified_zenodo_entry_requires_exact_public_file_evidence(self):
        entry = {
            "repository": "uibcdf/example",
            "state": "verified",
            "verified-version": "1.2.3",
            "concept-doi": "10.5281/zenodo.100",
            "version-doi": "10.5281/zenodo.101",
            "record-id": 101,
            "files": [
                {
                    "name": "uibcdf/example-1.2.3.zip",
                    "size": 42,
                    "checksum": "md5:" + "a" * 32,
                }
            ],
        }
        payload = {
            "id": 101,
            "doi": "10.5281/zenodo.101",
            "conceptdoi": "10.5281/zenodo.100",
            "status": "published",
            "metadata": {
                "version": "1.2.3",
                "access_right": "open",
                "resource_type": {"type": "software"},
                "related_identifiers": [
                    {"identifier": "https://github.com/uibcdf/example"}
                ],
            },
            "files": [
                {
                    "key": "uibcdf/example-1.2.3.zip",
                    "size": 42,
                    "checksum": "md5:" + "a" * 32,
                }
            ],
        }
        self.assertEqual(audit_zenodo.verify_record(entry, payload), [])
        payload["files"][0]["size"] = 41
        self.assertIn(
            "public file inventory differs from the registered evidence",
            audit_zenodo.verify_record(entry, payload),
        )

    def test_zenodo_code_repository_metadata_proves_repository_identity(self):
        entry = {
            "repository": "uibcdf/example",
            "state": "verified",
            "verified-version": "1.2.3",
            "concept-doi": "10.5281/zenodo.100",
            "version-doi": "10.5281/zenodo.101",
            "record-id": 101,
            "files": [
                {
                    "name": "uibcdf/example-1.2.3.zip",
                    "size": 42,
                    "checksum": "md5:" + "a" * 32,
                }
            ],
        }
        payload = {
            "id": 101,
            "doi": "10.5281/zenodo.101",
            "conceptdoi": "10.5281/zenodo.100",
            "status": "published",
            "metadata": {
                "version": "1.2.3",
                "access_right": "open",
                "resource_type": {"type": "software"},
                "related_identifiers": [
                    {"identifier": "https://github.com/uibcdf/example/tree/1.2.3"}
                ],
                "custom": {"code:codeRepository": "https://github.com/uibcdf/example"},
            },
            "files": [
                {
                    "key": "uibcdf/example-1.2.3.zip",
                    "size": 42,
                    "checksum": "md5:" + "a" * 32,
                }
            ],
        }

        self.assertEqual(audit_zenodo.verify_record(entry, payload), [])

    def test_zenodo_audit_workflow_is_public_and_bounded(self):
        workflow = (ROOT / ".github/workflows/audit-zenodo.yml").read_text(
            encoding="utf-8"
        )
        self.assertIn("schedule:", workflow)
        self.assertIn("audit_zenodo.py --public", workflow)
        self.assertNotIn("secrets.", workflow)
        self.assertNotIn("Authorization", workflow)

    def test_malformed_public_zenodo_evidence_is_invalid_not_unavailable(self):
        inventory = {
            "components": [
                {
                    "repository": "uibcdf/example",
                    "state": "verified",
                    "record-id": 101,
                }
            ]
        }
        error_output = io.StringIO()
        with (
            mock.patch.object(
                audit_zenodo,
                "_fetch_record",
                side_effect=audit_zenodo.PublicEvidenceInvalid(
                    "public response is not a JSON object"
                ),
            ),
            mock.patch("sys.stderr", error_output),
        ):
            outcome = audit_zenodo.audit_public(inventory)

        self.assertEqual(outcome, 1)
        self.assertIn("INVALID uibcdf/example", error_output.getvalue())

    def test_public_audit_preserves_nonverified_evidence_state(self):
        output = io.StringIO()
        with redirect_stdout(output):
            outcome = audit_zenodo.audit_public(
                {
                    "components": [
                        {"repository": "uibcdf/absent", "state": "absent"},
                        {"repository": "uibcdf/unknown", "state": "unknown"},
                    ]
                }
            )

        self.assertEqual(outcome, 0)
        self.assertIn("ABSENT uibcdf/absent", output.getvalue())
        self.assertIn("UNKNOWN uibcdf/unknown", output.getvalue())

    def test_reporting_lifecycle_is_a_universal_policy(self):
        data = tomllib.loads((ROOT / "suite.toml").read_text(encoding="utf-8"))
        policy = data["policies"]["reporting-lifecycle"]
        self.assertEqual(policy["applies-to"], ["repository"])
        self.assertEqual(policy["issue"], "uibcdf/molsyssuite#11")
        self.assertEqual(policy["pending-kinds"], ["bug", "proposal"])
        self.assertEqual(
            policy["open-statuses"], ["open", "active", "blocked", "partial"]
        )
        self.assertEqual(
            policy["closed-statuses"], ["resolved", "withdrawn", "superseded"]
        )
        self.assertEqual(policy["archive-mode"], "repository-local")

    def test_reporting_protocol_names_member_obligations(self):
        protocol = (
            (ROOT / "devguide/reporting_protocol.md")
            .read_text(encoding="utf-8")
            .lower()
        )
        for obligation in (
            "every member repository",
            "every queued document must have an issue",
            "archive, never delete",
            "offline validator",
            "generated index",
        ):
            self.assertIn(obligation, protocol)

    def test_reporting_protocol_separates_guard_addressability_from_relevance(self):
        protocol = (ROOT / "devguide/reporting_protocol.md").read_text(encoding="utf-8")
        protocol = " ".join(protocol.replace("**", "").split())

        for requirement in (
            "addressability is mechanical",
            "relevance is reviewed",
            "tests/path/test_module.py::test_name",
            "does not accept globs",
            "Do not place shell commands in front matter",
            "resolved on or after 2026-09-20",
        ):
            self.assertIn(requirement, protocol)

    def test_report_dependencies_may_reference_upstream_github_issues(self):
        self.assertIsNotNone(
            devguide_reports.CROSS_REPOSITORY_ISSUE.fullmatch(
                "pytest-dev/pytest-xdist#1372"
            )
        )

    def test_python_guard_rejects_a_missing_target(self):
        with tempfile.TemporaryDirectory() as directory:
            errors = devguide_reports.validate_pytest_guard(
                Path(directory), "tests/test_missing.py"
            )

        self.assertIn("names a file that does not exist", errors[0])

    def test_python_guard_rejects_a_missing_node_in_an_existing_file(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            test_file = root / "tests/test_example.py"
            test_file.parent.mkdir()
            test_file.write_text("def test_present():\n    pass\n", encoding="utf-8")

            errors = devguide_reports.validate_pytest_guard(
                root, "tests/test_example.py::test_absent"
            )

        self.assertIn("does not resolve to a collected test", errors[0])

    def test_python_guard_rejects_unsupported_selector_syntax(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            test_file = root / "tests/test_example.py"
            test_file.parent.mkdir()
            test_file.write_text("def test_present():\n    pass\n", encoding="utf-8")

            errors = devguide_reports.validate_pytest_guard(
                root, "tests/test_example.py::test_present[param]"
            )

        self.assertIn("parameterized selectors are not supported", errors[0])

    def test_python_guard_accepts_file_function_and_class_method_targets(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            test_file = root / "tests/test_example.py"
            test_file.parent.mkdir()
            test_file.write_text(
                "def test_function():\n"
                "    pass\n\n"
                "class TestGroup:\n"
                "    def test_method(self):\n"
                "        pass\n",
                encoding="utf-8",
            )

            selectors = (
                "tests/test_example.py",
                "tests/test_example.py::test_function",
                "tests/test_example.py::TestGroup::test_method",
            )
            errors = [
                error
                for selector in selectors
                for error in devguide_reports.validate_pytest_guard(root, selector)
            ]

        self.assertEqual(errors, [])

    def test_an_addressable_but_unrelated_guard_remains_a_review_question(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            test_file = root / "tests/test_example.py"
            test_file.parent.mkdir()
            test_file.write_text(
                "def test_unrelated_behavior():\n    pass\n", encoding="utf-8"
            )

            errors = devguide_reports.validate_pytest_guard(
                root, "tests/test_example.py::test_unrelated_behavior"
            )

        self.assertEqual(errors, [])

    def test_a_resolved_report_without_guard_or_normative_is_rejected(self):
        report = devguide_reports.Report(
            path=ROOT / "devguide/archive/example.md",
            fields={
                "summary": "Example defect.",
                "issue": "uibcdf/molsyssuite#999",
                "status": "resolved",
                "opened": "2026-09-20",
                "closed": "2026-09-20",
                "severity": "medium",
                "verification": "reproduced",
                "area": ["governance"],
                "guard": "",
                "normative": "",
                "blocked_by": [],
                "supersedes": [],
            },
            kind="bug",
            archived=True,
        )

        errors = devguide_reports.validate_report(report)

        self.assertIn(
            "devguide/archive/example.md: resolved requires guard or normative", errors
        )

    def test_historical_guard_syntax_is_not_retroactively_invalidated(self):
        report = devguide_reports.Report(
            path=ROOT / "devguide/archive/example.md",
            fields={
                "summary": "Historical defect.",
                "issue": "uibcdf/molsyssuite#999",
                "status": "resolved",
                "opened": "2026-09-01",
                "closed": "2026-09-19",
                "severity": "medium",
                "verification": "reproduced",
                "area": ["governance"],
                "guard": "legacy runner syntax",
                "normative": "",
                "blocked_by": [],
                "supersedes": [],
            },
            kind="bug",
            archived=True,
        )

        self.assertEqual(devguide_reports.validate_report(report), [])

    def test_cross_component_feedback_is_a_universal_policy(self):
        data = tomllib.loads((ROOT / "suite.toml").read_text(encoding="utf-8"))
        policy = data["policies"]["cross-component-feedback"]
        self.assertEqual(policy["applies-to"], ["repository"])
        self.assertEqual(policy["issue"], "uibcdf/molsyssuite#15")
        self.assertEqual(policy["provider-report-required"], True)
        self.assertEqual(policy["consumer-cross-link-required"], True)
        self.assertEqual(policy["workaround-tracking-required"], True)

    def test_cross_component_issue_labels_are_registered(self):
        data = tomllib.loads((ROOT / "suite.toml").read_text(encoding="utf-8"))
        policy = data["policies"]["cross-component-issue-labels"]
        self.assertEqual(policy["issue"], "uibcdf/molsyssuite#38")
        self.assertEqual(policy["prefix"], "component:")
        self.assertEqual(policy["color"], "1d76db")
        self.assertEqual(policy["creation"], "on-demand")
        self.assertEqual(
            policy["inventory"], "devtools/scripts/component_issue_labels.py"
        )
        self.assertEqual(policy["normative"], "devguide/reporting_protocol.md")

    def test_component_guide_is_a_universal_policy(self):
        data = tomllib.loads((ROOT / "suite.toml").read_text(encoding="utf-8"))
        policy = data["policies"]["component-guide"]
        self.assertEqual(policy["applies-to"], ["repository"])
        self.assertEqual(policy["filename"], "MOLSYSSUITE_GUIDE.md")
        self.assertEqual(policy["agents-reference-required"], True)
        guide = (ROOT / policy["normative"]).read_text(encoding="utf-8")
        for section in (
            "Where suite governance lives",
            "Cross-repository working state",
            "Reporting bugs and proposals",
            "Shared stewardship across components",
            "Common development baseline",
        ):
            self.assertIn(section, guide)

    def test_new_python_components_have_a_registered_starter_policy(self):
        data = tomllib.loads((ROOT / "suite.toml").read_text(encoding="utf-8"))
        policy = data["policies"]["component-starter-kit"]
        self.assertEqual(policy["issue"], "uibcdf/molsyssuite#17")
        self.assertEqual(policy["applies-to"], ["capability:python-package"])
        self.assertEqual(policy["adoption"], "new-repositories")

    def test_governance_registers_the_suite_status_command(self):
        data = tomllib.loads((ROOT / "suite.toml").read_text(encoding="utf-8"))
        self.assertEqual(
            data["governance"]["workspace-status"],
            "devtools/scripts/suite_status.py",
        )

    def test_python_transition_is_explicit_and_issue_backed(self):
        data = suite_policy.load_effective_registry()
        transition = data["policies"]["python"]["transition"]
        self.assertEqual(transition["issue"], "uibcdf/molsyssuite#29")
        self.assertEqual(transition["target-requires-python"], ">=3.11,<3.15")
        self.assertEqual(
            transition["target-ci-versions"], ["3.11", "3.12", "3.13", "3.14"]
        )
        self.assertEqual(
            transition["components"],
            [
                {
                    "name": "pytest-receptor",
                    "issue": "uibcdf/pytest-receptor#3",
                    "state": "admitted",
                },
                {
                    "name": "gh-run-receptor",
                    "issue": "uibcdf/gh-run-receptor#49",
                    "state": "admitted",
                },
                {
                    "name": "smonitor",
                    "issue": "uibcdf/smonitor#17",
                    "state": "admitted",
                },
                {
                    "name": "depdigest",
                    "issue": "uibcdf/depdigest#14",
                    "state": "admitted",
                },
                {
                    "name": "argdigest",
                    "issue": "uibcdf/argdigest#13",
                    "state": "admitted",
                },
                {
                    "name": "pyunitwizard",
                    "issue": "uibcdf/pyunitwizard#78",
                    "state": "admitted",
                },
                {
                    "name": "opencastp",
                    "issue": "uibcdf/opencastp#5",
                    "state": "admitted",
                    "compatible-policy-releases": [
                        "policy-v1.5.12",
                        "policy-v1.5.11",
                        "policy-v1.5.10",
                        "policy-v1.5.9",
                        "policy-v1.5.4",
                    ],
                },
                {
                    "name": "molsysmt",
                    "issue": "uibcdf/molsysmt#237",
                    "state": "admitted",
                    "compatible-policy-releases": [
                        "policy-v1.5.12",
                        "policy-v1.5.11",
                        "policy-v1.5.10",
                        "policy-v1.5.9",
                        "policy-v1.5.4",
                    ],
                },
                {
                    "name": "molsysviewer",
                    "issue": "uibcdf/molsysviewer#93",
                    "state": "admitted",
                    "compatible-policy-releases": [
                        "policy-v1.5.12",
                        "policy-v1.5.11",
                        "policy-v1.5.10",
                        "policy-v1.5.9",
                        "policy-v1.5.7",
                        "policy-v1.5.4",
                    ],
                },
                {
                    "name": "ackredit",
                    "issue": "uibcdf/ackredit#80",
                    "state": "admitted",
                    "compatible-policy-releases": [
                        "policy-v1.5.12",
                        "policy-v1.5.11",
                        "policy-v1.5.10",
                        "policy-v1.5.9",
                        "policy-v1.5.6",
                    ],
                },
                {
                    "name": "lindelint",
                    "issue": "uibcdf/lindelint#14",
                    "state": "authorized",
                    "compatible-policy-releases": [
                        "policy-v1.5.12",
                        "policy-v1.5.11",
                        "policy-v1.5.10",
                        "policy-v1.5.9",
                        "policy-v1.5.4",
                    ],
                },
                {
                    "name": "elastnetmt",
                    "issue": "uibcdf/elastnetmt#19",
                    "state": "authorized",
                    "compatible-policy-releases": [
                        "policy-v1.5.12",
                        "policy-v1.5.11",
                        "policy-v1.5.10",
                        "policy-v1.5.9",
                        "policy-v1.5.4",
                    ],
                },
                {
                    "name": "pharmacophoremt",
                    "issue": "uibcdf/pharmacophoremt#23",
                    "state": "admitted",
                    "compatible-policy-releases": [
                        "policy-v1.5.12",
                        "policy-v1.5.11",
                        "policy-v1.5.10",
                        "policy-v1.5.9",
                        "policy-v1.5.4",
                    ],
                },
                {
                    "name": "bindingmt",
                    "issue": "uibcdf/bindingmt#30",
                    "state": "authorized",
                    "compatible-policy-releases": ["policy-v1.5.12"],
                },
                {
                    "name": "peptidemt",
                    "issue": "uibcdf/peptidemt#1",
                    "state": "authorized",
                },
                {
                    "name": "allomt",
                    "issue": "uibcdf/allomt#1",
                    "state": "authorized",
                    "compatible-policy-releases": ["policy-v1.5.12"],
                },
            ],
        )

    def test_new_python_314_authorizations_require_the_new_policy_caller(self):
        policy = suite_policy.load_effective_registry()
        release = policy["governance"]["policy-release"]
        self.assertEqual(release, "policy-v1.6.0")
        for name in (
            "molsysmt",
            "molsysviewer",
            "ackredit",
            "lindelint",
            "elastnetmt",
            "pharmacophoremt",
            "bindingmt",
        ):
            with self.subTest(name=name):
                member = check_repository._member(policy, f"uibcdf/{name}")
                self.assertIsNotNone(member)
                self.assertEqual(
                    check_repository._python_contract(policy, member),
                    (
                        ">=3.11,<3.15",
                        ["3.11", "3.12", "3.13", "3.14"],
                        "admitted"
                        if name
                        in {"ackredit", "molsysmt", "molsysviewer", "pharmacophoremt"}
                        else "authorized",
                    ),
                )
                callers = check_repository.accepted_quality_callers(policy, member)
                self.assertEqual(
                    callers,
                    [release, "policy-v1.5.12"]
                    if name == "bindingmt"
                    else [
                        release,
                        "policy-v1.5.12",
                        "policy-v1.5.11",
                        "policy-v1.5.10",
                        "policy-v1.5.9",
                        "policy-v1.5.6",
                    ]
                    if name == "ackredit"
                    else (
                        [
                            release,
                            "policy-v1.5.12",
                            "policy-v1.5.11",
                            "policy-v1.5.10",
                            "policy-v1.5.9",
                            "policy-v1.5.7",
                            "policy-v1.5.4",
                        ]
                        if name == "molsysviewer"
                        else [
                            release,
                            "policy-v1.5.12",
                            "policy-v1.5.11",
                            "policy-v1.5.10",
                            "policy-v1.5.9",
                            "policy-v1.5.4",
                        ]
                    ),
                )

    def test_repository_badge_policy_is_registered_for_every_member(self):
        data = tomllib.loads((ROOT / "suite.toml").read_text(encoding="utf-8"))
        policy = data["policies"]["repository-badges"]

        self.assertEqual(policy["issue"], "uibcdf/molsyssuite#23")
        self.assertEqual(policy["applies-to"], ["repository"])
        self.assertEqual(policy["normative"], "devguide/repository_badges.md")
        self.assertEqual(policy["validator"], "devtools/scripts/repository_badges.py")
        self.assertEqual(policy["adoption"], "enforced")

    def test_vendored_guides_have_a_registered_policy(self):
        data = tomllib.loads((ROOT / "suite.toml").read_text(encoding="utf-8"))
        policy = data["policies"]["vendored-guides"]
        self.assertEqual(policy["issue"], "uibcdf/molsyssuite#12")
        self.assertEqual(policy["applies-to"], ["capability:python-package"])
        self.assertEqual(policy["format-owner"], "canonical-repository")
        self.assertEqual(policy["copy-mode"], "byte-identical")
        self.assertEqual(policy["ruff-exclusion"], "explicit-root-path")
        self.assertEqual(
            policy["synchronizer"],
            "devtools/scripts/sync_vendored_guides.py",
        )
        self.assertEqual(
            {guide["filename"] for guide in data["guides"]},
            {
                "ARGDIGEST_GUIDE.md",
                "ACKREDIT_GUIDE.md",
                "DEPDIGEST_GUIDE.md",
                "GH_RUN_RECEPTOR_GUIDE.md",
                "MOLSYSSUITE_GUIDE.md",
                "PYTEST_RECEPTOR_GUIDE.md",
                "PYUNITWIZARD_GUIDE.md",
                "SMONITOR_GUIDE.md",
            },
        )
        registered = {member["repository"] for member in data["members"]}
        for guide in data["guides"]:
            self.assertIn(guide["owner"], registered | {"uibcdf/molsyssuite"})
            self.assertTrue(set(guide["consumers"]).issubset(registered))
            self.assertNotIn(guide["owner"], guide["consumers"])

    def test_adoption_lifecycle_has_a_normative_inventory(self):
        data = tomllib.loads((ROOT / "suite.toml").read_text(encoding="utf-8"))
        policy = data["policies"]["adoption-lifecycle"]
        self.assertEqual(policy["issue"], "uibcdf/molsyssuite#34")
        self.assertEqual(policy["applies-to"], ["repository"])
        self.assertEqual(policy["normative"], "devguide/adoption_lifecycle.md")
        self.assertEqual(policy["inventory"], "devtools/scripts/adoption_status.py")
        self.assertEqual(
            policy["states"],
            ["current", "compatible", "stale", "missing", "excepted", "unavailable"],
        )


class AdoptionStatusTests(unittest.TestCase):
    def _policy(self) -> dict[str, object]:
        return {
            "governance": {
                "repository": "uibcdf/molsyssuite",
                "policy-release": "policy-v9.1.0",
                "compatible-policy-releases": ["policy-v9.0.0"],
                "transition-compatible-policy-releases": [],
            },
            "policies": {
                "release-version": {
                    "required-policy-release": "policy-v9.0.0",
                },
                "python": {"transition": {"components": []}},
            },
            "members": [
                {
                    "name": "consumer",
                    "repository": "uibcdf/consumer",
                    "capabilities": ["python-package"],
                }
            ],
            "guides": [
                {
                    "filename": "PROVIDER_GUIDE.md",
                    "owner": "uibcdf/provider",
                    "source": "standards/PROVIDER_GUIDE.md",
                    "consumers": ["uibcdf/consumer"],
                }
            ],
        }

    def _workspace(self, root: Path) -> Path:
        workspace = root / "workspace"
        source = workspace / "provider/standards/PROVIDER_GUIDE.md"
        source.parent.mkdir(parents=True)
        source.write_text("canonical guide\n", encoding="utf-8")
        consumer = workspace / "consumer"
        (consumer / ".github/workflows").mkdir(parents=True)
        (consumer / "PROVIDER_GUIDE.md").write_bytes(source.read_bytes())
        (consumer / ".github/workflows/policy.yml").write_text(
            "uses: uibcdf/molsyssuite/.github/workflows/"
            "check-python-repository.yaml@policy-v9.0.0\n",
            encoding="utf-8",
        )
        return workspace

    def test_guide_and_policy_adoption_are_independent_records(self):
        with tempfile.TemporaryDirectory() as temporary:
            workspace = self._workspace(Path(temporary))
            records = adoption_status.inventory(workspace, policy=self._policy())
            states = {(record.kind, record.item): record.state for record in records}
            self.assertEqual(states["guide", "PROVIDER_GUIDE.md"], "current")
            self.assertEqual(states["policy", "policy-caller"], "compatible")

            (workspace / "consumer/PROVIDER_GUIDE.md").write_text(
                "stale guide\n", encoding="utf-8"
            )
            records = adoption_status.inventory(workspace, policy=self._policy())
            states = {(record.kind, record.item): record.state for record in records}

        self.assertEqual(states["guide", "PROVIDER_GUIDE.md"], "stale")
        self.assertEqual(states["policy", "policy-caller"], "compatible")

    def test_mixed_case_checkouts_preserve_guide_and_caller_states(self):
        with tempfile.TemporaryDirectory() as temporary:
            workspace = self._workspace(Path(temporary))
            (workspace / "provider").rename(workspace / "Provider")
            consumer = (workspace / "consumer").rename(workspace / "Consumer")

            def states():
                records = adoption_status.inventory(workspace, policy=self._policy())
                return {record.kind: record.state for record in records}

            self.assertEqual(states(), {"guide": "current", "policy": "compatible"})
            guide = consumer / "PROVIDER_GUIDE.md"
            guide.write_text("old version\n", encoding="utf-8")
            self.assertEqual(states()["guide"], "stale")
            guide.unlink()
            self.assertEqual(states()["guide"], "missing")

    def test_exact_checkout_wins_and_ambiguous_fallback_is_unavailable(self):
        with tempfile.TemporaryDirectory() as temporary:
            workspace = self._workspace(Path(temporary))
            if (workspace / "Consumer").exists():
                self.skipTest("Requires case-sensitive checkout names")
            (workspace / "Consumer").mkdir()
            (workspace / "CONSUMER").mkdir()
            records = adoption_status.inventory(workspace, policy=self._policy())
            self.assertEqual({r.state for r in records}, {"current", "compatible"})

            (workspace / "consumer").rename(workspace / "other")
            records = adoption_status.inventory(workspace, policy=self._policy())
            self.assertEqual({r.observed for r in records}, {"<consumer-unavailable>"})

    def test_central_receipt_uses_the_audited_checkout(self):
        policy = self._policy()
        policy["policies"]["adoption-lifecycle"] = {
            "require-latest-policy": True,
            "include-central": True,
        }
        with tempfile.TemporaryDirectory() as temporary:
            workspace = self._workspace(Path(temporary))
            central = workspace / "MolSysSuite"
            workflows = central / ".github/workflows"
            workflows.mkdir(parents=True)
            (workflows / "audit.yml").write_text("name: audit\n", encoding="utf-8")
            (central / "suite.toml").write_text(
                '[governance]\npolicy-release = "policy-v9.1.0"\n'
                "[policies.adoption-lifecycle]\nrequire-latest-policy = true\n",
                encoding="utf-8",
            )
            receipt = workspace / "receipt.json"
            argv = [
                "adoption_status.py",
                str(workspace),
                "--repository",
                "molsyssuite",
                "--receipt",
                str(receipt),
                "--check",
            ]
            with (
                mock.patch.object(adoption_status, "_load_policy", return_value=policy),
                mock.patch.object(sys, "argv", argv),
                mock.patch.object(
                    subprocess, "check_output", return_value="a" * 40
                ) as git,
                redirect_stdout(io.StringIO()),
            ):
                self.assertEqual(adoption_status.main(), 0)
            report = json.loads(receipt.read_text(encoding="utf-8"))
            self.assertEqual(report["records"][0]["state"], "current")
            self.assertEqual(report["sources"][0]["source_commit"], "a" * 40)
            self.assertIn(
                ".github/workflows/audit.yml", report["sources"][0]["workflow_sha256"]
            )
            self.assertTrue(Path(git.call_args.args[0][2]).samefile(central))

    def test_current_caller_and_excluded_release(self):
        with tempfile.TemporaryDirectory() as temporary:
            workspace = self._workspace(Path(temporary))
            workflow = workspace / "consumer/.github/workflows/policy.yml"
            workflow.write_text(
                workflow.read_text(encoding="utf-8").replace(
                    "policy-v9.0.0", "policy-v9.1.0"
                ),
                encoding="utf-8",
            )
            records = adoption_status.inventory(workspace, policy=self._policy())
            record = next(record for record in records if record.kind == "policy")
            self.assertEqual(record.state, "current")

            workflow.write_text(
                workflow.read_text(encoding="utf-8").replace(
                    "policy-v9.1.0", "policy-v9.0.7"
                ),
                encoding="utf-8",
            )
            records = adoption_status.inventory(workspace, policy=self._policy())
            record = next(record for record in records if record.kind == "policy")
            self.assertEqual(record.state, "stale")

    def test_transition_caller_requires_reviewed_snapshot_or_local_ruff(self):
        policy = self._policy()
        policy["policies"]["python"]["transition"]["components"] = [
            {"name": "consumer", "state": "admitted"}
        ]
        with tempfile.TemporaryDirectory() as temporary:
            workspace = self._workspace(Path(temporary))
            workflow = workspace / "consumer/.github/workflows/policy.yml"
            records = adoption_status.inventory(workspace, policy=policy)
            record = next(record for record in records if record.kind == "policy")
            self.assertEqual(record.state, "stale")

            workflow.write_text(
                workflow.read_text(encoding="utf-8")
                + "\nrun: ruff check .\nrun: ruff format --check .\n",
                encoding="utf-8",
            )
            records = adoption_status.inventory(workspace, policy=policy)
            record = next(record for record in records if record.kind == "policy")
            self.assertEqual(record.state, "compatible")

            policy["governance"]["transition-compatible-policy-releases"] = [
                "policy-v9.0.0"
            ]
            workflow.write_text(
                "uses: uibcdf/molsyssuite/.github/workflows/"
                "check-python-repository.yaml@policy-v9.0.0\n",
                encoding="utf-8",
            )
            records = adoption_status.inventory(workspace, policy=policy)
            record = next(record for record in records if record.kind == "policy")
            self.assertEqual(record.state, "compatible")

    def test_stale_policy_caller_names_the_owner_and_next_action(self):
        with tempfile.TemporaryDirectory() as temporary:
            workspace = self._workspace(Path(temporary))
            workflow = workspace / "consumer/.github/workflows/policy.yml"
            workflow.write_text(
                workflow.read_text(encoding="utf-8").replace(
                    "policy-v9.0.0", "policy-v8.0.0"
                ),
                encoding="utf-8",
            )
            records = adoption_status.inventory(workspace, policy=self._policy())
            record = next(record for record in records if record.kind == "policy")

        self.assertEqual(record.state, "stale")
        self.assertEqual(record.owner, "uibcdf/consumer")
        self.assertEqual(record.expected, "policy-v9.1.0")
        self.assertIn("policy-v9.0.0", record.next_action)

    def test_expired_or_unregistered_exceptions_are_rejected(self):
        policy = self._policy()
        policy["adoption-exceptions"] = [
            {
                "kind": "guide",
                "repository": "uibcdf/unknown",
                "item": "PROVIDER_GUIDE.md",
                "issue": "uibcdf/unknown#1",
                "reason": "Temporary test exception.",
                "expires-on": "2020-01-01",
                "removal-condition": "Adopt the canonical guide.",
            }
        ]

        errors = adoption_status.validate_exceptions(policy)

        self.assertTrue(any("unknown repository" in error for error in errors))
        self.assertTrue(any("expired" in error for error in errors))


class ComponentIssueLabelTests(unittest.TestCase):
    def _policy(self) -> dict[str, object]:
        return {
            "governance": {"repository": "uibcdf/molsyssuite"},
            "policies": {
                "cross-component-issue-labels": {
                    "prefix": "component:",
                    "color": "1d76db",
                    "description-template": (
                        "Cross-component relationship with {repository}"
                    ),
                }
            },
            "members": [
                {"name": "molsysmt", "repository": "uibcdf/molsysmt"},
                {"name": "bindingmt", "repository": "uibcdf/bindingmt"},
                {"name": "ackredit", "repository": "uibcdf/ackredit"},
            ],
        }

    def test_catalog_is_derived_from_registered_members(self):
        catalog = component_issue_labels.catalog(self._policy())

        self.assertEqual(
            catalog["bindingmt"],
            component_issue_labels.LabelSpec(
                name="component:bindingmt",
                color="1d76db",
                description="Cross-component relationship with uibcdf/bindingmt",
            ),
        )
        self.assertNotIn("molsyssuite", catalog)

    def test_analysis_distinguishes_stale_unknown_self_and_missing_labels(self):
        labels = [
            {
                "name": "component:bindingmt",
                "color": "ffffff",
                "description": "Old description",
            },
            {
                "name": "component:unknown",
                "color": "1d76db",
                "description": "Unknown component",
            },
            {
                "name": "component:molsysmt",
                "color": "1d76db",
                "description": "Self relationship",
            },
            {
                "name": "argdigest",
                "color": "c5def5",
                "description": "Area: argdigest",
            },
        ]

        findings, actions = component_issue_labels.analyze(
            "uibcdf/molsysmt",
            labels,
            self._policy(),
            required_components=["bindingmt", "ackredit"],
        )

        self.assertEqual(
            {(finding.code, finding.label) for finding in findings},
            {
                ("STALE", "component:bindingmt"),
                ("UNKNOWN", "component:unknown"),
                ("SELF", "component:molsysmt"),
                ("MISSING", "component:ackredit"),
            },
        )
        self.assertEqual(
            {(action.operation, action.spec.name) for action in actions},
            {
                ("update", "component:bindingmt"),
                ("create", "component:ackredit"),
            },
        )

    def test_stale_repair_uses_supported_cli_without_recreating_the_label(self):
        _, actions = component_issue_labels.analyze(
            "uibcdf/molsysmt",
            [{"name": "component:bindingmt", "color": "ffffff"}],
            self._policy(),
            required_components=["bindingmt", "ackredit"],
        )
        with mock.patch.object(component_issue_labels, "_run_gh") as run_gh:
            for action in actions:
                component_issue_labels._apply(action)

        commands = {call.args[0][2]: call.args[0] for call in run_gh.call_args_list}
        self.assertEqual(commands["component:bindingmt"][:2], ["label", "edit"])
        self.assertEqual(commands["component:ackredit"][:2], ["label", "create"])
        for command in commands.values():
            self.assertEqual(command[command.index("--repo") + 1], "uibcdf/molsysmt")
            self.assertEqual(command[command.index("--color") + 1], "1d76db")
            self.assertEqual(
                command[command.index("--description") + 1],
                f"Cross-component relationship with uibcdf/{command[2].split(':')[1]}",
            )

    def test_unknown_requested_component_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "unknown component"):
            component_issue_labels.analyze(
                "uibcdf/molsysmt",
                [],
                self._policy(),
                required_components=["not-registered"],
            )

    def test_hosted_audit_is_scheduled_and_read_only(self):
        workflow = (
            ROOT / ".github/workflows/audit-component-issue-labels.yaml"
        ).read_text(encoding="utf-8")

        self.assertIn("schedule:", workflow)
        self.assertIn("component_issue_labels.py", workflow)
        self.assertIn("issues: read", workflow)
        self.assertNotIn("--write", workflow)


class RepositoryBadgeTests(unittest.TestCase):
    def test_every_member_has_one_accepted_display_role(self):
        data = tomllib.loads((ROOT / "suite.toml").read_text(encoding="utf-8"))
        roles = {member["name"]: member["role"] for member in data["members"]}

        self.assertEqual(
            roles,
            {
                "smonitor": "support-library",
                "argdigest": "support-library",
                "depdigest": "support-library",
                "pyunitwizard": "support-library",
                "pytest-receptor": "developer-tool",
                "gh-run-receptor": "developer-tool",
                "molsysmt": "scientific-component",
                "molsysviewer": "scientific-component",
                "topomt": "scientific-component",
                "pharmacophoremt": "scientific-component",
                "elastnetmt": "scientific-component",
                "lindelint": "developer-tool",
                "ackredit": "support-library",
                "bindingmt": "scientific-component",
                "molsys-ai": "specialist-subsystem",
                "opencastp": "support-library",
                "peptidemt": "scientific-component",
                "allomt": "scientific-component",
                "molsyssketcher": "scientific-component",
                "landscapemt": "scientific-component",
                "viablemt": "scientific-component",
                "membranemt": "scientific-component",
                "truxy": "support-library",
                "modelmt": "scientific-component",
                "metabasis": "scientific-component",
                "proteinmt": "scientific-component",
            },
        )
        self.assertEqual(set(roles.values()), set(repository_badges.ROLE_LABELS))

    def test_role_badges_use_canonical_static_shields_urls(self):
        repositories = {
            "scientific-component": "uibcdf/molsysmt",
            "support-library": "uibcdf/pyunitwizard",
            "developer-tool": "uibcdf/gh-run-receptor",
            "specialist-subsystem": "uibcdf/molsys-ai",
        }
        self.assertEqual(
            repository_badges.ROLE_COLORS,
            {
                "scientific-component": "0b7285",
                "support-library": "2563eb",
                "developer-tool": "6f42c1",
                "specialist-subsystem": "8b5cf6",
            },
        )

        data = repository_badges.load_registry()
        for role, repository in repositories.items():
            label = repository_badges.ROLE_LABELS[role].replace(" ", "%20")
            snippet = repository_badges.render_snippet(data, repository)
            self.assertIn(
                f"https://img.shields.io/badge/MolSysSuite-{label}-"
                f"{repository_badges.ROLE_COLORS[role]}?labelColor=24292f",
                snippet,
            )
        self.assertEqual(list((ROOT / "assets" / "badges").glob("*.svg")), [])

    def test_canonical_snippet_is_generated_from_the_registry(self):
        data = repository_badges.load_registry()
        snippet = repository_badges.render_snippet(data, "uibcdf/pyunitwizard")

        self.assertIn(
            "img.shields.io/badge/MolSysSuite-support%20library-2563eb"
            "?labelColor=24292f",
            snippet,
        )
        self.assertIn(
            "uibcdf/pyunitwizard/actions/workflows/molsyssuite-policy.yml", snippet
        )
        self.assertIn("Python-3.11%20%7C%203.12%20%7C%203.13%20%7C%203.14", snippet)
        self.assertIn("img.shields.io/github/license/uibcdf/pyunitwizard", snippet)

    def test_identity_snippet_does_not_waive_remaining_badge_checks(self):
        data = repository_badges.load_registry()
        for repository in ("uibcdf/truxy", "uibcdf/membranemt"):
            with (
                self.subTest(repository=repository),
                tempfile.TemporaryDirectory() as temp,
            ):
                args = [
                    "repository_badges",
                    "snippet",
                    "--identity-only",
                    "--repository",
                    repository,
                ]
                stdout = io.StringIO()
                with mock.patch.object(sys, "argv", args), redirect_stdout(stdout):
                    self.assertEqual(repository_badges.main(), 0)
                identity = stdout.getvalue()
                baseline = repository_badges.render_snippet(data, repository)
                self.assertEqual(identity, baseline.splitlines()[0] + "\n")
                root = Path(temp)
                (root / "README.md").write_text(identity, encoding="utf-8")
                self.assertEqual(
                    {
                        f.code
                        for f in repository_badges.validate_readme(
                            root, repository, data
                        )
                    },
                    {"POLICY_BADGE", "PYTHON_BADGE", "LICENSE_BADGE"},
                )

    def test_python_badge_claims_transition_only_after_admission(self):
        data = copy.deepcopy(repository_badges.load_registry())
        transition = data["policies"]["python"]["transition"]
        pytest_receptor = next(
            component
            for component in transition["components"]
            if component["name"] == "pytest-receptor"
        )
        pytest_receptor["state"] = "admitted"

        admitted = repository_badges.render_snippet(data, "uibcdf/pytest-receptor")
        gh_run_receptor = next(
            component
            for component in transition["components"]
            if component["name"] == "gh-run-receptor"
        )
        gh_run_receptor["state"] = "authorized"
        authorized = repository_badges.render_snippet(data, "uibcdf/gh-run-receptor")

        self.assertIn("Python-3.11%20%7C%203.12%20%7C%203.13%20%7C%203.14", admitted)
        self.assertIn("Python 3.11 | 3.12 | 3.13 | 3.14", admitted)
        self.assertIn("Python-3.11%20%7C%203.12%20%7C%203.13", authorized)
        self.assertNotIn("%7C%203.14", authorized)

    def test_canonical_snippet_passes_the_offline_validator(self):
        data = repository_badges.load_registry()
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "README.md").write_text(
                "# Example\n\n"
                + repository_badges.render_snippet(data, "uibcdf/pyunitwizard"),
                encoding="utf-8",
            )
            findings = repository_badges.validate_readme(
                root, "uibcdf/pyunitwizard", data
            )

        self.assertEqual(findings, [])

    def test_missing_baseline_badges_are_independent_findings(self):
        data = repository_badges.load_registry()
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "README.md").write_text("# Example\n", encoding="utf-8")
            findings = repository_badges.validate_readme(
                root, "uibcdf/pyunitwizard", data
            )

        self.assertEqual(
            {finding.code for finding in findings},
            {"IDENTITY_BADGE", "POLICY_BADGE", "PYTHON_BADGE", "LICENSE_BADGE"},
        )

    def test_badge_order_and_foreign_workflow_targets_are_rejected(self):
        data = repository_badges.load_registry()
        badges = repository_badges.canonical_badges(data, "uibcdf/pyunitwizard")
        wrong_order = [badges[1], badges[0], *badges[2:]]
        foreign = (
            "[![Foreign CI](https://github.com/uibcdf/molsysmt/actions/workflows/CI.yaml/"
            "badge.svg)](https://github.com/uibcdf/molsysmt/actions/workflows/CI.yaml)"
        )
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "README.md").write_text(
                "# Example\n\n"
                + "\n".join(badge.markdown for badge in wrong_order)
                + "\n"
                + foreign,
                encoding="utf-8",
            )
            findings = repository_badges.validate_readme(
                root, "uibcdf/pyunitwizard", data
            )

        self.assertEqual(
            {finding.code for finding in findings},
            {"BADGE_ORDER", "FOREIGN_WORKFLOW_BADGE"},
        )

    def test_badge_for_another_role_is_rejected(self):
        data = repository_badges.load_registry()
        snippet = repository_badges.render_snippet(data, "uibcdf/pyunitwizard")
        wrong = snippet.replace(
            "support%20library-2563eb", "scientific%20component-0b7285"
        )
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "README.md").write_text(wrong, encoding="utf-8")
            findings = repository_badges.validate_readme(
                root, "uibcdf/pyunitwizard", data
            )

        self.assertEqual(
            {finding.code for finding in findings},
            {"IDENTITY_BADGE", "WRONG_IDENTITY_BADGE"},
        )

    def test_badge_policy_records_truthful_capability_boundaries(self):
        policy = (ROOT / "devguide/repository_badges.md").read_text(encoding="utf-8")
        policy = " ".join(policy.split())

        for requirement in (
            "Identity is not health",
            "absence is better than an unsupported claim",
            "default branch",
            "networked audit",
            "incubating",
            "renderer, not the authority",
        ):
            self.assertIn(requirement, policy)


class StarterKitTests(unittest.TestCase):
    def setUp(self):
        # Generation fixtures use the reviewed working policy; the separate
        # publication/admission tests exercise immutable Git snapshots.
        patcher = mock.patch.object(
            bootstrap_component,
            "_published_policy",
            return_value=suite_policy.load_effective_registry(),
        )
        patcher.start()
        self.addCleanup(patcher.stop)

    def test_generated_pip_lane_reports_a_new_required_suite_dependency(self):
        with tempfile.TemporaryDirectory() as temporary:
            target = Path(temporary) / "topomt"
            bootstrap_component.bootstrap(
                target, "uibcdf/topomt", "Topological molecular analysis"
            )
            pyproject = target / "pyproject.toml"
            pyproject.write_text(
                pyproject.read_text(encoding="utf-8").replace(
                    'dynamic = ["version"]',
                    'dynamic = ["version"]\ndependencies = ["smonitor>=0.16.0"]',
                ),
                encoding="utf-8",
            )

            findings = check_repository.check(target, "uibcdf/topomt")

        self.assertIn("SIBLING_CI_ROUTE", {finding.code for finding in findings})

    def test_python_starter_routes_current_and_historical_issue_numbers(self):
        with tempfile.TemporaryDirectory() as temporary:
            target = Path(temporary) / "truxy"
            bootstrap_component.bootstrap(target, "uibcdf/truxy", "Geometry tools")
            template = (target / "devguide/templates/report.md").read_text()
            queue = target / "devguide/pending_bugs"
            owner = "https://git.uibcdf.org/MolI/truxy/issues/17"
            central = "https://git.uibcdf.org/MolI/MolSysSuite/issues/143"
            sample = "https://git.uibcdf.org/MolI/truxy/issues/1"
            self.assertIn("issue: " + sample, template)
            current = queue / "current.md"
            current.write_text(
                template.replace(sample, owner).replace(
                    "blocked_by: []", f"blocked_by: [{central}, uibcdf/topomt#1]"
                )
            )
            (queue / "history.md").write_text(
                template.replace(sample, "uibcdf/truxy#17")
            )

            def generate(*args):
                return subprocess.run(
                    [sys.executable, "devtools/devguide_index.py", *args],
                    cwd=target,
                    check=False,
                    capture_output=True,
                    text=True,
                    timeout=30,
                )

            result = generate()
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(generate("--check").returncode, 0)
            index = (queue / "README.md").read_text()
            self.assertIn(f"[#17]({owner})", index)
            self.assertIn("[#17](https://github.com/uibcdf/truxy/issues/17)", index)
            for invalid in (
                central,
                owner + "/comments",
                owner.replace("/17", "/0"),
                owner.replace("git.uibcdf.org", "other.example"),
            ):
                with self.subTest(issue=invalid):
                    current.write_text(template.replace(sample, invalid))
                    self.assertIn("current.md: use ", generate().stderr)

    def test_generated_repository_passes_the_common_offline_gates(self):
        with tempfile.TemporaryDirectory() as temporary:
            target = Path(temporary) / "topomt"
            bootstrap_component.bootstrap(
                target,
                "uibcdf/topomt",
                "Topological molecular analysis",
            )

            findings = check_repository.check(target, "uibcdf/topomt")
            index = subprocess.run(
                [sys.executable, "devtools/devguide_index.py", "--check"],
                cwd=target,
                capture_output=True,
                check=False,
                text=True,
                timeout=30,
            )
            smoke_program = (
                "from pathlib import Path; import topomt; "
                "assert Path(topomt.__file__).resolve() == Path('topomt/__init__.py').resolve(); "
                "assert topomt.__doc__"
            )
            import_smoke = subprocess.run(
                [
                    sys.executable,
                    "-c",
                    smoke_program,
                ],
                cwd=target,
                capture_output=True,
                check=False,
                text=True,
                timeout=30,
            )
            texts = "\n".join(
                path.read_text(encoding="utf-8")
                for path in target.rglob("*")
                if path.is_file()
                and path.suffix in {".md", ".py", ".toml", ".yml", ".yaml"}
            )
            pyproject = tomllib.loads(
                (target / "pyproject.toml").read_text(encoding="utf-8")
            )
            workflow = (target / ".github/workflows/ci.yml").read_text(encoding="utf-8")
            root_agents = (target / "AGENTS.md").read_text(encoding="utf-8")
            devguide_agents = (target / "devguide/AGENTS.md").read_text(
                encoding="utf-8"
            )
            test_environment = (target / "devtools/conda-envs/test_env.yaml").read_text(
                encoding="utf-8"
            )
            development_environment = (
                target / "devtools/conda-envs/development_env.yaml"
            ).read_text(encoding="utf-8")

        self.assertEqual(findings, [])
        self.assertIn("devguide/AGENTS.md", root_agents)
        self.assertIn("Read and follow `MOLSYSSUITE_GUIDE.md`", root_agents)
        self.assertIn("take precedence over this file", root_agents)
        self.assertNotIn("## Public release titles", root_agents)
        self.assertIn("../AGENTS.md", devguide_agents)
        self.assertIn("reporting_protocol.md", devguide_agents)
        self.assertIn("pending_bugs/", devguide_agents)
        self.assertIn("archive/", devguide_agents)
        self.assertEqual(index.returncode, 0, index.stdout + index.stderr)
        self.assertEqual(
            import_smoke.returncode,
            0,
            import_smoke.stdout + import_smoke.stderr,
        )
        self.assertNotIn("__COMPONENT_NAME__", texts)
        self.assertNotIn("__PACKAGE_NAME__", texts)
        self.assertNotIn("__REPOSITORY__", texts)
        self.assertIn("mamba-org/setup-micromamba@", workflow)
        self.assertIn("pip install --no-deps --no-build-isolation .", workflow)
        self.assertNotIn("pythonpath", pyproject["tool"]["pytest"]["ini_options"])
        self.assertIn("pytest-receptor ==1.1.0", test_environment)
        self.assertIn("python=3.14", development_environment)
        self.assertIn("import topomt", texts)
        self.assertIn("version", pyproject["project"]["dynamic"])
        tag2version = pyproject["tool"]["versioningit"]["tag2version"]
        self.assertEqual(
            tag2version["regex"],
            (
                r"^(?P<version>(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)"
                r"\.(0|[1-9][0-9]*))$"
            ),
        )
        self.assertIs(tag2version["require-match"], True)
        self.assertNotIn("tag-filter", pyproject["tool"]["versioningit"]["vcs"])

    def test_package_cannot_replace_a_starter_directory(self):
        with tempfile.TemporaryDirectory() as temporary:
            target = Path(temporary) / "topomt"
            for name in ("tests", "devtools", "devguide"):
                with self.subTest(package=name):
                    with self.assertRaisesRegex(ValueError, "conflicts"):
                        bootstrap_component.bootstrap(
                            target, "uibcdf/topomt", "Topography", package=name
                        )
                    self.assertFalse(target.exists())

    def test_generator_rejects_unregistered_and_nonempty_destinations(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            with self.assertRaisesRegex(ValueError, "registered in suite.toml"):
                bootstrap_component.bootstrap(
                    root / "unknown", "uibcdf/unknown", "Unknown component"
                )
            occupied = root / "topomt"
            occupied.mkdir()
            (occupied / "human-work.txt").write_text("keep", encoding="utf-8")
            with self.assertRaises(FileExistsError):
                bootstrap_component.bootstrap(
                    occupied, "uibcdf/topomt", "Topological molecular analysis"
                )
            self.assertEqual(
                (occupied / "human-work.txt").read_text(encoding="utf-8"), "keep"
            )


class RepositoryConformanceTests(unittest.TestCase):
    def setUp(self):
        # These historical textual fixtures exercise frozen capability gates,
        # not latest-policy adoption. The latter uses actual YAML job callers
        # and independent CLI/checker controls in test_policy_adoption.py.
        policy = suite_policy.load_effective_registry()
        policy["policies"]["adoption-lifecycle"]["require-latest-policy"] = False
        patcher = mock.patch.object(
            check_repository, "_load_policy", return_value=policy
        )
        patcher.start()
        self.addCleanup(patcher.stop)

    def _repository(
        self,
        root: Path,
        conforming: bool,
        repository: str = "uibcdf/pyunitwizard",
    ) -> None:
        (root / ".github/workflows").mkdir(parents=True)
        if conforming:
            pyproject = """\
[project]
name = "pyunitwizard"
version = "1.2.3"
requires-python = ">=3.11.0,<3.15.0"

[tool.ruff]
target-version = "py311"
extend-exclude = ["MOLSYSSUITE_GUIDE.md"]

[tool.ruff.lint]
select = ["E4", "E7", "E9", "F", "I"]
"""
            workflow = """\
python-version: ["3.11", "3.12", "3.13", "3.14"]
run: ruff check .
run: ruff format --check .
uses: uibcdf/molsyssuite/.github/workflows/check-python-repository.yaml@policy-v1.4.6
"""
            agents = "Suite-wide reporting belongs to uibcdf/molsyssuite.\n"
            agents += "Read MOLSYSSUITE_GUIDE.md for suite governance.\n"
        else:
            pyproject = """\
[project]
name = "pyunitwizard"
version = "v1.2.3"
requires-python = ">=3.10"

[tool.black]
line-length = 88
"""
            workflow = 'python-version: "3.10"\nrun: flake8 .\n'
            agents = "Only local instructions.\n"
        (root / "pyproject.toml").write_text(pyproject, encoding="utf-8")
        (root / ".github/workflows/tests.yaml").write_text(workflow, encoding="utf-8")
        (root / "AGENTS.md").write_text(agents, encoding="utf-8")
        (root / "README.md").write_text(
            "# PyUnitWizard\n\n"
            + repository_badges.render_snippet(
                repository_badges.load_registry(),
                repository,
            ),
            encoding="utf-8",
        )
        if conforming:
            (root / "MOLSYSSUITE_GUIDE.md").write_bytes(
                (ROOT / "MOLSYSSUITE_GUIDE.md").read_bytes()
            )

    def test_a_conforming_python_member_has_no_findings(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self._repository(root, conforming=True)
            before = {
                path.relative_to(root): path.read_bytes()
                for path in root.rglob("*")
                if path.is_file()
            }
            findings = check_repository.check(root, "uibcdf/pyunitwizard")
            after = {
                path.relative_to(root): path.read_bytes()
                for path in root.rglob("*")
                if path.is_file()
            }
        self.assertEqual(findings, [])
        self.assertEqual(after, before)

    def test_noarch_recipe_requires_every_project_script_launcher(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self._repository(root, conforming=True)
            pyproject = root / "pyproject.toml"
            pyproject.write_text(
                pyproject.read_text(encoding="utf-8")
                + "\n[project.scripts]\nexample = 'example.cli:main'\n",
                encoding="utf-8",
            )
            recipe = root / "devtools/conda-build/meta.yaml"
            recipe.parent.mkdir(parents=True)
            recipe.write_text(
                "build:\n  noarch: python\ntest:\n  commands:\n    - example --help\n",
                encoding="utf-8",
            )
            findings = check_repository.check(root, "uibcdf/pyunitwizard")

        self.assertEqual(
            [finding.code for finding in findings], ["NOARCH_ENTRY_POINTS"]
        )
        self.assertIn("missing: example", findings[0].message)

    def test_noarch_recipe_accepts_exact_script_names_and_targets(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self._repository(root, conforming=True)
            pyproject = root / "pyproject.toml"
            pyproject.write_text(
                pyproject.read_text(encoding="utf-8")
                + "\n[project.scripts]\nexample = 'example.cli:main'\n"
                + "example-qt = 'example.qt:main'\n",
                encoding="utf-8",
            )
            recipe = root / "devtools/conda-build/meta.yaml"
            recipe.parent.mkdir(parents=True)
            recipe.write_text(
                "build:\n  noarch: python\n  entry_points:\n"
                "    - example = example.cli:main\n"
                "    - example-qt = example.qt:main\n",
                encoding="utf-8",
            )
            findings = check_repository.check(root, "uibcdf/pyunitwizard")

        self.assertEqual(findings, [])

    def test_noarch_recipe_accepts_indentless_yaml_sequence(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self._repository(root, conforming=True)
            pyproject = root / "pyproject.toml"
            pyproject.write_text(
                pyproject.read_text(encoding="utf-8")
                + "\n[project.scripts]\nexample = 'example.cli:main'\n",
                encoding="utf-8",
            )
            recipe = root / "devtools/conda-build/meta.yaml"
            recipe.parent.mkdir(parents=True)
            recipe.write_text(
                "build:\n  noarch: python\n  entry_points:\n"
                "  - example = example.cli:main\nrequirements:\n",
                encoding="utf-8",
            )
            findings = check_repository.check(root, "uibcdf/pyunitwizard")

        self.assertEqual(findings, [])

    def test_noarch_recipe_accepts_inline_yaml_sequence(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self._repository(root, conforming=True)
            pyproject = root / "pyproject.toml"
            pyproject.write_text(
                pyproject.read_text(encoding="utf-8")
                + "\n[project.scripts]\nexample = 'example.cli:main'\n",
                encoding="utf-8",
            )
            recipe = root / "devtools/conda-build/meta.yaml"
            recipe.parent.mkdir(parents=True)
            recipe.write_text(
                'build:\n  noarch: python\n  entry_points: ["example = example.cli:main"]\n',
                encoding="utf-8",
            )
            findings = check_repository.check(root, "uibcdf/pyunitwizard")

        self.assertEqual(findings, [])

    def test_noarch_recipe_rejects_extra_and_mismatched_launchers(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self._repository(root, conforming=True)
            pyproject = root / "pyproject.toml"
            pyproject.write_text(
                pyproject.read_text(encoding="utf-8")
                + "\n[project.scripts]\nexample = 'example.cli:main'\n",
                encoding="utf-8",
            )
            recipe = root / "devtools/conda-build/meta.yaml"
            recipe.parent.mkdir(parents=True)
            recipe.write_text(
                "build:\n  noarch: python\n  entry_points:\n"
                "    - example = example.old:main\n"
                "    - old = example.old:main\n",
                encoding="utf-8",
            )
            findings = check_repository.check(root, "uibcdf/pyunitwizard")

        self.assertEqual(
            [finding.code for finding in findings], ["NOARCH_ENTRY_POINTS"]
        )
        self.assertIn("unexpected: old", findings[0].message)
        self.assertIn("target mismatch: example", findings[0].message)

    def test_non_noarch_recipe_is_outside_launcher_rule(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self._repository(root, conforming=True)
            pyproject = root / "pyproject.toml"
            pyproject.write_text(
                pyproject.read_text(encoding="utf-8")
                + "\n[project.scripts]\nexample = 'example.cli:main'\n",
                encoding="utf-8",
            )
            recipe = root / "devtools/conda-build/meta.yaml"
            recipe.parent.mkdir(parents=True)
            recipe.write_text("build:\n  number: 0\n", encoding="utf-8")
            findings = check_repository.check(root, "uibcdf/pyunitwizard")

        self.assertEqual(findings, [])

    def test_noarch_launcher_exception_requires_an_unexpired_member_review(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self._repository(root, conforming=True)
            pyproject = root / "pyproject.toml"
            pyproject.write_text(
                pyproject.read_text(encoding="utf-8")
                + "\n[project.scripts]\nexample = 'example.cli:main'\n",
                encoding="utf-8",
            )
            recipe = root / "devtools/conda-build/meta.yaml"
            recipe.parent.mkdir(parents=True)
            recipe.write_text("build:\n  noarch: python\n", encoding="utf-8")
            policy = suite_policy.load_effective_registry()
            review = next(
                entry
                for entry in policy["python-distribution-reviews"]
                if entry["repository"] == "uibcdf/pyunitwizard"
            )
            review.update(
                {
                    "state": "excepted",
                    "review-issue": "uibcdf/pyunitwizard#1",
                    "reason": "Windows launcher migration",
                    "owner": "PyUnitWizard maintainers",
                    "expires-on": "2099-01-01",
                    "removal-condition": "Publish a verified launcher build",
                }
            )
            with mock.patch.object(
                check_repository, "_load_policy", return_value=policy
            ):
                excepted = check_repository.check(root, "uibcdf/pyunitwizard")
                review["expires-on"] = "2000-01-01"
                expired = check_repository.check(root, "uibcdf/pyunitwizard")

        self.assertNotIn("NOARCH_ENTRY_POINTS", {finding.code for finding in excepted})
        self.assertIn("NOARCH_ENTRY_POINTS", {finding.code for finding in expired})

    def test_required_sibling_dependency_rejects_the_pip_only_ci_lane(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self._repository(root, conforming=True)
            pyproject = root / "pyproject.toml"
            pyproject.write_text(
                pyproject.read_text(encoding="utf-8").replace(
                    'version = "1.2.3"',
                    'version = "1.2.3"\ndependencies = ["SMonitor>=0.16.0"]',
                ),
                encoding="utf-8",
            )
            workflow = root / ".github/workflows/tests.yaml"
            workflow.write_text(
                workflow.read_text(encoding="utf-8")
                + "\nrun: python -m pip install -e '.[test]'\n",
                encoding="utf-8",
            )

            findings = check_repository.check(root, "uibcdf/pyunitwizard")

        self.assertEqual([finding.code for finding in findings], ["SIBLING_CI_ROUTE"])
        self.assertIn("smonitor", findings[0].message)

    def test_required_sibling_dependency_accepts_a_conda_ci_environment(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self._repository(root, conforming=True)
            pyproject = root / "pyproject.toml"
            pyproject.write_text(
                pyproject.read_text(encoding="utf-8").replace(
                    'version = "1.2.3"',
                    'version = "1.2.3"\ndependencies = ["smonitor"]',
                ),
                encoding="utf-8",
            )
            environment = root / "devtools/conda-envs/test_env.yaml"
            environment.parent.mkdir(parents=True)
            environment.write_text(
                "channels:\n  - uibcdf\n  - conda-forge\n"
                "dependencies:\n  - python=3.13\n  - smonitor\n",
                encoding="utf-8",
            )
            workflow = root / ".github/workflows/tests.yaml"
            workflow.write_text(
                workflow.read_text(encoding="utf-8")
                + "\nuses: mamba-org/setup-micromamba@v3.2.1\n"
                + "environment-file: devtools/conda-envs/test_env.yaml\n",
                encoding="utf-8",
            )

            findings = check_repository.check(root, "uibcdf/pyunitwizard")

        self.assertNotIn("SIBLING_CI_ROUTE", {finding.code for finding in findings})

    def test_required_sibling_dependency_accepts_a_pinned_source_install(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self._repository(root, conforming=True)
            pyproject = root / "pyproject.toml"
            pyproject.write_text(
                pyproject.read_text(encoding="utf-8").replace(
                    'version = "1.2.3"',
                    'version = "1.2.3"\ndependencies = ["smonitor"]',
                ),
                encoding="utf-8",
            )
            workflow = root / ".github/workflows/tests.yaml"
            workflow.write_text(
                workflow.read_text(encoding="utf-8")
                + "\nrun: python -m pip install "
                + "git+https://github.com/uibcdf/smonitor@"
                + "0123456789abcdef0123456789abcdef01234567\n",
                encoding="utf-8",
            )

            findings = check_repository.check(root, "uibcdf/pyunitwizard")

        self.assertNotIn("SIBLING_CI_ROUTE", {finding.code for finding in findings})

    def test_required_sibling_dependency_accepts_referenced_pinned_requirements(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self._repository(root, conforming=True)
            pyproject = root / "pyproject.toml"
            pyproject.write_text(
                pyproject.read_text(encoding="utf-8").replace(
                    'version = "1.2.3"',
                    'version = "1.2.3"\ndependencies = ["smonitor", "argdigest"]',
                ),
                encoding="utf-8",
            )
            requirements = (
                root / "devtools/requirements/controlled_suite_dependencies.txt"
            )
            requirements.parent.mkdir(parents=True)
            requirements.write_text(
                "git+https://github.com/uibcdf/smonitor@"
                "0123456789abcdef0123456789abcdef01234567\n"
                "git+https://github.com/uibcdf/argdigest@"
                "0123456789abcdef0123456789abcdef01234567\n",
                encoding="utf-8",
            )
            workflow = root / ".github/workflows/tests.yaml"
            workflow.write_text(
                workflow.read_text(encoding="utf-8")
                + "\n- name: Install pinned siblings\n"
                + "  run: python -m pip install --no-deps "
                + "-r devtools/requirements/controlled_suite_dependencies.txt\n",
                encoding="utf-8",
            )

            findings = check_repository.check(root, "uibcdf/pyunitwizard")

        self.assertNotIn("SIBLING_CI_ROUTE", {finding.code for finding in findings})

    def test_required_sibling_dependency_rejects_floating_requirements(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self._repository(root, conforming=True)
            pyproject = root / "pyproject.toml"
            pyproject.write_text(
                pyproject.read_text(encoding="utf-8").replace(
                    'version = "1.2.3"',
                    'version = "1.2.3"\ndependencies = ["smonitor"]',
                ),
                encoding="utf-8",
            )
            requirements = (
                root / "devtools/requirements/controlled_suite_dependencies.txt"
            )
            requirements.parent.mkdir(parents=True)
            requirements.write_text(
                "git+https://github.com/uibcdf/smonitor@main\n", encoding="utf-8"
            )
            workflow = root / ".github/workflows/tests.yaml"
            workflow.write_text(
                workflow.read_text(encoding="utf-8")
                + "\n- name: Install floating sibling\n"
                + "  run: python -m pip install --no-deps "
                + "-r devtools/requirements/controlled_suite_dependencies.txt\n",
                encoding="utf-8",
            )

            findings = check_repository.check(root, "uibcdf/pyunitwizard")

        self.assertIn("SIBLING_CI_ROUTE", {finding.code for finding in findings})

    def test_required_sibling_dependency_accepts_conda_and_pinned_checkout(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self._repository(root, conforming=True)
            pyproject = root / "pyproject.toml"
            pyproject.write_text(
                pyproject.read_text(encoding="utf-8").replace(
                    'version = "1.2.3"',
                    'version = "1.2.3"\ndependencies = ["smonitor", "argdigest"]',
                ),
                encoding="utf-8",
            )
            environment = root / "devtools/conda-envs/test_env.yaml"
            environment.parent.mkdir(parents=True)
            environment.write_text(
                "channels:\n  - uibcdf\ndependencies:\n  - python\n  - smonitor\n",
                encoding="utf-8",
            )
            workflow = root / ".github/workflows/tests.yaml"
            workflow.write_text(
                workflow.read_text(encoding="utf-8")
                + "\n- name: Checkout ArgDigest\n"
                + "  uses: actions/checkout@v4\n"
                + "  with:\n"
                + "    repository: uibcdf/argdigest\n"
                + "    ref: 0123456789abcdef0123456789abcdef01234567\n"
                + "    path: .molsyssuite/argdigest\n"
                + "- name: Setup Conda\n"
                + "  uses: mamba-org/setup-micromamba@v3\n"
                + "  with:\n"
                + "    environment-file: devtools/conda-envs/test_env.yaml\n"
                + "- name: Install ArgDigest\n"
                + "  run: python -m pip install .molsyssuite/argdigest --no-deps\n",
                encoding="utf-8",
            )

            findings = check_repository.check(root, "uibcdf/pyunitwizard")

        self.assertNotIn("SIBLING_CI_ROUTE", {finding.code for finding in findings})

    def test_required_sibling_dependency_rejects_uninstalled_checkout(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self._repository(root, conforming=True)
            pyproject = root / "pyproject.toml"
            pyproject.write_text(
                pyproject.read_text(encoding="utf-8").replace(
                    'version = "1.2.3"',
                    'version = "1.2.3"\ndependencies = ["argdigest"]',
                ),
                encoding="utf-8",
            )
            workflow = root / ".github/workflows/tests.yaml"
            workflow.write_text(
                workflow.read_text(encoding="utf-8")
                + "\n- name: Checkout ArgDigest\n"
                + "  uses: actions/checkout@v4\n"
                + "  with:\n"
                + "    repository: uibcdf/argdigest\n"
                + "    ref: 0123456789abcdef0123456789abcdef01234567\n"
                + "    path: .molsyssuite/argdigest\n",
                encoding="utf-8",
            )

            findings = check_repository.check(root, "uibcdf/pyunitwizard")

        self.assertIn("SIBLING_CI_ROUTE", {finding.code for finding in findings})

    def test_required_sibling_dependency_rejects_a_floating_source_install(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self._repository(root, conforming=True)
            pyproject = root / "pyproject.toml"
            pyproject.write_text(
                pyproject.read_text(encoding="utf-8").replace(
                    'version = "1.2.3"',
                    'version = "1.2.3"\ndependencies = ["smonitor"]',
                ),
                encoding="utf-8",
            )
            workflow = root / ".github/workflows/tests.yaml"
            workflow.write_text(
                workflow.read_text(encoding="utf-8")
                + "\nrun: python -m pip install "
                + "git+https://github.com/uibcdf/smonitor@main\n",
                encoding="utf-8",
            )

            findings = check_repository.check(root, "uibcdf/pyunitwizard")

        self.assertIn("SIBLING_CI_ROUTE", {finding.code for finding in findings})

    def test_required_sibling_dependency_rejects_an_unexecuted_source_reference(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self._repository(root, conforming=True)
            pyproject = root / "pyproject.toml"
            pyproject.write_text(
                pyproject.read_text(encoding="utf-8").replace(
                    'version = "1.2.3"',
                    'version = "1.2.3"\ndependencies = ["smonitor"]',
                ),
                encoding="utf-8",
            )
            workflow = root / ".github/workflows/tests.yaml"
            workflow.write_text(
                workflow.read_text(encoding="utf-8")
                + "\n# git+https://github.com/uibcdf/smonitor@"
                + "0123456789abcdef0123456789abcdef01234567\n",
                encoding="utf-8",
            )

            findings = check_repository.check(root, "uibcdf/pyunitwizard")

        self.assertIn("SIBLING_CI_ROUTE", {finding.code for finding in findings})

    def test_import_smoke_step_cannot_hide_failure_behind_trailing_logging(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self._repository(root, conforming=True)
            workflow = root / ".github/workflows/tests.yaml"
            workflow.write_text(
                workflow.read_text(encoding="utf-8")
                + """

jobs:
  smoke:
    steps:
      - name: Test import module
        shell: bash -l {0}
        run: |
          echo "::group::Importing module from home directory"
          cd
          python -c 'raise RuntimeError("broken import")'
          echo "::endgroup::"
""",
                encoding="utf-8",
            )

            findings = check_repository.check(root, "uibcdf/pyunitwizard")

        self.assertIn("WORKFLOW_FAIL_FAST", {finding.code for finding in findings})

    def test_fail_fast_import_smoke_step_is_accepted(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self._repository(root, conforming=True)
            workflow = root / ".github/workflows/tests.yaml"
            workflow.write_text(
                workflow.read_text(encoding="utf-8")
                + """

jobs:
  smoke:
    steps:
      - name: Test import module (installed wheel)
        shell: bash -l {0}
        run: |
          set -euo pipefail
          echo "::group::Importing module from home directory"
          trap 'echo "::endgroup::"' EXIT
          cd
          python -c 'import pyunitwizard'
""",
                encoding="utf-8",
            )

            findings = check_repository.check(root, "uibcdf/pyunitwizard")

        self.assertNotIn("WORKFLOW_FAIL_FAST", {finding.code for finding in findings})

    def test_fail_fast_guard_does_not_claim_to_parse_unrelated_shell_steps(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self._repository(root, conforming=True)
            workflow = root / ".github/workflows/tests.yaml"
            workflow.write_text(
                workflow.read_text(encoding="utf-8")
                + """

jobs:
  docs:
    steps:
      - name: Build documentation
        run: |
          python -m sphinx docs build
          echo "documentation complete"
""",
                encoding="utf-8",
            )

            findings = check_repository.check(root, "uibcdf/pyunitwizard")

        self.assertNotIn("WORKFLOW_FAIL_FAST", {finding.code for finding in findings})

    def test_common_gate_enforces_the_repository_badge_baseline(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self._repository(root, conforming=True)
            (root / "README.md").write_text("# PyUnitWizard\n", encoding="utf-8")
            findings = check_repository.check(root, "uibcdf/pyunitwizard")

        self.assertEqual(
            {finding.code for finding in findings},
            {"IDENTITY_BADGE", "POLICY_BADGE", "PYTHON_BADGE", "LICENSE_BADGE"},
        )

    def test_an_audit_reports_all_independent_policy_failures(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self._repository(root, conforming=False)
            findings = check_repository.check(root, "uibcdf/pyunitwizard")
        codes = {finding.code for finding in findings}
        self.assertEqual(
            codes,
            {
                "GOVERNANCE_POINTER",
                "GUIDE_MISSING",
                "GUIDE_POINTER",
                "PYTHON_RANGE",
                "PYTHON_CI",
                "RUFF_CONFIG",
                "RUFF_CI",
                "LEGACY_TOOL",
                "RELEASE_VERSION",
                "RELEASE_POLICY_GATE",
            },
        )

    def test_public_release_versions_reject_prefixes_and_suffixes(self):
        for version in (
            "v1.2.3",
            "1.2.3rc1",
            "1.2.3.dev1",
            "1.2.3+local",
            "archive/1.2.3",
        ):
            with (
                self.subTest(version=version),
                tempfile.TemporaryDirectory() as temporary,
            ):
                root = Path(temporary)
                self._repository(root, conforming=True)
                pyproject = root / "pyproject.toml"
                pyproject.write_text(
                    pyproject.read_text(encoding="utf-8").replace(
                        'version = "1.2.3"', f'version = "{version}"'
                    ),
                    encoding="utf-8",
                )

                findings = check_repository.check(root, "uibcdf/pyunitwizard")

            self.assertIn("RELEASE_VERSION", {finding.code for finding in findings})

    def test_dynamic_versions_require_the_effective_exact_release_tag_parser(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self._repository(root, conforming=True)
            pyproject = root / "pyproject.toml"
            pyproject.write_text(
                pyproject.read_text(encoding="utf-8").replace(
                    'version = "1.2.3"', 'dynamic = ["version"]'
                )
                + """

[tool.versioningit.tag2version]
regex = '^(?P<version>[0-9]+\\.[0-9]+\\.[0-9]+)'
require-match = false
""",
                encoding="utf-8",
            )

            findings = check_repository.check(root, "uibcdf/pyunitwizard")

        self.assertIn("RELEASE_TAG_FILTER", {finding.code for finding in findings})

    def test_prerelease_event_triggers_are_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self._repository(root, conforming=True)
            workflow = root / ".github/workflows/release.yml"
            workflow.write_text(
                "on:\n  release:\n    types: [released, prereleased]\n",
                encoding="utf-8",
            )

            findings = check_repository.check(root, "uibcdf/pyunitwizard")

        self.assertIn("PUBLIC_PRERELEASE", {finding.code for finding in findings})

    def test_unregistered_noncanonical_git_tags_are_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self._repository(root, conforming=True)
            commands = (
                ["git", "init", "-q"],
                ["git", "add", "."],
                [
                    "git",
                    "-c",
                    "user.name=MolSysSuite test",
                    "-c",
                    "user.email=test@example.invalid",
                    "commit",
                    "-qm",
                    "fixture",
                ],
                ["git", "tag", "v1.2.3"],
            )
            for command in commands:
                subprocess.run(command, cwd=root, check=True)

            findings = check_repository.check(root, "uibcdf/pyunitwizard")

        self.assertIn("RELEASE_TAG", {finding.code for finding in findings})

    def test_registered_historical_git_tag_remains_accepted(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self._repository(root, conforming=True)
            commands = (
                ["git", "init", "-q"],
                ["git", "add", "."],
                [
                    "git",
                    "-c",
                    "user.name=MolSysSuite test",
                    "-c",
                    "user.email=test@example.invalid",
                    "commit",
                    "-qm",
                    "fixture",
                ],
                ["git", "tag", "0.3.1b"],
            )
            for command in commands:
                subprocess.run(command, cwd=root, check=True)

            findings = check_repository.check(root, "uibcdf/pyunitwizard")

        self.assertNotIn("RELEASE_TAG", {finding.code for finding in findings})

    def _archival_repository(self, root, current_gate):
        self._repository(root, conforming=True)
        if current_gate:
            policy = suite_policy.load_effective_registry()
            (root / ".github/workflows/molsyssuite-policy.yml").write_text(
                'on:\n  push:\n    branches: [main]\n    tags: ["**"]\n'
                "jobs:\n  policy:\n    uses: uibcdf/molsyssuite/"
                ".github/workflows/check-python-repository.yaml@"
                + policy["governance"]["policy-release"]
                + "\n"
            )
        commands = (
            ["git", "init", "-q"],
            ["git", "add", "."],
            [
                "git",
                "-c",
                "user.name=MolSysSuite test",
                "-c",
                "user.email=test@example.invalid",
                "commit",
                "-qm",
                "fixture",
            ],
            [
                "git",
                "-c",
                "user.name=MolSysSuite test",
                "-c",
                "user.email=test@example.invalid",
                "tag",
                "-a",
                "archive/rust-c1-spike-20261002",
                "-m",
                "Preserve an experiment",
            ],
        )
        for command in commands:
            subprocess.run(command, cwd=root, check=True)

    def test_archival_tag_is_preserved_and_accepted_with_capable_gate(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self._archival_repository(root, current_gate=True)
            tag = "refs/tags/archive/rust-c1-spike-20261002"
            before = subprocess.check_output(["git", "cat-file", "-p", tag], cwd=root)
            findings = check_repository.check(root, "uibcdf/pyunitwizard")
            after = subprocess.check_output(["git", "cat-file", "-p", tag], cwd=root)
        self.assertEqual(findings, [])
        self.assertEqual(before, after)

    def test_archival_tag_requires_capable_gate_without_accepting_other_tags(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self._archival_repository(root, current_gate=False)
            findings = check_repository.check(root, "uibcdf/pyunitwizard")
            self.assertEqual({f.code for f in findings}, {"ARCHIVE_POLICY_GATE"})
            subprocess.run(["git", "tag", "v1.2.3"], cwd=root, check=True)
            subprocess.run(
                ["git", "tag", "Archive/another-experiment"], cwd=root, check=True
            )
            findings = check_repository.check(root, "uibcdf/pyunitwizard")
        invalid = next(f for f in findings if f.code == "RELEASE_TAG")
        self.assertIn("v1.2.3", invalid.message)
        self.assertIn("Archive/another-experiment", invalid.message)
        self.assertNotIn("archive/rust-c1-spike-20261002", invalid.message)

    def test_archival_gate_rejects_filters_that_miss_or_skip_tag_pushes(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self._archival_repository(root, current_gate=True)
            workflow = root / ".github/workflows/molsyssuite-policy.yml"
            original = workflow.read_text()
            for replacement in (
                'tags: ["*"]',
                'tags-ignore: ["archive/**"]',
                'tags: ["**", "!archive/**"]',
            ):
                with self.subTest(replacement=replacement):
                    workflow.write_text(original.replace('tags: ["**"]', replacement))
                    findings = check_repository.check(root, "uibcdf/pyunitwizard")
                    self.assertIn("ARCHIVE_TAG_TRIGGER", {f.code for f in findings})
            workflow.write_text(
                original.replace("  policy:\n", "  policy:\n    if: false\n")
            )
            findings = check_repository.check(root, "uibcdf/pyunitwizard")
            self.assertIn("ARCHIVE_TAG_TRIGGER", {f.code for f in findings})

    def test_an_unregistered_repository_is_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            findings = check_repository.check(Path(temporary), "uibcdf/not-a-member")
        self.assertEqual([finding.code for finding in findings], ["UNREGISTERED"])

    def test_a_modified_component_guide_is_reported_as_drift(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self._repository(root, conforming=True)
            guide = root / "MOLSYSSUITE_GUIDE.md"
            guide.write_text(guide.read_text(encoding="utf-8") + "\nlocal edit\n")
            findings = check_repository.check(root, "uibcdf/pyunitwizard")
        self.assertEqual([finding.code for finding in findings], ["GUIDE_DRIFT"])

    def test_versioned_policy_can_delegate_guide_bytes_to_live_sync_guard(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self._repository(root, conforming=True)
            guide = root / "MOLSYSSUITE_GUIDE.md"
            guide.write_text(guide.read_text(encoding="utf-8") + "\nnew guide text\n")
            findings = check_repository.check(
                root, "uibcdf/pyunitwizard", check_guide_content=False
            )
        self.assertEqual(findings, [])

    def test_versioned_policy_still_requires_a_component_guide(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self._repository(root, conforming=True)
            (root / "MOLSYSSUITE_GUIDE.md").unlink()
            findings = check_repository.check(
                root, "uibcdf/pyunitwizard", check_guide_content=False
            )
        self.assertEqual([finding.code for finding in findings], ["GUIDE_MISSING"])

    def test_ruff_configuration_without_active_ci_gates_is_not_conforming(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self._repository(root, conforming=True)
            workflow = root / ".github/workflows/tests.yaml"
            workflow.write_text(
                'python-version: ["3.11", "3.12", "3.13", "3.14"]\n',
                encoding="utf-8",
            )
            findings = check_repository.check(root, "uibcdf/pyunitwizard")
        self.assertEqual(
            [finding.code for finding in findings],
            ["RELEASE_POLICY_GATE", "RUFF_CI"],
        )

    def test_exact_shared_policy_release_counts_as_the_active_ruff_gate(self):
        release = tomllib.loads((ROOT / "suite.toml").read_text(encoding="utf-8"))[
            "governance"
        ]["policy-release"]
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self._repository(root, conforming=True)
            workflow = root / ".github/workflows/tests.yaml"
            workflow.write_text(
                'python-version: ["3.11", "3.12", "3.13", "3.14"]\n'
                "uses: uibcdf/molsyssuite/.github/workflows/"
                f"check-python-repository.yaml@{release}\n",
                encoding="utf-8",
            )
            findings = check_repository.check(root, "uibcdf/pyunitwizard")
        self.assertEqual(findings, [])

    def test_viewer_reviewed_transition_caller_supplies_ruff_without_local_commands(
        self,
    ):
        policy = suite_policy.load_effective_registry()
        member = check_repository._member(policy, "uibcdf/molsysviewer")
        callers = check_repository.accepted_quality_callers(policy, member)
        workflow = (
            "uses: uibcdf/molsyssuite/.github/workflows/"
            "check-python-repository.yaml@policy-v1.5.7\n"
        )

        self.assertEqual(
            check_repository.missing_ruff_ci_commands(workflow, callers), []
        )
        for unreviewed in ("policy-v1.5.5", "policy-v1.5.6", "main"):
            with self.subTest(unreviewed=unreviewed):
                self.assertEqual(
                    check_repository.missing_ruff_ci_commands(
                        workflow.replace("policy-v1.5.7", unreviewed), callers
                    ),
                    ["ruff check", "ruff format --check"],
                )

    def test_reviewed_viewer_caller_does_not_override_other_component_limits(self):
        policy = suite_policy.load_effective_registry()
        workflow = (
            "uses: uibcdf/molsyssuite/.github/workflows/"
            "check-python-repository.yaml@policy-v1.5.7\n"
        )
        for name in ("molsysmt", "ackredit", "lindelint", "bindingmt"):
            with self.subTest(name=name):
                member = check_repository._member(policy, f"uibcdf/{name}")
                callers = check_repository.accepted_quality_callers(policy, member)
                self.assertEqual(
                    check_repository.missing_ruff_ci_commands(workflow, callers),
                    ["ruff check", "ruff format --check"],
                )

    def test_older_compatible_gate_does_not_satisfy_release_policy(self):
        compatible = "policy-v1.4.5"
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self._repository(root, conforming=True)
            workflow = root / ".github/workflows/tests.yaml"
            workflow.write_text(
                'python-version: ["3.11", "3.12", "3.13", "3.14"]\n'
                "uses: uibcdf/molsyssuite/.github/workflows/"
                f"check-python-repository.yaml@{compatible}\n",
                encoding="utf-8",
            )
            findings = check_repository.check(root, "uibcdf/pyunitwizard")
        self.assertEqual(
            [finding.code for finding in findings],
            ["RELEASE_POLICY_GATE", "RUFF_CI"],
        )

    def test_previous_valid_policy_release_satisfies_release_gate(self):
        previous = "policy-v1.4.9"
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self._repository(root, conforming=True)
            workflow = root / ".github/workflows/tests.yaml"
            workflow.write_text(
                'python-version: ["3.11", "3.12", "3.13", "3.14"]\n'
                "uses: uibcdf/molsyssuite/.github/workflows/"
                f"check-python-repository.yaml@{previous}\n",
                encoding="utf-8",
            )
            findings = check_repository.check(root, "uibcdf/pyunitwizard")
        self.assertEqual(findings, [])

    def test_authorized_transition_member_requires_target_contract_and_gate(self):
        policy = tomllib.loads((ROOT / "suite.toml").read_text(encoding="utf-8"))
        current = policy["governance"]["policy-release"]
        compatible = "policy-v1.4.5"
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self._repository(
                root,
                conforming=True,
                repository="uibcdf/pytest-receptor",
            )
            workflow = root / ".github/workflows/tests.yaml"
            workflow.write_text(
                'python-version: ["3.11", "3.12", "3.13", "3.14"]\n'
                "uses: uibcdf/molsyssuite/.github/workflows/"
                f"check-python-repository.yaml@{compatible}\n",
                encoding="utf-8",
            )
            findings = check_repository.check(root, "uibcdf/pytest-receptor")
            self.assertEqual(
                [finding.code for finding in findings],
                ["RELEASE_POLICY_GATE", "RUFF_CI"],
            )

            workflow.write_text(
                workflow.read_text(encoding="utf-8").replace(compatible, current),
                encoding="utf-8",
            )
            findings = check_repository.check(root, "uibcdf/pytest-receptor")
        self.assertEqual(findings, [])

    def test_old_shared_policy_release_does_not_claim_the_new_ruff_gate(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self._repository(root, conforming=True)
            workflow = root / ".github/workflows/tests.yaml"
            workflow.write_text(
                'python-version: ["3.11", "3.12", "3.13", "3.14"]\n'
                "uses: uibcdf/molsyssuite/.github/workflows/"
                "check-python-repository.yaml@policy-v1.1.0\n",
                encoding="utf-8",
            )
            findings = check_repository.check(root, "uibcdf/pyunitwizard")
        self.assertEqual(
            [finding.code for finding in findings],
            ["RELEASE_POLICY_GATE", "RUFF_CI"],
        )

    def test_ruff_isort_settings_are_not_legacy_isort_tooling(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self._repository(root, conforming=True)
            pyproject = root / "pyproject.toml"
            pyproject.write_text(
                pyproject.read_text(encoding="utf-8")
                + '\n[tool.ruff.lint.isort]\nknown-first-party = ["pyunitwizard"]\n',
                encoding="utf-8",
            )
            findings = check_repository.check(root, "uibcdf/pyunitwizard")
        self.assertEqual(findings, [])

    def test_actual_isort_configuration_remains_legacy_tooling(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self._repository(root, conforming=True)
            pyproject = root / "pyproject.toml"
            pyproject.write_text(
                pyproject.read_text(encoding="utf-8")
                + '\n[tool.isort]\nprofile = "black"\n',
                encoding="utf-8",
            )
            findings = check_repository.check(root, "uibcdf/pyunitwizard")
        self.assertEqual([finding.code for finding in findings], ["LEGACY_TOOL"])

    def test_each_present_vendored_guide_requires_an_explicit_ruff_exclusion(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self._repository(root, conforming=True)
            pyproject = root / "pyproject.toml"
            pyproject.write_text(
                pyproject.read_text(encoding="utf-8").replace(
                    'extend-exclude = ["MOLSYSSUITE_GUIDE.md"]\n', ""
                ),
                encoding="utf-8",
            )
            findings = check_repository.check(root, "uibcdf/pyunitwizard")
        self.assertEqual(
            [finding.code for finding in findings], ["VENDORED_GUIDE_RUFF"]
        )

    def test_canonical_guide_owned_by_the_repository_is_not_excluded(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self._repository(root, conforming=True)
            (root / "standards").mkdir()
            (root / "standards/PYUNITWIZARD_GUIDE.md").write_text(
                "# Repository-owned canonical guide\n", encoding="utf-8"
            )
            findings = check_repository.check(root, "uibcdf/pyunitwizard")
        self.assertEqual(findings, [])

    def test_reusable_workflow_owns_quality_but_not_member_tests(self):
        workflow = (ROOT / ".github/workflows/check-python-repository.yaml").read_text(
            encoding="utf-8"
        )
        self.assertIn("workflow_call", workflow)
        self.assertIn("check_repository.py", workflow)
        self.assertIn('"ruff-version"', workflow)
        self.assertIn(".molsyssuite-policy/suite.toml", workflow)
        self.assertIn("ruff check", workflow)
        self.assertIn("ruff format --check", workflow)
        self.assertNotIn("pip install -e", workflow)
        self.assertNotIn("pytest", workflow)

    def test_reusable_workflow_checks_out_its_declared_policy_release(self):
        policy = tomllib.loads((ROOT / "suite.toml").read_text(encoding="utf-8"))
        release = policy["governance"]["policy-release"]
        workflow = (ROOT / ".github/workflows/check-python-repository.yaml").read_text(
            encoding="utf-8"
        )
        self.assertIn(f"ref: {release}", workflow)
        self.assertIn("--skip-guide-content", workflow)

    def test_member_audits_do_not_checkout_moli_for_policy(self):
        for filename in (
            "check-component-guides.yaml",
            "check-vendored-guides.yaml",
            "check-python-repository.yaml",
            "validate_governance.yaml",
        ):
            with self.subTest(filename=filename):
                workflow = (ROOT / ".github/workflows" / filename).read_text(
                    encoding="utf-8"
                )
                self.assertNotIn("repository: uibcdf/moli", workflow)
                self.assertNotIn("MOLI_POLICY_ROOT", workflow)

    def test_component_guide_sync_is_independent_of_python_conformance(self):
        workflow = (ROOT / ".github/workflows/check-component-guides.yaml").read_text(
            encoding="utf-8"
        )
        self.assertIn("check_component_guide.py", workflow)
        self.assertIn('m["repository"] for m in data["members"]', workflow)
        self.assertNotIn("check_repository.py component", workflow)
        self.assertIn("schedule:", workflow)

    def test_vendored_guide_workflow_runs_the_cross_repository_guard(self):
        workflow = (ROOT / ".github/workflows/check-vendored-guides.yaml").read_text(
            encoding="utf-8"
        )
        self.assertIn("check_vendored_guides.py", workflow)
        self.assertIn("--list-repositories", workflow)
        self.assertIn("adoption_status.py", workflow)
        self.assertIn("if: always()", workflow)
        self.assertIn("schedule:", workflow)


class VendoredGuideSynchronizationTests(unittest.TestCase):
    def test_adoption_entrypoints_use_owner_checker_with_foreign_devtools(self):
        for foreign_kind in ("empty_namespace", "namespace", "regular"):
            with (
                self.subTest(foreign_kind=foreign_kind),
                tempfile.TemporaryDirectory() as tmp,
            ):
                root = Path(tmp)
                if foreign_kind == "empty_namespace":
                    (root / "foreign/devtools/scripts").mkdir(parents=True)
                    env = {**os.environ, "PYTHONPATH": str(root / "foreign")}
                else:
                    env = self._conflicting_environment(
                        root, regular=foreign_kind == "regular"
                    )
                workspace = self._workspace(root)
                observations = []
                commands = [([str(ROOT / "devtools/scripts/adoption_status.py")], root)]
                if foreign_kind != "regular":
                    # Python selects regular packages before this module can run.
                    commands.append((["-m", "devtools.scripts.adoption_status"], ROOT))
                for command, cwd in commands:
                    help_result = subprocess.run(
                        [sys.executable, *command, "--help"],
                        cwd=cwd,
                        env=env,
                        capture_output=True,
                        text=True,
                        check=False,
                        timeout=30,
                    )
                    self.assertEqual(
                        help_result.returncode,
                        0,
                        help_result.stdout + help_result.stderr,
                    )
                    result = subprocess.run(
                        [
                            sys.executable,
                            *command,
                            str(workspace),
                            "--kind",
                            "policy",
                            "--repository",
                            "pyunitwizard",
                            "--format",
                            "json",
                            "--check",
                        ],
                        cwd=cwd,
                        env=env,
                        capture_output=True,
                        text=True,
                        check=False,
                        timeout=30,
                    )
                    self.assertEqual(
                        result.returncode, 1, result.stdout + result.stderr
                    )
                    records = json.loads(result.stdout)
                    self.assertEqual(len(records), 1)
                    self.assertEqual(records[0]["repository"], "uibcdf/pyunitwizard")
                    self.assertEqual(records[0]["state"], "missing")
                    observations.append(records)
                if len(observations) == 2:
                    self.assertEqual(*observations)

    def _conflicting_environment(self, root: Path, *, regular: bool = False) -> dict:
        foreign = root / "foreign" / "devtools" / "scripts"
        foreign.mkdir(parents=True)
        poison = "raise RuntimeError('foreign devtools module imported')\n"
        if regular:
            (foreign.parent / "__init__.py").write_text(poison)
            (foreign / "__init__.py").write_text(poison)
        for name in (
            "check_repository",
            "check_vendored_guides",
            "suite_policy",
            "repository_badges",
            "ci_lane_inventory",
        ):
            (foreign / f"{name}.py").write_text(poison)
        return {**os.environ, "PYTHONPATH": str(root / "foreign")}

    def _guide_cli(self, workspace: Path, env: dict, *, write: bool = False):
        return subprocess.run(
            [
                sys.executable,
                str(ROOT / "devtools/scripts/sync_vendored_guides.py"),
                str(workspace),
                "--guide",
                "SMONITOR_GUIDE.md",
                "--repository",
                "pyunitwizard",
                *(["--write"] if write else []),
            ],
            cwd=workspace.parent,
            env=env,
            capture_output=True,
            text=True,
            check=False,
            timeout=30,
        )

    def test_documented_scripts_resolve_owner_modules_with_foreign_devtools(self):
        for regular in (False, True):
            with self.subTest(regular=regular), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                env = self._conflicting_environment(root, regular=regular)
                workspace = self._workspace(root)
                result = self._guide_cli(workspace, env)
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                self.assertIn("1 registered guide copies are current", result.stdout)
                for script, args, expected in (
                    (
                        "check_vendored_guides.py",
                        ["--list-repositories"],
                        "uibcdf/smonitor",
                    ),
                    ("check_repository.py", ["--help"], "--repository"),
                    (
                        "repository_badges.py",
                        ["snippet", "--repository", "uibcdf/smonitor"],
                        "github.com/uibcdf/smonitor",
                    ),
                ):
                    with self.subTest(script=script):
                        result = subprocess.run(
                            [
                                sys.executable,
                                str(ROOT / "devtools/scripts" / script),
                                *args,
                            ],
                            cwd=root,
                            env=env,
                            capture_output=True,
                            text=True,
                            check=False,
                            timeout=30,
                        )
                        self.assertEqual(
                            result.returncode, 0, result.stdout + result.stderr
                        )
                        self.assertIn(expected, result.stdout)

    def test_module_entrypoint_checks_selected_guide_with_foreign_namespace(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            workspace = self._workspace(root)
            result = subprocess.run(
                [
                    sys.executable,
                    "-m",
                    "devtools.scripts.sync_vendored_guides",
                    str(workspace),
                    "--guide",
                    "SMONITOR_GUIDE.md",
                    "--repository",
                    "pyunitwizard",
                ],
                cwd=ROOT,
                env=self._conflicting_environment(root),
                capture_output=True,
                text=True,
                check=False,
                timeout=30,
            )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("1 registered guide copies are current", result.stdout)

    def test_direct_cli_sync_preserves_real_git_source_and_destination_guards(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            workspace = self._workspace(root)
            env = self._conflicting_environment(root, regular=True)
            source = workspace / "smonitor"
            consumer = workspace / "pyunitwizard"
            guide = consumer / "SMONITOR_GUIDE.md"
            guide.write_text("old committed copy\n")

            def git(directory, *arguments):
                subprocess.run(
                    [
                        "git",
                        "-c",
                        "user.name=Fixture",
                        "-c",
                        "user.email=fixture@example.invalid",
                        *arguments,
                    ],
                    cwd=directory,
                    capture_output=True,
                    text=True,
                    check=True,
                    timeout=30,
                )

            for directory in (source, consumer):
                git(directory, "init", "-b", "main")
                git(directory, "add", ".")
                git(directory, "commit", "-m", "fixture")
            remote = root / "published.git"
            git(root, "init", "--bare", str(remote))
            git(source, "remote", "add", "origin", str(remote))
            git(source, "push", "origin", "main")

            result = self._guide_cli(workspace, env)
            self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
            self.assertIn("missing or different", result.stderr)
            self.assertEqual(guide.read_text(), "old committed copy\n")

            result = self._guide_cli(workspace, env, write=True)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            canonical = (source / "standards/SMONITOR_GUIDE.md").read_bytes()
            self.assertEqual(guide.read_bytes(), canonical)
            git(consumer, "add", ".")
            git(consumer, "commit", "-m", "synchronized")

            guide.write_text("unpublished consumer work\n")
            result = self._guide_cli(workspace, env, write=True)
            self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
            self.assertIn("locally modified consumer guide", result.stderr)
            self.assertEqual(guide.read_text(), "unpublished consumer work\n")
            git(consumer, "restore", "SMONITOR_GUIDE.md")

            (source / "standards/SMONITOR_GUIDE.md").write_bytes(
                canonical + b"new source\n"
            )
            result = self._guide_cli(workspace, env, write=True)
            self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
            self.assertIn("uncommitted canonical guide changes", result.stderr)
            self.assertEqual(guide.read_bytes(), canonical)

            git(source, "add", ".")
            git(source, "commit", "-m", "unpublished source")
            result = self._guide_cli(workspace, env, write=True)
            self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
            self.assertIn("does not match remote main", result.stderr)
            self.assertEqual(guide.read_bytes(), canonical)

    def _workspace(self, root: Path) -> Path:
        workspace = root / "workspace"
        source = workspace / "smonitor/standards/SMONITOR_GUIDE.md"
        source.parent.mkdir(parents=True)
        source.write_text(
            "<!--\n"
            "SYNCHRONIZED MOLSYSSUITE GUIDE — DO NOT EDIT COMPONENT COPIES.\n"
            "Canonical source: https://github.com/uibcdf/smonitor/blob/main/"
            "standards/SMONITOR_GUIDE.md\n"
            "-->\n\n# SMonitor guide\n",
            encoding="utf-8",
        )
        consumer = workspace / "pyunitwizard"
        consumer.mkdir(parents=True)
        (consumer / "SMONITOR_GUIDE.md").write_bytes(source.read_bytes())
        return workspace

    def test_byte_identical_copy_passes(self):
        with tempfile.TemporaryDirectory() as temporary:
            workspace = self._workspace(Path(temporary))
            findings = check_vendored_guides.check_one(
                workspace,
                owner="uibcdf/smonitor",
                source_path="standards/SMONITOR_GUIDE.md",
                consumer="uibcdf/pyunitwizard",
                filename="SMONITOR_GUIDE.md",
            )
        self.assertEqual(findings, [])

    def test_modified_copy_is_reported_as_drift(self):
        with tempfile.TemporaryDirectory() as temporary:
            workspace = self._workspace(Path(temporary))
            copy = workspace / "pyunitwizard/SMONITOR_GUIDE.md"
            copy.write_text(copy.read_text(encoding="utf-8") + "local edit\n")
            findings = check_vendored_guides.check_one(
                workspace,
                owner="uibcdf/smonitor",
                source_path="standards/SMONITOR_GUIDE.md",
                consumer="uibcdf/pyunitwizard",
                filename="SMONITOR_GUIDE.md",
            )
        self.assertEqual([finding.code for finding in findings], ["GUIDE_DRIFT"])

    def test_missing_declared_copy_is_reported(self):
        with tempfile.TemporaryDirectory() as temporary:
            workspace = self._workspace(Path(temporary))
            (workspace / "pyunitwizard/SMONITOR_GUIDE.md").unlink()
            findings = check_vendored_guides.check_one(
                workspace,
                owner="uibcdf/smonitor",
                source_path="standards/SMONITOR_GUIDE.md",
                consumer="uibcdf/pyunitwizard",
                filename="SMONITOR_GUIDE.md",
            )
        self.assertEqual([finding.code for finding in findings], ["GUIDE_MISSING"])

    def test_missing_read_only_marker_is_reported(self):
        with tempfile.TemporaryDirectory() as temporary:
            workspace = self._workspace(Path(temporary))
            source = workspace / "smonitor/standards/SMONITOR_GUIDE.md"
            source.write_text("# SMonitor guide\n", encoding="utf-8")
            (workspace / "pyunitwizard/SMONITOR_GUIDE.md").write_bytes(
                source.read_bytes()
            )
            findings = check_vendored_guides.check_one(
                workspace,
                owner="uibcdf/smonitor",
                source_path="standards/SMONITOR_GUIDE.md",
                consumer="uibcdf/pyunitwizard",
                filename="SMONITOR_GUIDE.md",
            )
        self.assertEqual([finding.code for finding in findings], ["GUIDE_MARKER"])

    def test_forgejo_canonical_url_and_cased_source_checkout(self):
        with tempfile.TemporaryDirectory() as temporary:
            workspace = Path(temporary)
            owner = workspace / "MolSysSuite"
            owner.mkdir()
            (workspace / "smonitor").mkdir()
            filename = "MOLSYSSUITE_GUIDE.md"
            url = (
                "https://git.uibcdf.org/MolI/MolSysSuite/src/branch/main/"
                "MOLSYSSUITE_GUIDE.md"
            )
            source = owner / filename
            source.write_text(
                f"<!--\n{check_vendored_guides.MARKER}\nCanonical source: {url}\n-->\n",
                encoding="utf-8",
            )
            relation = sync_vendored_guides.Relationship(
                owner="uibcdf/molsyssuite",
                source_path=filename,
                consumer="uibcdf/smonitor",
                filename=filename,
                canonical_url=url,
            )
            self.assertEqual(
                sync_vendored_guides.process(workspace, [relation], write=True), []
            )
            self.assertEqual(
                check_vendored_guides.check_one(
                    workspace,
                    owner=relation.owner,
                    source_path=filename,
                    consumer=relation.consumer,
                    filename=filename,
                    canonical_url=url,
                ),
                [],
            )

    def test_registered_guide_can_be_synchronized_byte_identically(self):
        with tempfile.TemporaryDirectory() as temporary:
            workspace = self._workspace(Path(temporary))
            target = workspace / "pyunitwizard/SMONITOR_GUIDE.md"
            target.write_text("local drift\n", encoding="utf-8")
            relation = sync_vendored_guides.Relationship(
                owner="uibcdf/smonitor",
                source_path="standards/SMONITOR_GUIDE.md",
                consumer="uibcdf/pyunitwizard",
                filename="SMONITOR_GUIDE.md",
            )

            errors = sync_vendored_guides.process(workspace, [relation], write=True)

            source = workspace / "smonitor/standards/SMONITOR_GUIDE.md"
            self.assertEqual(errors, [])
            self.assertEqual(target.read_bytes(), source.read_bytes())

    def test_sync_check_does_not_modify_a_drifted_copy(self):
        with tempfile.TemporaryDirectory() as temporary:
            workspace = self._workspace(Path(temporary))
            target = workspace / "pyunitwizard/SMONITOR_GUIDE.md"
            target.write_text("local drift\n", encoding="utf-8")
            relation = sync_vendored_guides.Relationship(
                owner="uibcdf/smonitor",
                source_path="standards/SMONITOR_GUIDE.md",
                consumer="uibcdf/pyunitwizard",
                filename="SMONITOR_GUIDE.md",
            )

            errors = sync_vendored_guides.process(workspace, [relation], write=False)

            self.assertEqual(len(errors), 1)
            self.assertIn("missing or different", errors[0])
            self.assertEqual(target.read_text(encoding="utf-8"), "local drift\n")

    def test_sync_preflight_prevents_partial_writes(self):
        with tempfile.TemporaryDirectory() as temporary:
            workspace = self._workspace(Path(temporary))
            target = workspace / "pyunitwizard/SMONITOR_GUIDE.md"
            target.write_text("local drift\n", encoding="utf-8")
            valid = sync_vendored_guides.Relationship(
                owner="uibcdf/smonitor",
                source_path="standards/SMONITOR_GUIDE.md",
                consumer="uibcdf/pyunitwizard",
                filename="SMONITOR_GUIDE.md",
            )
            invalid = sync_vendored_guides.Relationship(
                owner="uibcdf/depdigest",
                source_path="standards/DEPDIGEST_GUIDE.md",
                consumer="uibcdf/pyunitwizard",
                filename="DEPDIGEST_GUIDE.md",
            )

            errors = sync_vendored_guides.process(
                workspace, [valid, invalid], write=True
            )

            self.assertEqual(len(errors), 1)
            self.assertIn("canonical guide is missing", errors[0])
            self.assertEqual(target.read_text(encoding="utf-8"), "local drift\n")

    def test_registry_filters_reject_unknown_selectors(self):
        with self.assertRaisesRegex(ValueError, "unknown guide"):
            sync_vendored_guides.relationships(guides=["UNKNOWN_GUIDE.md"])
        with self.assertRaisesRegex(ValueError, "unknown repository"):
            sync_vendored_guides.relationships(repositories=["uibcdf/unknown"])

    def test_write_guard_rejects_a_stale_canonical_checkout(self):
        with tempfile.TemporaryDirectory() as temporary:
            workspace = self._workspace(Path(temporary))
            relation = sync_vendored_guides.Relationship(
                owner="uibcdf/smonitor",
                source_path="standards/SMONITOR_GUIDE.md",
                consumer="uibcdf/pyunitwizard",
                filename="SMONITOR_GUIDE.md",
            )
            outputs = ["", "local-head", "remote-head\trefs/heads/main"]
            with mock.patch.object(
                sync_vendored_guides, "_git_output", side_effect=outputs
            ):
                errors = sync_vendored_guides.verify_sources(workspace, [relation])

        self.assertEqual(len(errors), 1)
        self.assertIn("does not match remote main", errors[0])

    def test_write_guard_rejects_an_uncommitted_canonical_guide(self):
        with tempfile.TemporaryDirectory() as temporary:
            workspace = self._workspace(Path(temporary))
            relation = sync_vendored_guides.Relationship(
                owner="uibcdf/smonitor",
                source_path="standards/SMONITOR_GUIDE.md",
                consumer="uibcdf/pyunitwizard",
                filename="SMONITOR_GUIDE.md",
            )
            with mock.patch.object(
                sync_vendored_guides,
                "_git_output",
                return_value=" M standards/SMONITOR_GUIDE.md",
            ):
                errors = sync_vendored_guides.verify_sources(workspace, [relation])

        self.assertEqual(len(errors), 1)
        self.assertIn("uncommitted canonical guide changes", errors[0])

    def test_write_guard_does_not_overwrite_a_local_consumer_edit(self):
        with tempfile.TemporaryDirectory() as temporary:
            workspace = self._workspace(Path(temporary))
            target = workspace / "pyunitwizard/SMONITOR_GUIDE.md"
            target.write_text("local edit\n", encoding="utf-8")
            relation = sync_vendored_guides.Relationship(
                owner="uibcdf/smonitor",
                source_path="standards/SMONITOR_GUIDE.md",
                consumer="uibcdf/pyunitwizard",
                filename="SMONITOR_GUIDE.md",
            )
            with mock.patch.object(
                sync_vendored_guides,
                "_git_output",
                return_value=" M SMONITOR_GUIDE.md",
            ):
                errors = sync_vendored_guides.verify_destinations(workspace, [relation])
            content = target.read_text(encoding="utf-8")

        self.assertEqual(len(errors), 1)
        self.assertIn("locally modified consumer guide", errors[0])
        self.assertEqual(content, "local edit\n")


class SuiteStatusTests(unittest.TestCase):
    def test_documented_direct_entrypoint_ignores_foreign_devtools_package(self):
        with tempfile.TemporaryDirectory() as temporary:
            foreign = Path(temporary) / "devtools" / "scripts"
            foreign.mkdir(parents=True)
            (foreign.parent / "__init__.py").touch()
            (foreign / "__init__.py").touch()
            completed = subprocess.run(
                [sys.executable, "devtools/scripts/suite_status.py", "--help"],
                cwd=ROOT,
                env={**os.environ, "PYTHONPATH": temporary},
                capture_output=True,
                check=False,
                text=True,
                timeout=60,
            )

        self.assertEqual(completed.returncode, 0, completed.stdout + completed.stderr)
        self.assertIn("--no-fetch", completed.stdout)

    def test_clean_current_repository_is_healthy(self):
        outputs = ["", "", "origin/main", "0 0", "main", "abc123"]
        with (
            tempfile.TemporaryDirectory() as temporary,
            mock.patch.object(suite_status, "_git_output", side_effect=outputs),
        ):
            status = suite_status.inspect_repository(
                Path(temporary),
                repository="uibcdf/example",
                initiative="stabilization",
                fetch=True,
            )

        self.assertTrue(status.healthy)
        self.assertEqual(status.ahead, 0)
        self.assertEqual(status.behind, 0)
        self.assertEqual(status.worktree, ())

    def test_dirty_diverged_repository_requires_attention(self):
        outputs = [
            " M tracked.py\n?? untracked.txt",
            "origin/main",
            "2 3",
            "main",
            "abc123",
        ]
        with (
            tempfile.TemporaryDirectory() as temporary,
            mock.patch.object(suite_status, "_git_output", side_effect=outputs),
        ):
            status = suite_status.inspect_repository(
                Path(temporary),
                repository="uibcdf/example",
                initiative="stabilization",
                fetch=False,
            )

        self.assertFalse(status.healthy)
        self.assertEqual(status.ahead, 2)
        self.assertEqual(status.behind, 3)
        self.assertEqual(status.worktree, ("M tracked.py", "?? untracked.txt"))
        self.assertEqual(status.state, "attention")

    def test_fetch_failure_is_reported_without_inspecting_stale_refs(self):
        with (
            tempfile.TemporaryDirectory() as temporary,
            mock.patch.object(
                suite_status,
                "_git_output",
                side_effect=RuntimeError("fetch failed"),
            ) as git_output,
        ):
            status = suite_status.inspect_repository(
                Path(temporary),
                repository="uibcdf/example",
                initiative="stabilization",
                fetch=True,
            )

        self.assertFalse(status.healthy)
        self.assertEqual(status.error, "fetch failed")
        git_output.assert_called_once()

    def test_missing_repository_is_reported_without_running_git(self):
        with tempfile.TemporaryDirectory() as temporary:
            missing = Path(temporary) / "missing"
            with mock.patch.object(suite_status, "_git_output") as git_output:
                status = suite_status.inspect_repository(
                    missing,
                    repository="uibcdf/missing",
                    initiative="",
                    fetch=True,
                )

        self.assertEqual(status.state, "error")
        self.assertIn("missing", status.error)
        git_output.assert_not_called()

    def test_registry_targets_prioritizes_the_stabilization_initiative(self):
        targets = suite_status.registered_targets()
        names = [target.repository for target in targets]
        self.assertEqual(
            names[:6],
            [
                "uibcdf/smonitor",
                "uibcdf/argdigest",
                "uibcdf/depdigest",
                "uibcdf/pyunitwizard",
                "uibcdf/molsysmt",
                "uibcdf/molsysviewer",
            ],
        )
        self.assertEqual(len(names), len(set(names)))

    def test_json_output_contains_machine_readable_state(self):
        status = suite_status.RepositoryStatus(
            repository="uibcdf/example",
            initiative="stabilization",
            root="/workspace/example",
            branch="main",
            head="abc123",
        )

        payload = json.loads(suite_status.render_json([status]))

        self.assertEqual(payload[0]["repository"], "uibcdf/example")
        self.assertEqual(payload[0]["state"], "current")
        self.assertEqual(payload[0]["healthy"], True)


if __name__ == "__main__":
    unittest.main()
