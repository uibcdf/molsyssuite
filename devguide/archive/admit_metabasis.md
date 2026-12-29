---
summary: Admit Metabasis as an incubating primary scientific component for discrete transition networks.
issue: https://git.uibcdf.org/MolI/MolSysSuite/issues/148
status: resolved
opened: 2026-12-21
closed: 2026-12-28
verification: measured
area: [governance, admission]
guard: tests/test_governance.py::GovernanceTests::test_incubating_python_members_have_local_review_routes_and_guides
normative: suite.toml
blocked_by: []
supersedes: []
---

# Metabasis membership and transition networks

## Decision

The [admission commit](https://git.uibcdf.org/MolI/MolSysSuite/src/commit/20166aa343637df56fb214ebada4d941edb8f626/suite.toml)
registers Metabasis as active and incubating with the `python-package`
capability. A discrete trajectory is sufficient to study a transition
network and its kinetic hierarchy. Restricting this work to a molecular
workflow would exclude that use. Metabasis owns the network, estimators,
uncertainty and validation. MolSysMT retains molecular inputs and
LandscapeMT retains features, frame mapping and equilibrium reweighting.
[MolI #109](https://git.uibcdf.org/MolI/MolI/issues/109#issuecomment-20949)
confirms this division. [LandscapeMT #4](https://git.uibcdf.org/MolI/landscapemt/issues/4)
retains the adapter, unassigned frames and trajectory boundaries.

## Verification and remaining owner work

The [decision and starter review](../rollouts/component_admissions_20261227.md#metabasis)
preserve the existing native package. [Metabasis #1](https://git.uibcdf.org/MolI/metabasis/issues/1#issuecomment-17497)
received the admission revision. The registry includes the common guide,
four required providers and optional Ackredit attribution. The guard
checks classification, capability, all six guide relationships and the
three owner review routes.

The [28 December checks](../rollouts/integration_review_20261228.md)
confirmed the manifest and the local combination of [guide PR #2](https://git.uibcdf.org/MolI/metabasis/pulls/2)
and [installation PR #4](https://git.uibcdf.org/MolI/metabasis/pulls/4)
in both orders. The six copies still await owner integration. Package
checks, hosted policy adoption and release qualification remain with
Metabasis. The central decision covers membership and responsibilities.
