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
**Partial** on 29 December. The suite adopted the review rule and tested
two source boundaries. Member confirmation and guide delivery remain open.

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

The [inventory](../recorda_reviews.toml) contains all 26 owner links. Use
[MolSysMT #817](https://git.uibcdf.org/MolI/molsysmt/issues/817) for broader
coverage and [ModelMT #1](https://git.uibcdf.org/MolI/modelmt/issues/1)
for the reader and its scientific scope. The original MolSysMT #729
remains closed. A new receiving issue leaves its historical scope intact.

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
