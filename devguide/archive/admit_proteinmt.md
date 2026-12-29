---
summary: Register ProteinMT as an active, incubating primary scientific component and assign package reviews.
issue: https://git.uibcdf.org/MolI/MolSysSuite/issues/149
status: resolved
opened: 2026-12-26
closed: 2026-12-28
verification: measured
area: [governance, admission]
guard: tests/test_governance.py::GovernanceTests::test_incubating_python_members_have_local_review_routes_and_guides
normative: suite.toml
blocked_by: []
supersedes: []
---

# ProteinMT membership and package review

## Decision

The [scope review](proteinmt_scientific_scope.md) justifies a specialist
that can be used independently of a design workflow. The [admission commit](https://git.uibcdf.org/MolI/MolSysSuite/src/commit/20166aa343637df56fb214ebada4d941edb8f626/suite.toml)
registers `uibcdf/proteinmt` as primary, active and incubating with the
`python-package` capability. The owner received the revision and starter
instructions in [ProteinMT #1](https://git.uibcdf.org/MolI/proteinmt/issues/1#issuecomment-17493).
Ecosystem, CI and distribution reviews are pending there.
[MolI #110](https://git.uibcdf.org/MolI/MolI/issues/110#issuecomment-20954)
confirms the delegated responsibility and leaves direct MolI membership
unchanged.

## Verification and remaining owner work

The [28 December checks](../rollouts/integration_review_20261228.md)
verified the common guide on main and the reporting test in the local
integration of [PR #2](https://git.uibcdf.org/MolI/proteinmt/pulls/2).
The guard covers the classification, capability, guide relationship and
the three review routes. Review status can advance independently.

Registering the member now lets the owner use the published starter
without inventing runtime dependencies. The [manifest exception](../../suite.toml)
covers absence only. Check the first root `pyproject.toml` against the
dependency graph and remove the exception on receipt. Review is due
by 31 January 2027 even if the manifest is still absent. Package creation,
engine selection and publication remain with the owner.
