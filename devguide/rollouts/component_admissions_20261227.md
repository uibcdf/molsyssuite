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
