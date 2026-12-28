---
summary: Reconcile the dependency graph with member manifests and detect removed extras.
issue: https://git.uibcdf.org/MolI/MolSysSuite/issues/141
status: resolved
opened: 2026-12-15
closed: 2026-12-27
severity: medium
verification: reproduced
area: [dependencies, governance]
guard: tests/test_dependency_graph.py::DependencyGraphTests::test_removed_tooling_and_required_provider_extras_are_detected
normative: devguide/dependency_graph_policy.md
blocked_by: []
supersedes: []
---

# Member declarations missing from the dependency graph

On 15 December the generated view agreed with the registry while member
manifests declared additional prerequisites. This understated what a
consumer would install and affected the order of qualification.
LandscapeMT acquired a manifest by the [20-manifest review](../rollouts/dependency_manifests_20261227.json)
on 27 December. Its four prerequisites and test extra raised the original
counts from nine required dependencies and seven extra/provider pairs to
13 and eight respectively. LandscapeMT needed no exception.

## Reproduction and correction

On Ixtlilton, Linux x86-64, Python 3.14.10 in `MolI_dev@3.14`, export
each recorded root manifest to `$workspace/<member>/pyproject.toml`.
All 20 SHA-256 values matched on replay. Run each revision's own checks.

```bash
python -B devtools/scripts/dependency_graph.py --check
python -B devtools/scripts/dependency_graph.py --check --workspace "$workspace"
```

| Registry | Required edges | Generated view | Workspace comparison |
| --- | ---: | --- | --- |
| [9bc7641](https://git.uibcdf.org/MolI/MolSysSuite/commit/9bc7641fee5a3ee2dafdeddf195668e87e154d91) | 47 | Passed | 13 required and eight extra/provider pairs missing |
| [9a8cf39](https://git.uibcdf.org/MolI/MolSysSuite/commit/9a8cf39806845d385f8af644eafe1caa0ebc7e96) | 60 | Passed | Passed on the same 20 manifests |

OpenCASTp gained the missing ArgDigest edge. Its viewer stays optional
and two extras tighten the minimum for PyUnitWizard, which is already
required. LandscapeMT, ViableMT and MembraneMT each gained four required
edges. Their test extras and AlloMT's test extra select Pytest Receptor
only for testing.

The correction compares every named extra and provider in both directions.
The regression from `9a8cf39` fails against the earlier tool and passes
after the fix. In its removal case the old checker accepted stale entries
for a required provider's export extra and a test tool. The corrected
checker reports both missing declarations. Run the guard with
`python -B -m unittest tests.test_dependency_graph`.

## Check after admission

The [second inventory](../rollouts/dependency_manifests_after_admissions_20261227.json)
records all 26 member revisions. The same checks passed for the 23 available
Python manifests and 68 required edges at `f5a1a10`. ModelMT and Metabasis
each account for four more required edges. T-Ruxy adds none.
[ProteinMT](https://git.uibcdf.org/MolI/proteinmt/issues/1) still lacks
a root manifest. Review its missing-only exception when the first manifest
appears or by 31 January 2027. MolSys-AI and MolSysSketcher are outside
the Python profile.

Repeat the [workspace audit](../dependency_graph_policy.md#maintenance-and-conformance)
on admission and at the weekly review. Package installation, scientific
qualification and the [separate AlloMT source review](allomt_optional_integrations.md)
have their own evidence.
