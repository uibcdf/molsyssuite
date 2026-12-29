---
summary: Review scientific operation ownership and optional Recorda capture across all members.
issue: https://git.uibcdf.org/MolI/MolSysSuite/issues/139
status: partial
opened: 2026-12-11
closed:
verification: measured
area: [governance, provenance]
guard: tests/test_recorda_review.py::RecordaReviewTests::test_admission_and_owner
normative: devguide/recorda_review.md
blocked_by: []
supersedes: []
---

# Recorda coverage of public operations

**Reported** on 11 December 2026 after the [MolSysMT preparation trial](https://git.uibcdf.org/MolI/molsysmt/issues/729).
**Partial** on 29 December. The suite adopted the review rule and
delivered the guide to 26 review branches. Ackredit, MolSysMT and
MolSysViewer integrated it. Other integrations and local reviews remain open.

## What

The [member rule](../recorda_review.md) applies the [MolI decision](https://git.uibcdf.org/MolI/MolI/issues/101#issuecomment-20967)
and [per-call convention](https://git.uibcdf.org/MolI/MolI/issues/99).
Review every member, offer recording at consequential public operations
and preserve caller control of capture and disclosure.

## How

The [canonical guide](../../MOLSYSSUITE_GUIDE.md#recorda-review-for-public-operations)
routes to the verification procedure. The [admission checklist](../new_component_starter_kit.md#admission-before-generation)
and both starter workflows include the review. The [member inventory](../recorda_reviews.toml)
links each owner, source, disposition and recheck trigger. The governance
guard checks coverage, required fields, member issue identity and the
presence of evidence for supported scopes. It cannot assess the relevance
of the evidence or verify an installation.

## Why

An operation may return a useful result even when some requested inputs
were unusable. A single success status hides that distinction. Recording
the reader's actual decisions and the parent's choices separately lets
callers recover the outcome without running the operation twice.

## What is measured and what is assumed

The 28 December snapshot covers the Forgejo main revisions observed
between 23:55:05 and 23:55:06 CDMX. For each registered repository, inspect
the linked source and use `git grep -n -I -i -E 'recorda|return_recorda' "$rev"`
on tracked source, tests, metadata and instructions. Search results and
the absence of a match inform review. Neither proves runtime behavior.

| Initial assessment | Members | What remains |
| --- | ---: | --- |
| Source subset | 1 | MolSysMT owns the conversion, extraction and preparation examples. Check other families individually. |
| Delegated view | 1 | ModelMT forwards a MolSysMT reader record. Assess other decisions separately. |
| Candidate decisions | 14 | Owners identify eligible public families and test capture or explain the gap. |
| Deferred | 2 | ProteinMT needs a public execution boundary. MolSysSketcher needs a reviewed host or browser route. |
| Proposed exclusions | 8 | Owners confirm the scoped role and its recheck trigger. |

See the [commands and test results](../rollouts/recorda_receiving_139_20261229.md)
for six MolSysMT checks, two ModelMT checks and one cross-component test.
The [advance notice](https://git.uibcdf.org/MolI/MolSysSuite/issues/139#issuecomment-21499)
identifies the earlier guide at `441cbe6` and the intended replacement.
Twenty-four main branches carried the previous guide. T-Ruxy and Metabasis
had that guide in their admission PRs. The dependency graph and nine
shared noarch publishers require no changes.

## Guide delivery on 29 December

The [delivery record](../rollouts/recorda_delivery_139_20261229.json)
identifies each notice, parent, commit, review and observed main revision.
The registered synchronizer copied the [canonical file](https://git.uibcdf.org/MolI/MolSysSuite/src/commit/3d88084a46524f04ca07c8c3f56d4162b002cc4a/MOLSYSSUITE_GUIDE.md).
Forgejo returned the same bytes for every branch. Each new commit changed
only that file. Between 00:29:13 and 00:29:35 CDMX, 24 default branches
still held the previous guide and two lacked the file.

| Delivery | Count | Owner action |
| --- | ---: | --- |
| New PR | 23 | Review the single file and complete applicable integration checks. |
| Updated admission PR | 2 | Review the full [T-Ruxy #18](https://git.uibcdf.org/MolI/truxy/pulls/18) and [Metabasis #2](https://git.uibcdf.org/MolI/metabasis/pulls/2) changes. |
| [TopoMT branch](https://git.uibcdf.org/MolI/topomt/commit/4550e599d7b70d303427fb5a2b36e34cd073c3e2) | 1 | Resolve [the collection collision](https://git.uibcdf.org/MolI/topomt/issues/53#issuecomment-21778) and rerun the full suite before opening a PR. |

The common guide check passed 26 times, local index checks 24 times
and local developer guide validation twice. In 20 repositories, 556
isolated reporting tests passed. MolSysSketcher needed TypeScript 5.9.3
in the private copy and MolSysMT needed a full checkout for link validation.

The [serial turn](https://git.uibcdf.org/MolI/MolI-Infraestructura/issues/1#issuecomment-21684)
covered the two required pre-PR suites. [PyUnitWizard #112](https://git.uibcdf.org/MolI/pyunitwizard/pulls/112)
passed 1,548 tests with one strict JSON skip after generating ignored
version metadata. TopoMT stopped before execution. Two JUnit collection
errors came from one module name shared by MOLE and Molovol. Running
just those paths reproduced the collision on the clean parent. The
delivery record includes timings, limits and report digests.

Forgejo showed 173 pending statuses and 33 failures reported at zero
seconds across 20 member commits. Fifteen parents showed the same failing
workflows. The other five parents and six additional delivery commits
returned no statuses. The central guide commit had 12 pending statuses
and two noarch workflow failures at zero seconds, also seen on its parent.
Hosted validation remains open. The initial delivery check established
branch contents only. The follow-up below checks actual merges.

## Integration and owner evidence on 29 December

The [follow-up](../rollouts/recorda_integration_139_20261229.md) and
[revision inventory](../rollouts/recorda_integration_139_20261229.json)
confirm three merges by ancestry and content. The remaining 22 PRs
and one TopoMT branch would bring all 26 copies into agreement at the
observed revisions. The two-path TopoMT check collected eight tests
with the owner's proposed repair. The full suite remains due.

Ackredit confirmed the exclusion for attribution decisions.
MolSysMT closed [its review](https://git.uibcdf.org/MolI/molsysmt/issues/817#issuecomment-21868).
MolSysViewer and BindingMT documented provider behavior and still
need to review native decisions. ModelMT delegates the reader view
through two entry points. The [four new members](../rollouts/recorda_integration_139_20261229.md#four-incubating-members)
have separate checks for delegated import, mesh construction, trajectory
continuity and the first executable ProteinMT result.

The [source replay](../rollouts/recorda_integration_139_20261229.md#results-with-the-matching-extension)
passed all 57 selected cases with the PyUnitWizard 0.29.7 tag and a
private MolSysMT extension built from the tested source. The earlier
binary lacked the XTC reader. A successful ModelMT read preserved all
four missing slots and returned no candidates in the empty fixture.

## Alternatives and refuted paths

Capturing every helper would duplicate work and obscure who selected the
method. A required runtime dependency would also burden pure reporting
and guidance roles. Instead record a justified disposition for each role.

## Scope and exclusions

This is a contributor policy and starter change. The frozen policy caller,
member package requirements and publication inputs stay unchanged.
Separate the [SMonitor adapter checks](../archive/smonitor_diagnostic_handoff.md)
from recording scientific decisions. Browser transport, distributed
sessions and project interpretation remain separately owned.

## Acceptance criteria

- Distribute the published canonical guide with the registered synchronizer.
  Verify each default branch or a documented bounded exception.
- Confirm each member's contributor route and developer record. Include
  each family, provider, local evidence or reason and next review trigger.
- Verify the first supported delivery against the [checklist](../recorda_review.md#verify-the-first-delivery).
  Keep source, installed and public scope distinct. Return results and
  pending exceptions to [MolI #101](https://git.uibcdf.org/MolI/MolI/issues/101).

## Local implementation issues

The [inventory](../recorda_reviews.toml) contains all 26 owner links.
[MolSysMT #817](https://git.uibcdf.org/MolI/molsysmt/issues/817) and
the original MolSysMT #729 are closed for their recorded scopes. Follow
[ModelMT #1](https://git.uibcdf.org/MolI/modelmt/issues/1) for the reader
and its scientific scope.

## Dependencies and risks

Support for `recorda.call` depends on the actual imported provider.
Check revisions and paths before claiming compatibility. A missed filter
can expose private metadata. Retain only permitted summaries and references.

## Provenance

28–29 December 2026, Ixtlilton, Linux x86_64, `MolI_dev@3.14`, CPython
3.14.10. Used `python devtools/scripts/suite_status.py --format json`,
private checkouts and the [recorded commands](../rollouts/recorda_receiving_139_20261229.md).
Use `python devtools/scripts/python_distribution_status.py --publisher-kind shared-noarch`
for the publisher inventory. No primary worktree or shared environment
change was required.
