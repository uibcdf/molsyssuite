from __future__ import annotations

import copy
import tempfile
import tomllib
import unittest
from pathlib import Path

from devtools.scripts import dependency_graph

ROOT = Path(__file__).resolve().parents[1]
SHA = "a" * 40


def edge(consumer, provider, kind="runtime", optional=False, **kwargs):
    return dict(
        consumer=consumer,
        provider=provider,
        kind=kind,
        optional=optional,
        evidence=[f"uibcdf/{consumer}@{SHA}:pyproject.toml"],
        **kwargs,
    )


class DependencyGraphTests(unittest.TestCase):
    def setUp(self):
        self.policy = {
            "members": [
                {
                    "name": n,
                    "repository": "uibcdf/" + n,
                    "capabilities": ["python-package"],
                }
                for n in ("a", "b", "c", "d")
            ],
            "dependency-graph": {
                "schema-version": 1,
                "edges": [edge("b", "a"), edge("c", "b"), edge("d", "c")],
            },
            "initiatives": {"pilot": {"priority-members": ["c"]}},
            "policies": {"python": {"transition": {"components": [{"name": "b"}]}}},
        }

    def test_provider_first_layers_are_deterministic(self):
        data = dependency_graph.query(self.policy)
        self.assertEqual(data["layers"], [[["a"]], [["b"]], [["c"]], [["d"]]])
        self.assertEqual(data["cycles"], [])
        self.policy["dependency-graph"]["edges"].reverse()
        self.assertEqual(data, dependency_graph.query(self.policy))

    def test_cycle_is_one_unit_with_external_prerequisites(self):
        self.policy["dependency-graph"]["edges"].append(edge("b", "c"))
        data = dependency_graph.query(self.policy)
        self.assertEqual(data["cycles"], [["b", "c"]])
        self.assertEqual(data["layers"], [[["a"]], [["b", "c"]], [["d"]]])

    def test_consumer_and_cohort_keep_prerequisite_closure(self):
        for kwargs in ({"consumers": ["c"]}, {"cohort": "pilot"}):
            self.assertEqual(
                dependency_graph.query(self.policy, **kwargs)["members"],
                ["a", "b", "c"],
            )
        self.assertEqual(
            dependency_graph.query(self.policy, cohort="python-3.14")["members"],
            ["a", "b"],
        )

    def test_provider_query_includes_transitive_consumers(self):
        data = dependency_graph.query(self.policy, providers=["b"])
        self.assertEqual(data["members"], ["a", "b", "c", "d"])

    def test_optional_and_tooling_edges_do_not_change_default_runtime(self):
        self.policy["dependency-graph"]["edges"].extend(
            [
                edge("a", "b", optional=True, extras=["science"]),
                edge("b", "c", kind="ci-tooling"),
            ]
        )
        self.assertEqual(dependency_graph.query(self.policy)["cycles"], [])
        self.assertEqual(
            dependency_graph.query(self.policy, include_optional=True)["cycles"],
            [["a", "b"]],
        )
        self.assertEqual(
            dependency_graph.query(self.policy, kinds={"ci-tooling"})["edges"][0][
                "kind"
            ],
            "ci-tooling",
        )

    def test_unknown_selectors_fail(self):
        for kwargs in (
            {"consumers": ["missing"]},
            {"providers": ["missing"]},
            {"cohort": "missing"},
            {"kinds": {"unknown"}},
            {"kinds": set()},
        ):
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                dependency_graph.query(self.policy, **kwargs)

    def test_schema_rejects_duplicates_self_unknown_type_and_endpoints(self):
        for added in (
            edge("b", "a"),
            edge("a", "a"),
            edge("b", "missing"),
            edge("b", "a", kind="other"),
            {"consumer": []},
        ):
            policy = copy.deepcopy(self.policy)
            policy["dependency-graph"]["edges"].append(added)
            self.assertTrue(dependency_graph.validate(policy))

    def test_optional_and_immutable_evidence_contract_failures(self):
        for added in (
            edge("a", "b", optional=True),
            dict(edge("a", "b"), evidence=["uibcdf/a@main:pyproject.toml"]),
            dict(edge("a", "b"), evidence=[]),
            dict(edge("a", "b"), optional="false"),
        ):
            policy = copy.deepcopy(self.policy)
            policy["dependency-graph"]["edges"].append(added)
            self.assertTrue(dependency_graph.validate(policy))

    def manifests(self, workspace):
        for name, deps in (
            ("a", []),
            ("b", ["a>=1; python_version >= '3.11'"]),
            ("c", ["b"]),
            ("d", ["c"]),
        ):
            root = workspace / name
            root.mkdir()
            (root / "pyproject.toml").write_text(
                '[project]\nname="' + name + '"\ndependencies=' + repr(deps) + "\n"
            )

    def test_manifest_comparison_detects_missing_and_extra_runtime_edges(self):
        with tempfile.TemporaryDirectory() as temporary:
            workspace = Path(temporary)
            self.manifests(workspace)
            self.assertEqual(
                dependency_graph.manifest_findings(self.policy, workspace), []
            )
            self.policy["dependency-graph"]["edges"].remove(edge("b", "a"))
            self.assertTrue(dependency_graph.manifest_findings(self.policy, workspace))
            self.policy["dependency-graph"]["edges"].extend(
                [edge("b", "a"), edge("d", "a")]
            )
            self.assertTrue(dependency_graph.manifest_findings(self.policy, workspace))

    def test_optional_extra_drift_is_detected_without_promoting_it_to_required(self):
        with tempfile.TemporaryDirectory() as temporary:
            workspace = Path(temporary)
            self.manifests(workspace)
            path = workspace / "a/pyproject.toml"
            path.write_text(
                path.read_text() + '[project.optional-dependencies]\nscience=["b"]\n'
            )
            self.assertTrue(dependency_graph.manifest_findings(self.policy, workspace))
            self.policy["dependency-graph"]["edges"].append(
                edge("a", "b", optional=True, extras=["science"])
            )
            self.assertEqual(
                dependency_graph.manifest_findings(self.policy, workspace), []
            )
            path.write_text(path.read_text().replace('["b"]', "[]"))
            self.assertTrue(dependency_graph.manifest_findings(self.policy, workspace))

    def test_removed_tooling_and_required_provider_extras_are_detected(self):
        with tempfile.TemporaryDirectory() as temporary:
            workspace = Path(temporary)
            self.manifests(workspace)
            path = workspace / "b/pyproject.toml"
            original = path.read_text()
            path.write_text(
                original
                + '[project.optional-dependencies]\nexport=["a>=2"]\ntest=["d"]\n'
            )
            edges = self.policy["dependency-graph"]["edges"]
            edges[0]["extras"] = ["export"]
            edges.append(edge("b", "d", "test-tooling", True, extras=["test"]))
            self.assertEqual(
                dependency_graph.manifest_findings(self.policy, workspace), []
            )
            self.assertEqual(
                dependency_graph.query(self.policy, consumers=["b"])["members"],
                ["a", "b"],
            )
            self.assertIn("a (extras: export)", dependency_graph.render(self.policy))
            path.write_text(original)
            self.assertEqual(
                dependency_graph.manifest_findings(self.policy, workspace),
                [
                    "uibcdf/b: a absent from extra export",
                    "uibcdf/b: d absent from extra test",
                ],
            )

    def test_optional_integration_has_no_package_extra_or_default_runtime_effect(self):
        baseline = dependency_graph.query(self.policy)
        integration = edge("a", "d", kind="runtime-integration", optional=True)
        self.policy["dependency-graph"]["edges"].append(integration)
        self.assertEqual(dependency_graph.query(self.policy), baseline)
        self.assertEqual(
            dependency_graph.query(
                self.policy, kinds={"runtime-integration"}, include_optional=True
            )["edges"],
            [integration],
        )
        self.assertEqual(
            dependency_graph.query(self.policy, kinds={"runtime-integration"})["edges"],
            [],
        )
        with tempfile.TemporaryDirectory() as temporary:
            self.manifests(Path(temporary))
            self.assertEqual(
                dependency_graph.manifest_findings(self.policy, Path(temporary)), []
            )
            # A conditional integration cannot hide a real missing package edge.
            self.policy["dependency-graph"]["edges"].remove(edge("b", "a"))
            self.assertTrue(
                dependency_graph.manifest_findings(self.policy, Path(temporary))
            )

    def test_runtime_integration_cannot_invent_required_or_extra_package_semantics(
        self,
    ):
        for invalid in (
            edge("a", "d", kind="runtime-integration"),
            edge("a", "d", kind="runtime-integration", optional=True, extras=["fake"]),
        ):
            with self.subTest(edge=invalid):
                policy = copy.deepcopy(self.policy)
                policy["dependency-graph"]["edges"].append(invalid)
                self.assertTrue(dependency_graph.validate(policy))

    def test_integration_view_distinguishes_source_route_from_package_extra(self):
        self.policy["dependency-graph"]["edges"].extend(
            [
                edge("a", "d", kind="runtime-integration", optional=True),
                edge("a", "c", optional=True, extras=["science"]),
            ]
        )
        text = dependency_graph.render(self.policy)
        self.assertIn("| a | runtime-integration | d (optional source route) |", text)
        self.assertIn("c (optional: science)", text)

    def test_missing_dynamic_manifests_and_unknown_audit_selector_fail(self):
        with tempfile.TemporaryDirectory() as temporary:
            workspace = Path(temporary)
            self.assertTrue(dependency_graph.manifest_findings(self.policy, workspace))
            self.manifests(workspace)
            (workspace / "a/pyproject.toml").write_text(
                '[project]\ndynamic=["dependencies"]\n'
            )
            self.assertTrue(dependency_graph.manifest_findings(self.policy, workspace))
            self.assertTrue(
                dependency_graph.manifest_findings(self.policy, workspace, ["unknown"])
            )

    def test_manifest_exception_cannot_suppress_schema_errors(self):
        self.policy["dependency-manifest-exceptions"] = [
            {
                "repository": "uibcdf/a",
                "issue": "uibcdf/a#1",
                "owner": "maintainers",
                "reason": "dynamic metadata",
                "removal-condition": "static profile",
                "expires-on": "2099-12-31",
            }
        ]
        with tempfile.TemporaryDirectory() as temporary:
            self.assertEqual(
                dependency_graph.manifest_findings(self.policy, Path(temporary), ["a"]),
                [],
            )
            self.policy["dependency-graph"]["edges"].append(edge("a", "a"))
            self.assertTrue(
                dependency_graph.manifest_findings(self.policy, Path(temporary), ["a"])
            )

    def test_missing_only_exception_exposes_the_first_manifest_and_its_drift(self):
        entry = {
            "repository": "uibcdf/a",
            "issue": "https://git.uibcdf.org/MolI/a/issues/1",
            "owner": "maintainers",
            "reason": "documentation stage",
            "removal-condition": "first package manifest",
            "expires-on": "2099-12-31",
            "missing-only": True,
        }
        self.policy["dependency-manifest-exceptions"] = [entry]
        with tempfile.TemporaryDirectory() as temporary:
            workspace = Path(temporary)
            self.assertEqual(
                dependency_graph.manifest_findings(self.policy, workspace, ["a"]), []
            )
            self.assertIn(entry["issue"], dependency_graph.render(self.policy))
            self.manifests(workspace)
            manifest = workspace / "a/pyproject.toml"
            manifest.write_text('[project]\ndependencies=["b"]\n')
            errors = dependency_graph.manifest_findings(self.policy, workspace)
            self.assertIn("retire the missing-only exception", errors[0])
            self.assertIn("missing=['b']", errors[1])
            entry["missing-only"] = "true"
            self.assertTrue(dependency_graph.validate(self.policy))

    def test_argdigest_depdigest_evidence_covers_the_minimum_version_change(self):
        policy = tomllib.loads((ROOT / "suite.toml").read_text())
        routes = {
            row["kind"]: row
            for row in policy["dependency-graph"]["edges"]
            if (row["consumer"], row["provider"]) == ("argdigest", "depdigest")
        }
        expected = {
            "runtime": ["pyproject.toml"],
            "documentation-tooling": ["devtools/conda-envs/docs_env.yaml"],
            "test-tooling": [
                "devtools/conda-envs/test_env.yaml",
                "devtools/conda-envs/test_env_core.yaml",
            ],
        }
        # The old sources allowed 0.11.0. Later reviews may advance each citation.
        obsolete = "uibcdf/argdigest@e939714525d86c504c52801e8a89eee6b3a48bc4"
        for kind, paths in expected.items():
            with self.subTest(kind=kind):
                self.assertFalse(routes[kind]["optional"])
                evidence = routes[kind]["evidence"]
                self.assertCountEqual([ref.split(":", 1)[1] for ref in evidence], paths)
                for ref in evidence:
                    source, _ = ref.split(":", 1)
                    self.assertTrue(source.startswith("uibcdf/argdigest@"))
                    self.assertNotEqual(source, obsolete)

    def test_allomt_attribution_is_an_optional_source_integration(self):
        policy = tomllib.loads((ROOT / "suite.toml").read_text())
        packages = dependency_graph.query(
            policy, consumers=["allomt"], include_optional=True
        )
        self.assertEqual(packages["members"], ["allomt"])
        integrations = dependency_graph.query(
            policy,
            consumers=["allomt"],
            kinds={"runtime-integration"},
            include_optional=True,
        )
        routes = {
            edge["provider"]: edge
            for edge in integrations["edges"]
            if edge["consumer"] == "allomt"
        }
        self.assertEqual(set(routes), {"ackredit", "depdigest", "smonitor"})
        for provider, route in routes.items():
            with self.subTest(provider=provider):
                self.assertTrue(route["optional"])
                self.assertNotIn("extras", route)
                paths = {
                    ref.split(":", 1)[1]
                    for ref in route["evidence"]
                    if ref.startswith("uibcdf/allomt@")
                }
                self.assertIn("src/allomt/_depdigest.py", paths)
                self.assertIn("src/allomt/_ackredit.py", paths)
                if provider == "smonitor":
                    self.assertIn("src/allomt/_private/smonitor/__init__.py", paths)
                    self.assertIn("src/allomt/_private/smonitor/catalog.py", paths)

    def test_modelmt_separates_runtime_source_and_test_dependencies(self):
        policy = tomllib.loads((ROOT / "suite.toml").read_text())
        required = dependency_graph.query(policy, consumers=["modelmt"])
        self.assertEqual(
            {e["provider"] for e in required["edges"] if e["consumer"] == "modelmt"},
            {"argdigest", "depdigest", "pyunitwizard", "smonitor"},
        )
        self.assertNotIn("molsysmt", required["members"])
        self.assertNotIn("pytest-receptor", required["members"])
        optional = dependency_graph.query(
            policy, kinds={"runtime-integration", "test-tooling"}, include_optional=True
        )
        routes = {
            (e["kind"], e["provider"]): e
            for e in optional["edges"]
            if e["consumer"] == "modelmt"
        }
        reader = routes["runtime-integration", "molsysmt"]
        self.assertTrue(reader["optional"])
        self.assertNotIn("extras", reader)
        tests = routes["test-tooling", "pytest-receptor"]
        self.assertTrue(tests["optional"])
        self.assertEqual(tests["extras"], ["test"])
        self.assertNotIn(
            "uibcdf/modelmt",
            {e["repository"] for e in policy.get("dependency-manifest-exceptions", [])},
        )

    def test_truxy_is_opt_in_and_metabasis_attribution_remains_optional(self):
        policy = tomllib.loads((ROOT / "suite.toml").read_text())
        required = dependency_graph.query(policy, consumers=["topomt", "metabasis"])
        self.assertNotIn("truxy", required["members"])
        integrations = dependency_graph.query(
            policy, kinds={"runtime-integration"}, include_optional=True
        )
        self.assertIn(
            ("topomt", "truxy"),
            {(e["consumer"], e["provider"]) for e in integrations["edges"]},
        )
        edges = {
            e["provider"]: e
            for e in dependency_graph.query(policy, include_optional=True)["edges"]
            if e["consumer"] == "metabasis"
        }
        self.assertEqual(
            {name for name, edge in edges.items() if not edge["optional"]},
            {"smonitor", "argdigest", "depdigest", "pyunitwizard"},
        )
        self.assertTrue(edges["ackredit"]["optional"])
        self.assertEqual(edges["ackredit"]["extras"], ["attribution"])

    def test_generated_view_detects_staleness_and_names_real_suite_cycle(self):
        policy = tomllib.loads((ROOT / "suite.toml").read_text())
        text = dependency_graph.render(policy)
        self.assertIn("molsysmt, molsysviewer", text)
        self.assertEqual(
            dependency_graph.query(policy, cohort="python-3.14")["cycles"],
            [["molsysmt", "molsysviewer"]],
        )
        with tempfile.TemporaryDirectory() as temporary:
            target = Path(temporary) / "graph.md"
            self.assertTrue(dependency_graph.view_findings(policy, target))
            target.write_text(text)
            self.assertEqual(dependency_graph.view_findings(policy, target), [])
            target.write_text(text.replace("molsysviewer", "wrong"))
            self.assertTrue(dependency_graph.view_findings(policy, target))


if __name__ == "__main__":
    unittest.main()
