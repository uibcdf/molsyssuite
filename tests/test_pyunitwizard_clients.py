"""Exercise the client floor without importing any real member."""

import io
import json
import subprocess
import sys
import tempfile
import tomllib
import unittest
from contextlib import redirect_stdout
from datetime import date
from importlib.metadata import PackageNotFoundError, PathDistribution
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import yaml

from devtools.scripts import development_environment as development
from devtools.scripts import pyunitwizard_clients as clients


class ClientRuntimeTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.prefix = Path(temp.name).resolve()
        self.package = self.prefix / "pyunitwizard"
        self.package.mkdir()
        init = self.package / "__init__.py"
        init.touch()
        self.module = SimpleNamespace(__file__=str(init), __version__="0.29.7")
        self.info = self.prefix / "pyunitwizard.dist-info"
        self.info.mkdir()
        self.metadata("0.29.7")
        self.enterContext(patch.dict(sys.modules, pyunitwizard=self.module))
        self.lookup = self.enterContext(
            patch(
                "importlib.metadata.distribution",
                return_value=PathDistribution(self.info),
            )
        )

    def metadata(self, version):
        (self.info / "METADATA").write_text(f"Name: PyUnitWizard\nVersion: {version}\n")

    def editable(self, root):
        data = {"url": root.as_uri(), "dir_info": {"editable": True}}
        (self.info / "direct_url.json").write_text(json.dumps(data))

    def test_floor_and_newer_versions_pass_only_from_the_distribution(self):
        for version in ("0.29.7", "0.29.10", "1.0.0", "0.29.7+local"):
            with self.subTest(version=version):
                self.metadata(version)
                self.module.__version__ = version
                self.assertEqual(clients.runtime_report()["errors"], [])
        other = self.prefix / "shadow.py"
        other.touch()
        self.module.__file__ = str(other)
        self.assertIn("does not match", clients.runtime_report()["errors"][0])

    def test_production_requires_this_prefix_and_rejects_editables(self):
        self.assertIn("outside", clients.runtime_report(production=True)["errors"][0])
        self.editable(self.prefix)
        with patch.object(
            clients, "_editable_source", return_value={"source_version": "0.29.7"}
        ):
            self.assertIn(
                "non-editable", clients.runtime_report(production=True)["errors"][0]
            )

    def test_production_checks_conda_record_version_channel_and_file(self):
        records = self.prefix / "conda-meta"
        records.mkdir()
        path = records / "pyunitwizard-0.29.7-py_0.json"
        record = {
            "name": "pyunitwizard",
            "subdir": "noarch",
            "build": "py_0",
            "version": "0.29.7",
            "url": "https://conda.anaconda.org/uibcdf/noarch/pyunitwizard-0.29.7-py_0.tar.bz2",
            "files": ["pyunitwizard/__init__.py"],
        }
        with patch.object(sys, "prefix", str(self.prefix)):
            self.assertIn(
                "exactly one", clients.runtime_report(production=True)["errors"][0]
            )
            path.write_text(json.dumps(record))
            self.assertEqual(clients.runtime_report(production=True)["errors"], [])
            for fields, reason in [
                (
                    {
                        "version": "0.29.6",
                        "url": record["url"].replace("0.29.7", "0.29.6"),
                    },
                    "below",
                ),
                ({"url": record["url"].replace("uibcdf", "other")}, "main-channel"),
                ({"files": []}, "loaded file"),
            ]:
                with self.subTest(fields=fields):
                    path.write_text(json.dumps({**record, **fields}))
                    self.assertIn(
                        reason, clients.runtime_report(production=True)["errors"][0]
                    )
            (records / "pyunitwizard-0.29.7-py_1.json").write_text(json.dumps(record))
            self.assertIn(
                "exactly one", clients.runtime_report(production=True)["errors"][0]
            )

    def test_old_prerelease_missing_and_invalid_versions_fail(self):
        for version in ("0.29.6", "0.29.7rc1", "0.29.7.dev1", "unknown", None):
            with self.subTest(version=version):
                self.module.__version__ = version
                self.assertTrue(clients.runtime_report()["errors"])
        del self.module.__version__
        self.assertIn("unknown module_version", clients.runtime_report()["errors"][0])
        self.module.__version__ = "0.29.7"
        self.metadata("0.29.8")
        self.assertIn("versions disagree", clients.runtime_report()["errors"][0])

    def test_unavailable_metadata_or_import_cannot_pass(self):
        self.lookup.side_effect = PackageNotFoundError("pyunitwizard")
        self.assertTrue(clients.runtime_report()["errors"])
        with patch.dict(sys.modules, pyunitwizard=None):
            self.assertTrue(clients.runtime_report()["errors"])

    def test_wrong_editable_root_and_malformed_origin_fail(self):
        self.editable(self.package)
        self.assertIn("editable directory", clients.runtime_report()["errors"][0])
        (self.info / "direct_url.json").write_text("not JSON")
        self.assertTrue(clients.runtime_report()["errors"])

    def test_stale_editable_reports_both_stamps_and_the_git_version(self):
        root = self.prefix / "checkout @ workspace"
        root.mkdir()
        self.package.rename(root / "pyunitwizard")
        self.module.__file__ = str(root / "pyunitwizard" / "__init__.py")
        (root / "pyproject.toml").write_text(
            '[project]\nname="pyunitwizard"\n[tool.versioningit]\n'
        )

        def git(*args):
            return subprocess.check_output(
                [
                    "git",
                    "-c",
                    "user.name=Test",
                    "-c",
                    "user.email=test@example.org",
                    *args,
                ],
                cwd=root,
                text=True,
            ).strip()

        git("init", "-q")
        git("add", ".")
        git("commit", "-q", "--no-gpg-sign", "-m", "Provider")
        git("tag", "0.29.7")
        self.editable(root)
        self.module.__version__ = "0.29.5+5.g4b68ca4"
        self.metadata(self.module.__version__)
        result = clients.runtime_report()
        self.assertEqual(result["commit"], git("rev-parse", "HEAD"))
        self.assertEqual(result["source_version"], "0.29.7")
        self.assertEqual(result["module_version"], result["distribution_version"])
        self.assertIn("PyUnitWizard versions disagree", result["errors"])
        self.module.__version__ = "0.29.8"
        self.metadata("0.29.8")
        self.assertIn(
            "PyUnitWizard versions disagree", clients.runtime_report()["errors"]
        )
        self.module.__version__ = "0.29.7"
        self.metadata("0.29.7")
        self.assertEqual(clients.runtime_report()["errors"], [])
        self.assertEqual(git("status", "--porcelain"), "")

    def test_development_verifier_rejects_stale_editable_before_qt_imports(self):
        records = self.prefix / "conda-meta"
        records.mkdir()
        for name in development.QT_PACKAGES:
            record = {
                "name": name,
                "version": "6.11.2",
                "url": "https://conda.anaconda.org/conda-forge/x",
            }
            (records / f"{name}.json").write_text(json.dumps(record))
        self.module.__version__ = "0.29.5"
        with (
            patch.object(sys, "prefix", str(self.prefix)),
            patch.object(sys, "version_info", (3, 14)),
            patch.object(sys, "platform", "linux"),
            patch.object(development.platform, "machine", return_value="x86_64"),
            self.assertRaisesRegex(ValueError, "module_version 0.29.5 is below"),
        ):
            development.verify_runtime([{"name": "pyunitwizard"}])

    def test_cli_keeps_diagnostics_on_failure(self):
        self.module.__version__ = "0.29.6"
        with (
            patch.object(sys, "argv", ["check", "runtime"]),
            redirect_stdout(io.StringIO()) as output,
        ):
            self.assertEqual(clients.main(), 1)
        self.assertEqual(json.loads(output.getvalue())["module_version"], "0.29.6")


class ClientManifestTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.workspace = Path(temp.name)
        self.policy = tomllib.loads((clients.ROOT / "suite.toml").read_text())

    def check(self, body, name="modelmt"):
        self.policy["members"] = [
            m for m in self.policy["members"] if m["name"] == name
        ]
        directory = self.workspace / name
        directory.mkdir(exist_ok=True)
        if body is not None:
            (directory / "pyproject.toml").write_text(
                f'[project]\nname="{name}"\n{body}\n'
            )
        with patch.object(clients, "_policy", return_value=self.policy):
            result = clients.manifest_report(self.workspace)
        row = result["members"][name]
        self.assertEqual(
            name in result["needs_attention"],
            row["state"] in {"review", "allows-older", "incompatible"},
        )
        return row

    def test_registry_and_candidate_recipe_share_the_minimum(self):
        quantity = self.policy["policies"]["quantity-boundaries"]
        minimum = quantity["pyunitwizard-minimum"]
        self.assertEqual(minimum, "0.29.7")
        recipe = clients.ROOT / "devtools/conda-envs/molsyssuite-prod-py314.yaml"
        dependencies = yaml.safe_load(recipe.read_text())["dependencies"]
        self.assertIn(f"uibcdf::pyunitwizard>={minimum}", dependencies)
        self.assertIn("molsyssketcher", quantity["pyunitwizard-other-uses"])

    def test_required_numeric_ranges_and_review_cases(self):
        for spec, state in [
            ("", "allows-older"),
            (">=0.29.5", "allows-older"),
            ("==0.29.*", "allows-older"),
            ("<0.29.7", "incompatible"),
            ("==0.29.5", "incompatible"),
            (">=0.29.7", "covered"),
            ("~=0.29.10", "covered"),
            (">=0.30,<1", "covered"),
            ("!=0.29.5", "review"),
            (">=0.29.7,<0.29.7", "review"),
            (">=0.29.7; python_version > '3.12'", "review"),
            (" @ https://example.org/source.zip", "review"),
        ]:
            with self.subTest(spec=spec):
                self.assertEqual(
                    self.check(f'dependencies=["PyUnitWizard{spec}"]')["state"], state
                )

    def test_optional_features_remain_separate_and_retain_required_constraints(self):
        row = self.check(
            '[project.optional-dependencies]\nall=["pyunitwizard>=0.29.6"]\npyunitwizard=["pyunitwizard>=0.29.7"]',
            "argdigest",
        )
        self.assertEqual(row["state"], "allows-older")
        self.assertEqual(
            [d["scope"] for d in row["declarations"]],
            ["extra:all", "extra:pyunitwizard"],
        )
        self.assertEqual(
            self.check('dependencies=["pyunitwizard>=0.29.7"]', "argdigest")["state"],
            "review",
        )

    def test_extras_intersect_with_the_required_floor(self):
        row = self.check(
            'dependencies=["pyunitwizard>=0.29.7"]\n[project.optional-dependencies]\n'
            'processes=["pyunitwizard>=0.29.5"]\nscientific-export=["pyunitwizard"]',
            "opencastp",
        )
        self.assertEqual(row["state"], "covered")

    def test_missing_dynamic_invalid_or_removed_declaration_needs_review(self):
        for body in (
            None,
            'dynamic=["optional-dependencies"]',
            'dynamic=["dependencies"]',
            "bad =",
            "",
            'dependencies=["pyunitwizard", "pyunitwizard"]',
        ):
            with self.subTest(body=body):
                self.assertEqual(self.check(body)["state"], "review")

    def test_missing_only_exception_is_bounded(self):
        rule = {
            "repository": "uibcdf/proteinmt",
            "issue": "test",
            "missing-only": True,
            "expires-on": date.max,
        }
        self.policy["dependency-manifest-exceptions"] = [rule]
        self.assertEqual(self.check(None, "proteinmt")["state"], "manifest-exception")
        rule["expires-on"] = date.min
        self.assertEqual(self.check(None, "proteinmt")["state"], "review")
        rule["expires-on"] = date.max
        self.assertEqual(self.check("", "proteinmt")["state"], "review")

    def test_benchmark_use_does_not_impose_a_dependency(self):
        row = self.check("", "truxy")
        self.assertEqual(row["other_use"], "benchmark inputs")
        self.assertEqual(row["state"], "not-declared")
