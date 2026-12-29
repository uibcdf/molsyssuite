# Component admissions on 27 December 2026

MolSysSuite admits four active, incubating members under the
[member classification](../member_classification.md). All carry the
`python-package` capability. This assigns engineering obligations to two
documentation projects and two existing Python/Rust packages. Each owner
retains its implementation and validation decisions.

| Decision | Reviewed Forgejo revision | Classification | Owner review |
| --- | --- | --- | --- |
| [T-Ruxy](https://git.uibcdf.org/MolI/MolSysSuite/issues/143) | [e10fc89](https://git.uibcdf.org/MolI/truxy/src/commit/e10fc89b18635f81235de04196469681db85ae2a) | Auxiliary support library | [T-Ruxy #17](https://git.uibcdf.org/MolI/truxy/issues/17) |
| [ModelMT](https://git.uibcdf.org/MolI/MolSysSuite/issues/146) | [015ea4a](https://git.uibcdf.org/MolI/modelmt/src/commit/015ea4a9242e400b73d633b535f29cb1e19b6dde) | Primary scientific component | [ModelMT #1](https://git.uibcdf.org/MolI/modelmt/issues/1) |
| [Metabasis](https://git.uibcdf.org/MolI/MolSysSuite/issues/148) | [887cfe5](https://git.uibcdf.org/MolI/metabasis/src/commit/887cfe53baa06b8d127bdf4a4bbaeb79837ad20b) | Primary scientific component | [Metabasis #1](https://git.uibcdf.org/MolI/metabasis/issues/1) |
| [ProteinMT](https://git.uibcdf.org/MolI/MolSysSuite/issues/149) | [0b56c86](https://git.uibcdf.org/MolI/proteinmt/src/commit/0b56c8602e88171e16e6b5d0641393984a907cf4) | Primary scientific component | [ProteinMT #1](https://git.uibcdf.org/MolI/proteinmt/issues/1) |

## T-Ruxy

T-Ruxy supplies geometry on prepared arrays. TopoMT and OpenCASTp own
their molecular inputs and the scientific interpretation of their results.
Use `truxy` for the repository and distribution. Earlier TetraRex and T-Rux
measurements retain their original names and revisions. The [Python interface](https://git.uibcdf.org/MolI/truxy/src/commit/e10fc89b18635f81235de04196469681db85ae2a/python/truxy/__init__.py)
also preserves `trux`. The extension is `trux._native`.

- [TopoMT #198](https://git.uibcdf.org/MolI/topomt/issues/198) owns the first
  integration. Its [soft declaration](https://git.uibcdf.org/MolI/topomt/src/commit/ab842a542b22ce30c2c5b5aa31b9092a81818179/topomt/_depdigest.py)
  and [selected call](https://git.uibcdf.org/MolI/topomt/src/commit/ab842a542b22ce30c2c5b5aa31b9092a81818179/topomt/dfnd/_trux.py)
  justify an optional source integration for ordinary DFND meshes.
  `triangulation_provider='trux'` selects it. SciPy remains the default.
  Before any change, compare atom maps, opposite-face neighbors, boundary
  markers, ties and downstream results against SciPy/Qhull. Measure construction
  and time to a usable graph, peak memory and repeated-frame throughput,
  including conversion, verification and fallback. Separate clipper results
  on a fixed mesh from the full triangulation comparison.
- [OpenCASTp #11](https://git.uibcdf.org/MolI/opencastp/issues/11) owns weighted
  validation, hidden sites, ordering, degeneracies and recovery. Its pilots
  do not establish a package requirement or a new default.

Register the common guide and Pytest Receptor for the test extra. Check both
import names and native identity after a fresh install. Keep [platform catalog
work](https://git.uibcdf.org/MolI/MolI/issues/104) with MolI.

## ModelMT

Structural prediction for supplied identities and assessment of models from
any source each have an independent user. The [reference study](https://git.uibcdf.org/MolI/modelmt/src/commit/015ea4a9242e400b73d633b535f29cb1e19b6dde/devguide/evidence/README.md)
shows why assessments need an explicit reference and mapped support. Changing
the reference copy changed the result for the same prediction. The ModelMT
maintainers own provider implementations, prediction evidence and method
validation. Use a single implementation per supported technology.

Accept the [first offline profiles](https://git.uibcdf.org/MolI/modelmt/src/commit/015ea4a9242e400b73d633b535f29cb1e19b6dde/devguide/implementation_plan.md)
for development. Reopen a saved single-chain result through the public
MolSysMT reader, preserving attempts with missing or unusable coordinates.
Independently assess a supplied model with local and relational evidence.
Saved-result reading must work without the prediction engine.

[MolSysMT #755](https://git.uibcdf.org/MolI/molsysmt/issues/755) retains
the existing reader, molecular representation and correspondence. Coordinate
the single-chain proposal there before transferring any implementation.
[BindingMT #55](https://git.uibcdf.org/MolI/bindingmt/issues/55) retains
declared partner roles, association questions and interpretation. Either
consumer can review a mapped result without introducing a reverse dependency.

## Metabasis

A scientist can directly study transition networks and kinetic hierarchies
from discrete trajectories. This independent scientific responsibility
supports primary membership. The [existing package](https://git.uibcdf.org/MolI/metabasis/src/commit/887cfe53baa06b8d127bdf4a4bbaeb79837ad20b/pyproject.toml)
already has a native extension. Preserve it when reviewing the starter.
Metabasis owns the graph, estimators, uncertainty and method validation.
LandscapeMT retains molecular feature extraction, frame correspondence,
equilibrium reweighting and its workflow benchmarks. Require a measured
consumer handoff before adding a new LandscapeMT relationship.

Register the common guide and the integration guides for SMonitor, ArgDigest,
DepDigest, PyUnitWizard and Ackredit. The first four providers are required at runtime. Ackredit is
conditional on `attribution`. The graph has no Metabasis dependency on
MolSysMT. [MolI #109](https://git.uibcdf.org/MolI/MolI/issues/109) owns the
platform entry.

## ProteinMT

The [scope review](https://git.uibcdf.org/MolI/MolSysSuite/issues/145)
supports a standalone scientific owner. In the [offline study](https://git.uibcdf.org/MolI/proteinmt/src/commit/0b56c8602e88171e16e6b5d0641393984a907cf4/devguide/evidence/README.md)
a Praxis consumer reopened two predictions sharing an identifier and term
while retaining distinct evidence. A second use distinguished assay endpoints
for identical sequences, including missing values and a synthetic zero.
The corrected reader checks the association of each occurrence with its
payload. These exercises establish a use case. Independent production demand
and predictive accuracy are unverified.

ProteinMT owns protein characterization, inference, general protein design
and per-task validation. A design-only component would omit both uses.
A shared design component would overlap the peptide owner's remit.
PeptideMT retains peptide function and design, including target-directed
binders. MolSysMT retains molecular operations, correspondence and specified
edits. Sabueso owns retrieval, Praxis owns study methodology and specialists
keep their assessments. Structural prediction and association follow the
ModelMT and BindingMT boundaries above. [MolI #110](https://git.uibcdf.org/MolI/MolI/issues/110)
owns the platform map.

## Engineering follow-up

Use [the official generator](../new_component_starter_kit.md#immutable-policy-and-separate-admission)
with published `policy-v1.6.0` at `698fbdfd4b0a53b6b7cc49815e1102cd9c117749`
and the separate published registration commit from the owner threads.
Generate in empty directories and compare before integration. Preserve local
guides, scientific records and native packaging. Use the [synchronizer](../vendored_guides.md)
for all registered guide copies. ModelMT and ProteinMT already carry identical
common guide bytes at the inspected revisions. T-Ruxy and Metabasis need
delivery and local instruction review.

The [manifest audit](../dependency_graph_policy.md#maintenance-and-conformance)
covers the [previous 20 exports](dependency_manifests_20261227.json) plus
T-Ruxy and Metabasis. The [graph](../component_dependencies.md) has 64
required relationships. ModelMT and ProteinMT each have a missing-manifest
exception through 2027-01-31. Their owners must report the first manifest
for immediate comparison and removal of that exception. Until then, use
explicit exclusions for both in any separately authorized local reinstall.

The suite inspected source and owner reports. No member engine, installation,
scientific campaign or public release was qualified here. Ecosystem, CI and
distribution reviews stay pending. Python transition membership, platform
claims, consumer defaults and the frozen policy remain unchanged.

## Starter verification

The published [registration commit](https://git.uibcdf.org/MolI/MolSysSuite/src/commit/20166aa343637df56fb214ebada4d941edb8f626/suite.toml)
is `20166aa343637df56fb214ebada4d941edb8f626`. Use that full SHA for
`--admission-sha` with the current starter. The published policy tag resolves
to the commit above. The frozen registry gains only the requested member.

On Linux with Python 3.14.10 in `MolI_dev@3.14`, the official generator
created four empty-stage projects. For each member, the current central
checker passed with the published admission. Both generated tests passed
per stage using the development pytest-receptor `1.2.3+6.g4687c72`.
Ruff 0.16.5 and the offline indexes passed. These were serial source checks
in disposable directories. They do not qualify the pinned test environment,
an installed component, a hosted workflow or a laboratory workload budget.

```bash
python -B devtools/scripts/bootstrap_component.py "$stage" \
  --repository "uibcdf/$member" --description "$description" --admission-sha "$sha"
python -B devtools/scripts/check_repository.py "$stage" \
  --repository "uibcdf/$member" --admission-root . --admission-sha "$sha"
(cd "$stage" && ruff check . && ruff format --check . && \
  python -B devtools/devguide_index.py --check && python -B -m pytest --receptor=llm -q)
```

A filled report exposed a gap that an empty queue could not detect. The
initial Python template rejected the Forgejo owner URL and upstream issue.
After updating the template, each generated index preserved the actual owner
URL and accepted its central dependency. The [regression test](../../tests/test_governance.py)
also distinguishes equal issue numbers on the two hosts and rejects foreign
owners. The admission SHA remains the one above when the generator advances.

The same staged projects failed the separate checker exported from
`policy-v1.6.0` with `--skip-guide-content`. It rejected the verified Forgejo
origin before evaluating the projects. [MolSysSuite #135](https://git.uibcdf.org/MolI/MolSysSuite/issues/135)
tracks the frozen checker and hosted badge gap. The tag and remote are unchanged.

On the actual member revisions, the instruction checks passed for ModelMT
and ProteinMT. Their packages, callers and badges remain pending. T-Ruxy
and Metabasis need local instruction and packaging reviews. The official
synchronizer found two missing guide copies for T-Ruxy and six for Metabasis.
After staging the eight copies in isolated clones, all ten new relationships
matched and `check_vendored_guides.py` passed for the 117 relationships in
that workspace. Only owner commits can establish delivery.

## Owner pull requests

The four proposals below target the owners' `main` branches. This table
records the initial PR heads on 27 December. The [subsequent source checks](#owner-branch-checks)
record three README updates. All four proposals include the
reporting queues, indexer and an offline test from the Python starter.

| Owner review | Tested commit | Additional scope |
| --- | --- | --- |
| [T-Ruxy #18](https://git.uibcdf.org/MolI/truxy/pulls/18) | `34f8df8d4d3299d4bca615fbf8a3f4ba4895fff6` | Common and Pytest Receptor guides, local instructions and Ruff exclusions |
| [Metabasis #2](https://git.uibcdf.org/MolI/metabasis/pulls/2) | `c640ce787008becca429af3ff2dfe59d9e16726c` | Common and five provider guides, local instructions and Ruff exclusions |
| [ModelMT #3](https://git.uibcdf.org/MolI/modelmt/pulls/3) | `a5701a3f666179a845e4e76e9d487f60cfbff80b` | Membership in the development guide, preserving the owner's README review |
| [ProteinMT #2](https://git.uibcdf.org/MolI/proteinmt/pulls/2) | `d9382a1274232e087a097b4738944dbb43d79c6a` | Membership in the development guide, README and phase 0 plan |

On Linux in `MolI_dev@3.14` with Python 3.14.10 and Ruff 0.16.5, each head
passed its index check, one reporting test, targeted Ruff checks and the
central instruction and guide checks. Each PR records its commands.
ModelMT and ProteinMT received the [updated starter test](https://git.uibcdf.org/MolI/MolSysSuite/src/commit/1160a18952b4ed537c72a563314b439b50bd602a/devtools/templates/python_component/tests/test_reporting_protocol.py)
with a bounded subprocess and explicit status handling. Both projects
remain at the documentation stage. Full component tests, native builds,
hosted workflows and merges remain with the owners.

The [source inventory](adoption_sources_20261227.json) compares exports of
the 27 verified Forgejo `main` commits with a second export substituting
only the four PR heads. The dependency check passed on the 22 available
Python manifests. The 20 previously reviewed manifests retained their
digests. The [live inventory](../adoption_lifecycle.md#live-inventory)
and independent guide checker agree on the proposed copies.

| Source selection | Current guides | Missing guides | Current policy records | Older compatible callers | Missing callers |
| --- | ---: | ---: | ---: | ---: | ---: |
| Published `main` | 109 | 8 | 12 | 10 | 5 |
| Four proposed heads | 117 | 0 | 12 | 10 | 5 |

The twelve current records cover MolSysSuite and eleven members. LandscapeMT
and the four new members lack callers. [MolSysSuite #17](https://git.uibcdf.org/MolI/MolSysSuite/issues/17)
remains open for policy adoption and execution evidence. Recheck the owners'
default branches after review before recording guide delivery.

## Published registry checks

The [Forgejo procedure](../new_component_starter_kit.md#check-a-forgejo-admission-against-the-published-registry)
uses the live checker with the 19-member registry from `policy-v1.6.0`.
On 27 December, the local and published tag objects matched at
`4d20cfc2e6d2aff783561410f23f69d660bca92e`. Both resolved to
`698fbdfd4b0a53b6b7cc49815e1102cd9c117749`. Each separate admission
contributed only the selected member.

| Published member source | Admission commit | Local source check |
| --- | --- | --- |
| [ViableMT](https://git.uibcdf.org/MolI/viablemt/src/commit/2138441eac76d0208d05c05ae90b7e551b7af562) | [ecb060d](https://git.uibcdf.org/MolI/MolSysSuite/commit/ecb060dbf8bab087165dcea5561a13cf11defbcd) | Passed |
| [MembraneMT](https://git.uibcdf.org/MolI/membranemt/src/commit/605a7d57c21c101d6b75cb7a422958968699b1ef) | [e068557](https://git.uibcdf.org/MolI/MolSysSuite/commit/e0685579f48ba90cfea17d23f1df297fd62957cc) | Three open README findings |
| [LandscapeMT](https://git.uibcdf.org/MolI/landscapemt/src/commit/3807806f00b53fb2769acdbf1f404b8888c08d15) | [ecb060d](https://git.uibcdf.org/MolI/MolSysSuite/commit/ecb060dbf8bab087165dcea5561a13cf11defbcd) | All four baseline badges, policy caller, sibling acquisition, release gate, Python matrix and Ruff workflow commands pending |

The archived checker rejected the official Forgejo origin for both ViableMT
and MembraneMT. The live checker with the tagged registry rejected
MembraneMT without admission and detected the wrong input when given
`e068557` for ViableMT. Both members passed the policy's Ruff 0.16.5 lint
and format checks on Linux in `MolI_dev@3.14` with Python 3.14.10.

[MembraneMT's README](https://git.uibcdf.org/MolI/membranemt/src/commit/605a7d57c21c101d6b75cb7a422958968699b1ef/README.md)
shows its role and links to the local MIT notice. Its workflow declares
the audited policy and admission. The strict findings remain `POLICY_BADGE`,
`PYTHON_BADGE` and `LICENSE_BADGE`. The [owner's installed checks](https://git.uibcdf.org/MolI/membranemt/issues/1)
cover an earlier revision and leave Python 3.13 pending. Keep the
[hosted review](https://git.uibcdf.org/MolI/MolSysSuite/issues/135) open.

The four Python starters passed the same published registry check with
`20166aa`, their eight generated tests, indexes and Ruff. The TypeScript
starter for MolSysSketcher passed without a separate admission. Those five
checks used disposable projects. They establish template behavior only.

### Owner branch checks

The [role snippet](../repository_badges.md#forgejo-admission-review)
added two lines to each of three READMEs. Comparing the original and updated
heads removed only `IDENTITY_BADGE` in those three checks. ModelMT's README
remains with the owner during its scope review. The ten registered guide
copies matched their canonical sources. All four passed the instruction
checks, indexes, reporting test and targeted Ruff checks.

Each PR still lacks the policy caller and the three public badges. The
table lists further findings from `--published-policy` with admission
`20166aa`. These source checks used shallow PR clones without release tags.

| PR source | Further owner work |
| --- | --- |
| [T-Ruxy 13a992d](https://git.uibcdf.org/MolI/truxy/commit/13a992d9ccf85b37b9a9c72013cd99944be3b3ae) | Release gate, Python matrix and Ruff workflow commands |
| [Metabasis 38a34d4](https://git.uibcdf.org/MolI/metabasis/commit/38a34d46d9fb81f71736cf0a2d14bb0985fb2e26) | Python range, sibling acquisition, release version and gate, Python matrix, Ruff configuration and workflow commands |
| [ProteinMT 3ffb779](https://git.uibcdf.org/MolI/proteinmt/commit/3ffb779dcc21c379947aafec270c94490086dfdf) | First real `pyproject.toml` |
| [ModelMT a5701a3](https://git.uibcdf.org/MolI/modelmt/commit/a5701a3f666179a845e4e76e9d487f60cfbff80b) | Role badge and first real `pyproject.toml` |

For the two documentation projects, the Python package checks stop at the
missing manifest. Recheck their remaining requirements when the manifests
arrive. No requested owner review has been treated as a merge.

## First ModelMT manifest

Later on 27 December, [ModelMT main](https://git.uibcdf.org/MolI/modelmt/src/commit/c36182dd374ee4353d26036626a65c54f2190d43)
included the reporting commit from PR #3 and the first package manifest.
Its [source receipt](modelmt_manifest_146_20261227.json) matches the SHA-256
reported in [MolSysSuite #146](https://git.uibcdf.org/MolI/MolSysSuite/issues/146).
The manifest first appeared at [`b20bb9f`](https://git.uibcdf.org/MolI/modelmt/src/commit/b20bb9f58626cc5c07db5c20d422f6611d266acb/pyproject.toml).
The [same file on main](https://git.uibcdf.org/MolI/modelmt/src/commit/c36182dd374ee4353d26036626a65c54f2190d43/pyproject.toml)
requires ArgDigest, DepDigest, PyUnitWizard and SMonitor. NumPy is external.
Pytest Receptor is in the test extra and test environment.

ModelMT declares MolSysMT as a [soft dependency](https://git.uibcdf.org/MolI/modelmt/src/commit/c36182dd374ee4353d26036626a65c54f2190d43/modelmt/_depdigest.py).
Its [reader](https://git.uibcdf.org/MolI/modelmt/src/commit/c36182dd374ee4353d26036626a65c54f2190d43/modelmt/experimental/prediction.py)
and [assessment](https://git.uibcdf.org/MolI/modelmt/src/commit/c36182dd374ee4353d26036626a65c54f2190d43/modelmt/experimental/assessment.py)
select public MolSysMT operations on demand. The graph records an optional
source integration without a package extra. The suite reviewed the declarations
and call sites. The [owner's Linux checks](https://git.uibcdf.org/MolI/modelmt/issues/1#issuecomment-17949)
on Python 3.14.10 used a temporary wheel with inherited development
dependencies. [ModelMT #1](https://git.uibcdf.org/MolI/modelmt/issues/1)
also records a separate source consumer check. Independent dependency
resolution, the full Python matrix and installed consumer checks remain open.

The old registry rejected this revision for the missing-only exception,
four absent runtime edges and the test extra. After the update the member
audit and the full manifest comparison passed. The 24 Python members have
23 manifests and one missing-only exception for ProteinMT. The 68 required
edges retain just the MolSysMT and MolSysViewer cycle.

```bash
python -B devtools/scripts/dependency_graph.py --check --workspace "$exports" --manifest-member modelmt
python -B devtools/scripts/dependency_graph.py --check --workspace "$exports"
python -B devtools/scripts/dependency_graph.py --consumer modelmt --kind all --include-optional --json
```

ModelMT's policy caller selects `policy-v1.6.0` and admission `20166aa`.
The published registry check on main and [ModelMT PR #4](https://git.uibcdf.org/MolI/modelmt/pulls/4)
retains three public evidence findings, `POLICY_BADGE`, `PYTHON_BADGE`
and `LICENSE_BADGE`. The owner reported [CI waiting](https://git.uibcdf.org/MolI/modelmt/actions/runs/1)
and a [policy run failure](https://git.uibcdf.org/MolI/modelmt/actions/runs/2)
without a task diagnostic. The local findings do not establish the hosted
failure's cause. The PR adds five registered guides and their exact
Ruff exclusions. All six copies match. The official synchronizer also
refreshed the [DepDigest correction](https://git.uibcdf.org/MolI/MolSysSuite/issues/150)
in [Metabasis PR #2](https://git.uibcdf.org/MolI/metabasis/pulls/2). Both
proposals passed the instruction, manifest, guide, index and reporting
checks. Ruff passed across ModelMT and on the Metabasis index and reporting
test. The new PR commits remain subject to owner review.

## Integration checks on 28 December

At 19:30 CDMX, the four proposals below combined cleanly with their
owners' main branches. The [integration inventory](digest_guides_150_151_20261228.json)
records both inputs, the resulting Git trees, the affected paths and
the remaining findings. Counts compare `check_repository.py` on each
main and combined tree with `--skip-guide-content`. We checked guide
bytes separately with the synchronizer and `check_vendored_guides.py`.

| Owner review | Missing guides supplied | Main findings | Combined findings | Focused tests passed |
| --- | ---: | ---: | ---: | ---: |
| [ModelMT #4](https://git.uibcdf.org/MolI/modelmt/pulls/4#issuecomment-20352) | 5 | 3 | 3 | 2 |
| [Metabasis #2](https://git.uibcdf.org/MolI/metabasis/pulls/2) | 6 | 14 | 11 | 1 |
| [T-Ruxy #18](https://git.uibcdf.org/MolI/truxy/pulls/18) | 2 | 11 | 7 | 1 |
| [ProteinMT #2](https://git.uibcdf.org/MolI/proteinmt/pulls/2) | 0 | 6 | 5 | 1 |

ModelMT main advanced ten commits from the merge base. Its combined
manifest retains [`packaging>=23.2`](https://git.uibcdf.org/MolI/modelmt/commit/6167f592f982b4b41682c85c7efdeb9613a06e3f).
Only Ruff's `extend-exclude` entries changed in the three manifests.
The dependency graph check passed on all 23 available manifests in
both sets of exports. ProteinMT already carries its one registered guide.
Review its first manifest on arrival or by 31 January 2027.

On Ixtlilton, Linux x86_64, Python 3.14.10 in `MolI_dev@3.14`, all four
combined trees passed the instruction and index checks, Ruff 0.16.5 and
the reporting test. ModelMT also passed its import test. The table counts
the same cases as the joint inventory. Package builds, hosted jobs and
scientific validation remain separate owner decisions.

At 20:27 CDMX, the [follow-up inventory](pyunitwizard_guide_160_20261228.json)
verified the refreshed PyUnitWizard copies in
[ModelMT #4](https://git.uibcdf.org/MolI/modelmt/pulls/4#issuecomment-20739)
and [Metabasis #2](https://git.uibcdf.org/MolI/metabasis/pulls/2#issuecomment-20736).
Both review heads passed their reporting checks. The ModelMT integration
with `36eb539` retained the current dependencies and passed the import
and reporting tests. ProteinMT and T-Ruxy have no PyUnitWizard copy in
the registry. All four proposals still awaited owner integration.
