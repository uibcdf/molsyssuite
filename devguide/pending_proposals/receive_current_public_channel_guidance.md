---
summary: Make current public channel hints explicit.
issue: uibcdf/molsyssuite#167
status: partial
opened: 2026-11-05
closed:
verification: measured
area: [governance, integration]
guard: tests/test_package_channels.py
normative: devguide/python_distribution_policy.md
blocked_by: [uibcdf/argdigest#54, uibcdf/pyunitwizard#154, uibcdf/molsysmt#730, uibcdf/topomt#78, uibcdf/pharmacophoremt#10, uibcdf/elastnetmt#18]
supersedes: []
---

# Make current public channel hints explicit

**Reported:** Existing issue #167; selected for Diego's second ten-issue batch on 2026-11-12.
**Status:** Partial. Central configuration/common guide are published and all 17 guide copies are independently received. Six component source-repair routes remain open.

## What

The current-state channel inventory and reusable `package_channels.py` generate explicit uibcdf Conda routes with unavailable PyPI disabled; pytest-receptor retains both verified routes. Third-party providers and pip --no-deps editable/source development remain separate. Canonical guide, starter and maintained channel guidance are aligned. The bounded 17-member / 29-input static audit finds 16 literal hint findings in six members (ArgDigest, PyUnitWizard, MolSysMT, TopoMT, PHMT and ElastNetMT). Those owner source corrections remain pending, so #167 stays partial after common guide delivery. Findings are not proof of engine availability or public package compatibility.

## ElastNetMT follow-up on 27 December 2026

The [DepDigest source comparison](depdigest_source_compatibility.md#checks-against-the-two-source-tags)
reproduced the three ElastNetMT findings on both source tags. The
[updated owner proposal](https://git.uibcdf.org/MolI/elastnetmt/pulls/19#issuecomment-20031)
uses UIBCDF Conda hints for PyUnitWizard, MolSysMT and Lindelint and
disables their PyPI suggestions. Its five tests passed on both tags.
Keep [the owner decision](https://git.uibcdf.org/MolI/elastnetmt/issues/18)
open until integration is verified. The other five historical owner
routes require separate review.

## How

Use immutable owning sources and the existing registered synchronizer. The
[batch receipt](../rollouts/second_ten_receiving_20261112.json) separates source,
public bytes, original native execution, local controls, documentary delivery
and missing owner/hosted evidence. Published Pytest Receptor 1.2.3 supplies local
test evidence. GH Run Receptor is used before targeted native job/step checks.

## Why

Close only the bounded central decision/receiving conditions. Components keep
implementation, scientific interpretation, publication, runtime adoption and
their exact artifact/platform qualification. A guide copy does not supply them.

## What is measured and what is assumed

Local inert implementation controls and the original native MolSysMT receiving
are independently observed. Numerical/GUI owner totals and private build/closure
claims remain owner-produced evidence, not central reruns. The receipt records
source paths, hashes, commands, failures and the new hosted/delivery observations
when acquired. Missing evidence is not an empty or passing result.

## Alternatives and refuted paths

Do not replace immutable packages, move policy tags, fork provider semantics,
silently upgrade primary clones or activate deferred science. Existing supported
tools and owner contracts are reused; new functionality stays independently
useful within its documented scope. No common all-component scientific gate is
added merely for this guidance.

## Scope and exclusions

Central tooling/policy and selected receiving only. Primary/human work, #82's
prefix pause, #25/#114 deferrals, TopoMT #196 and original publication/recovery
scopes remain. Component source changes require their owner route. The legacy
development prefix is retained while the new named profile is independently
qualified; no global environment migration is performed.

## Acceptance criteria

- Record the concrete source/contract/owner disposition above and its limits.
- Pass the relevant local guard or publish the normative decision named above.
- Receive applicable exact-source hosted steps; distribute common guide bytes
  through the official synchronizer with immutable consumer identities.
- Keep missing owner reviews and actual source-hint repairs open where required.
- Publish meaningful owning handoffs and retire only task-owned unneeded scratch.

## Local implementation issues

Stable owner identities are listed in the outcome and normalized batch receipt;
no owner issue is closed merely because central source or guidance is delivered.

## Dependencies and risks

Concrete pending owner work is kept explicit. Source publication does not qualify
an installed/public pair, arbitrary future schema, all platforms/minors, complete
scientific semantics or live prefix migration.

## Provenance

2026-11-12, host `nauta`, Python 3.14.7 in the retained
`molsyssuite@uibcdf_3.14` transitional environment. No shared package is installed
or replaced. Actual new environment and UML receiving are separately hosted;
task-owned sources/clones/receipts are retained until durable closeout.

## Concrete owner handoffs — 2026-11-12

- uibcdf/argdigest#54
- uibcdf/pyunitwizard#154
- uibcdf/molsysmt#730
- uibcdf/topomt#78
- uibcdf/pharmacophoremt#10
- uibcdf/elastnetmt#18

All six handoffs include immutable paths/lines and the minimal `pypi=None`, actual Conda name, `channel="uibcdf"` correction. Three existing distribution issues are reused; complete owner issue inventories support the three focused new issues. Sixteen literal findings in six members remain source-owner work. No README defect is alleged. Central guide delivery and the generator do not repair source hints or certify installed package availability.
