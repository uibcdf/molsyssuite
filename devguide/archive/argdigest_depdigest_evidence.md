---
summary: Verify the ArgDigest minimum of DepDigest 0.12.0 and route consumer checks.
issue: https://git.uibcdf.org/MolI/MolSysSuite/issues/153
status: resolved
opened: 2026-12-27
closed: 2026-12-27
verification: measured
area: [dependencies, compatibility]
guard: tests/test_dependency_graph.py::DependencyGraphTests::test_argdigest_depdigest_evidence_covers_the_minimum_version_change
normative: devguide/dependency_graph_policy.md
blocked_by: []
supersedes: []
---

# ArgDigest validation and the DepDigest minimum

The [provider handoff](https://git.uibcdf.org/MolI/MolSysSuite/issues/153#issuecomment-18769)
requested a registry review and a decision on consumer follow-up. On
27 December 2026 MolSysSuite [integrated](https://git.uibcdf.org/MolI/MolSysSuite/commit/73c3c5af9ba11b466aff45f60d4ff1073af9121a)
the exact [PR #154 head](https://git.uibcdf.org/MolI/MolSysSuite/pulls/154#issuecomment-19393)
as its second parent. Forgejo shows the PR as closed after this Git merge.
All 18 candidates have owner notices in the [source comparison](../rollouts/argdigest_compatibility_153_20261227.json).

## What the new minimum fixes

On [ArgDigest a088543](https://git.uibcdf.org/MolI/argdigest/src/commit/a08854335b965bf34572268aca62e950f3d72e19/argdigest/_depdigest.py)
the optional PyUnitWizard entry explicitly disables pip and requests the
UIBCDF Conda channel. In fresh interpreters, import ArgDigest and select the
`pyunitwizard` row in `depdigest.get_info("argdigest", format="dict")["dependencies"]`.
With DepDigest 0.11.0 that row suggested `pip install None` and the wrong
Conda channel. Sources 0.12.0, 0.15.2 and 0.16.0 all returned only
`conda install -c uibcdf pyunitwizard`. No suggested command ran.

[ArgDigest #38](https://git.uibcdf.org/MolI/argdigest/issues/38) raised the
minimum. We verified the four cited files at [06d60d3](https://git.uibcdf.org/MolI/argdigest/commit/06d60d3ed59391af50e3751b0095b1b3036cc666)
against a088543. The runtime manifest, documentation environment and both
test environments declare the new floor. The development environment and
Conda recipe agree. Only the three evidence entries in `suite.toml` changed.
Regeneration left the graph unchanged.

The central regression checks required roles and source paths and rejects
the superseded `e939714` references. All three subtests failed with the
registry from `0016681` and passed after the merge. This guard permits
later evidence revisions. Reinspect the actual requirements when advancing
them. The [provider regression](https://git.uibcdf.org/MolI/argdigest/src/commit/a08854335b965bf34572268aca62e950f3d72e19/tests/test_compatibility_matrix.py)
checks the rendered commands.

## What callers observe

Use DepDigest 0.15.2 for the five ArgDigest snapshots in the inventory.
The 0.17.1 tag and the pre-fix source `81f1c55` are separate inputs.

| Probe | 0.17.1 and 81f1c55 | 7704029 | 3c9d217 and a088543 |
| --- | --- | --- | --- |
| Positional bypass and a misspelled keyword | Body used the default | TypeError before entry | TypeError before entry |
| Positional-only name also passed in extra keywords, bypassed | Keyword overwrote the value | Both preserved | Both preserved |
| Same overlap with validation enabled | Keyword overwrote the value | Keyword overwrote the value | Both preserved |
| Omitted alias after an explicit canonical parameter | Default alias replaced the value | Same | Canonical value retained |
| Five keywords also used internally by the binder | TypeError | TypeError | All five reached the caller |

Reproduce the first two probes with the [call-shape cases](https://git.uibcdf.org/MolI/argdigest/src/commit/a08854335b965bf34572268aca62e950f3d72e19/tests/test_call_shape_errors.py)
using both decorator forms for the typo and both values of the positional
`raw` flag for the overlap. For aliases, use both parameter orders from
[`test_omitted_alias_never_replaces_the_canonical_value`](https://git.uibcdf.org/MolI/argdigest/src/commit/a08854335b965bf34572268aca62e950f3d72e19/tests/test_normalization_rules.py).
Explicit `None` survived and supplying both names raised a consistency
error. The two later commits have identical `argdigest/` trees.

## Scope and owner decisions

The manifest audit passed for the 26 recorded member revisions. All 15
direct runtime consumers allowed ArgDigest 0.17.2 by their declared version
constraints. Their direct DepDigest requirements, where present, admit
0.15.2. Higher local floors still apply. No blanket pin change is needed.
Keep [PyUnitWizard's staged pair](https://git.uibcdf.org/MolI/pyunitwizard/src/commit/e26492d6eace02d64307b99e214d533be41fffe6/.github/workflows/test_staged_conda_package.yaml#L142-L144)
at ArgDigest 0.14.0 with DepDigest 0.11.0 until both are reviewed together.
The version scan found that exact old pin in the workflow and its test.
Lower bounds permitting 0.11.0 still allow the resolver to choose a newer version.

The guide roster adds AlloMT and MolSysSketcher. PeptideMT is a test-tooling
candidate. The [guide review](../pending_proposals/argdigest_domain_guide.md)
records the positional search and separates proposal delivery from acceptance.
Keep ArgDigest 0.17.1 and DepDigest 0.15.2 as the public baselines. The
[ArgDigest candidate](https://git.uibcdf.org/MolI/argdigest/issues/42),
[DepDigest receiving work](https://git.uibcdf.org/MolI/MolSysSuite/issues/152)
and member releases remain with their owners.

## Reproduction and limits

On Ixtlilton, Linux x86-64, Python 3.14.10 in `MolI_dev@3.14`, use
the [pinned revisions, commands and selectors](../rollouts/argdigest_compatibility_153_20261227.json).
With the exported sources under `$workspace`, the exact merge tree passed
170 administrative tests and these graph checks.

```bash
python -B devtools/scripts/dependency_graph.py --check
python -B devtools/scripts/dependency_graph.py --workspace "$workspace" --manifest-member argdigest
python -B devtools/scripts/dependency_graph.py --workspace "$workspace"
python -B -m unittest tests.test_dependency_graph tests.test_governance
```

For each provider and consumer selection use a fresh interpreter, with
the selected ArgDigest, DepDigest, owner and SMonitor sources before the
installed packages. Retain PyUnitWizard, MolSysMT, Ackredit and Lindelint
sources where required. The 145 ArgDigest cases passed with each of
DepDigest 0.12.0, 0.15.2 and 0.16.0. They include configuration failures,
explicit audit errors, alias normalization and signature handling.

Run the owner selection from the corresponding source root with
`python -B -m pytest --receptor=llm -p no:cacheprovider -o addopts= -q`,
the recorded selector and any `-k` filter. Use `--noconftest` except for
Ackredit. Code-only exports initially omitted demo and runtime resources.
Repeat with complete TopoMT, MolSysMT and MolSysViewer source archives.
The following 120 cases passed for each of the three recorded pairs.

| Owner | Cases | Boundary |
| --- | ---: | --- |
| Ackredit | 38 | Public argument contract and format options |
| BindingMT | 4 | Closed signatures |
| ModelMT | 5 | Unknown provider names with and without bypass |
| MolSysMT | 2 | Aliases, standardization and owner selection |
| MolSysViewer | 15 | Viewer argument validation |
| PharmacophoreMT | 7 | Dispatch table, alias conflicts and unknown methods |
| PyUnitWizard | 4 | Backend name sequences, aliases and invalid inputs |
| TopoMT | 45 | CASTp route and option admission |

These were serial source checks with native thread caps of one. Peak
demand was unmeasured. No shared heavy-work turn or systemd containment
was claimed. Full suites, installed distributions, solver outcomes,
hosted checks and scientific acceptance remain outside this comparison.
