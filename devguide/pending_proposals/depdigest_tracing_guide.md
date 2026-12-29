---
summary: Verify reception of the DepDigest tracing, migration and client isolation guide on 15 member branches.
issue: https://git.uibcdf.org/MolI/MolSysSuite/issues/150
status: partial
opened: 2026-12-27
closed:
verification: measured
area: [governance, documentation]
guard: tests/test_governance.py::VendoredGuideSynchronizationTests::test_registered_guide_can_be_synchronized_byte_identically
normative: devguide/vendored_guides.md
blocked_by: []
supersedes: []
---

# DepDigest tracing and migration guide

## Main branches on 28 December 2026

At 19:30 CDMX, two of the 15 registered consumers had the current
[DepDigest source](https://git.uibcdf.org/MolI/depdigest/src/commit/00703b03abf276d75d3a963073eba11af6e45b6d/standards/DEPDIGEST_GUIDE.md).
Its bytes still match the 0.16.0 handoff. Ten main branches had the
`fa2d1af5` copy and BindingMT had `458fe495`. ModelMT and Metabasis
still needed their first copies.

- [MolSysMT #803](https://git.uibcdf.org/MolI/molsysmt/pulls/803) landed
  in [e03152f](https://git.uibcdf.org/MolI/molsysmt/commit/e03152f3bb809dac3784a8016072a5bdf8f88ad6).
- Forgejo reports [MolSysViewer #421](https://git.uibcdf.org/MolI/molsysviewer/pulls/421#issuecomment-19885)
  as closed without a merge commit. The second parent of
  [4fc537e](https://git.uibcdf.org/MolI/molsysviewer/commit/4fc537ee61f56843569ccfb0bf8d87c532108208)
  is the reviewed head `dc3be4d`. Both digest guides match on main.

The [joint inventory](../rollouts/digest_guides_150_151_20261228.json)
records the published references and local integrations separately.
For each review, run `git merge-tree --write-tree <main> <head>` in an
isolated clone and compare its registered files with the published head
and canonical source. Check both sets of sibling exports with the
commands below. The 17 merges include the four [new members](../rollouts/component_admissions_20261227.md#integration-checks-on-28-december).
All 122 guide relationships matched in the combined trees. On main, 91
matched, 18 were stale and 13 were missing. The [20:27 check](pyunitwizard_unit_boundaries.md)
uses a newer PyUnitWizard guide. The DepDigest and ArgDigest counts held.

## Pre-PR checks on 28 December

The [manual receipt](../rollouts/digest_guides_150_151_20261228.json)
records the two full commands, focused replays, imports, resource limits,
exit codes and incomplete work under `manual_validation`. On Ixtlilton,
Linux x86_64, Python 3.14.10 in `MolI_dev@3.14`, the [confirmed turn](https://git.uibcdf.org/MolI/MolI-Infraestructura/issues/1#issuecomment-20647)
ended at 20:18 CDMX after all 27 serial services exited. Temporary
dependencies stayed outside the shared environment.

- [PyUnitWizard #102](https://git.uibcdf.org/MolI/pyunitwizard/pulls/102#issuecomment-20642)
  changes only the DepDigest guide against its tested base. First
  `8d221d6` passed 1,426 cases. After integrating main at `7f46e4c`,
  `f599f88` passed 1,488. Each full run had one expected strict JSON NaN
  skip, one legacy import warning and no deselections. The owner later
  advanced to `6e15ba0`. We checked that merge tree for guide and
  manifest compatibility only.
- [TopoMT #51](https://git.uibcdf.org/MolI/topomt/issues/51#issuecomment-20743)
  stopped at collection on the two-guide tree `51fc69b`. The same
  [test module collision](https://git.uibcdf.org/MolI/topomt/issues/53#issuecomment-20693)
  reproduced on main. Adding only two package markers restored collection
  of 6,845 cases. The eight original CLI tests still need their commands.
- At 1,119 seconds the serial retry on `3aad29a` was on course to exceed
  the agreed turn. The interrupted run had 339 passes, 31 skips, 17
  failures and 6,458 unexecuted cases. Nine failures used a removed
  [private lookup](depdigest_source_compatibility.md#topomt-dependency-tests-on-28-december).
  The other [eight failures](https://git.uibcdf.org/MolI/topomt/issues/74#issuecomment-20696)
  reproduced on unmodified TopoMT main with MolSysMT at `950998d`.
  The owner needs to choose the intended geometry for periodic inputs.
  Neither test correction is part of the three-guide proposal `7e14a9d`.

## Internal source 0.16.0 at 23:08 Mexico City time

On 27 December 2026 the [provider lifted the hold](https://git.uibcdf.org/MolI/MolSysSuite/issues/150#issuecomment-19280)
and confirmed [the 0.16.0 source guide](https://git.uibcdf.org/MolI/depdigest/src/commit/3bb2364aac8fb3eae7cd369cd7b32d8042925a7f/standards/DEPDIGEST_GUIDE.md).
The [release notice](../archive/depdigest_016_source_notice.md) keeps
0.15.2 as the public package baseline. The previous 15 review copies differed
from the new source. The [27 December inventory](../rollouts/digest_guides_150_151_20261227.json)
verifies all 15 updated commits. Eleven include the [ArgDigest domain guide](argdigest_domain_guide.md).

Ten PRs and the PyUnitWizard and TopoMT pre-PR branches were updated.
[MolSysMT #803](https://git.uibcdf.org/MolI/molsysmt/pulls/803),
[MolSysViewer #421](https://git.uibcdf.org/MolI/molsysviewer/pulls/421)
and [BindingMT #126](https://git.uibcdf.org/MolI/bindingmt/pulls/126)
follow the integrations of the prior copy. At 23:08 all 13 PRs were
open. Three main branches carried the 321022d guide, ten retained the
`fa2d1af5` digest and two had no file.

Repeat the synchronization and adoption commands below on the recorded
checkouts with registry `73c3c5a` and DepDigest `3bb2364`. Each proposal
passed byte checks locally and on Forgejo, instruction checks and the
report index. The isolated reporting selection passed 498 tests across
13 members. Exported integration trees passed another 20 tests. MolSysMT's
developer guide validator and BindingMT's example recipe and resources
passed on the review and exported trees. The repository audits retained
the same findings. These numbers count the joint delivery once, using
the same Linux, Python and administrative scope as the earlier check.

## Client isolation update at 21:19 Mexico City time

The [provider handoff](https://git.uibcdf.org/MolI/MolSysSuite/issues/150#issuecomment-18829)
replaced `4536f5b` with [321022d](https://git.uibcdf.org/MolI/depdigest/src/commit/321022d8a4cda58418f8c25c03f70e03c34ea14d/standards/DEPDIGEST_GUIDE.md).
The guide identifies runtime `b27966a` and retains 0.15.2 as the published
baseline. It explains application control of logging and warnings, deferred
annotations, passive metadata lookup, diagnostic capture and first reads.
The [consumer comparison](depdigest_source_compatibility.md) covers runtime
effects separately.

At 21:19 on 27 December, all 15 [published review commits](../rollouts/depdigest_isolation_150_20261227.json)
matched the canonical bytes. Ten open PRs and both pre-PR branches received
one more guide-only commit. Three owners had integrated the previous guide.
Their follow-ups are [MolSysMT #801](https://git.uibcdf.org/MolI/molsysmt/pulls/801),
[MolSysViewer #418](https://git.uibcdf.org/MolI/molsysviewer/pulls/418)
and [BindingMT #125](https://git.uibcdf.org/MolI/bindingmt/pulls/125).
All 13 PRs remained open. On main, three copies matched `4536f5b`, ten
matched the earlier `fa2d1af5` digest and two were missing. The
[0.16.0 advance notice](https://git.uibcdf.org/MolI/MolSysSuite/issues/150#issuecomment-18937)
requests a pause on further distribution until the provider confirms
the source and digest.

The same two commands below ran on isolated review checkouts against
the registry at `3f69f216` and provider at `321022d`. Check mode first
found 15 differences. After synchronization it passed and all 15 adoption
rows were current. Each published head and guide digest was verified on
Forgejo. Instructions and indexes passed at all 15 owners. The reporting
selection passed 500 tests across 13 members. MolSysMT passed its developer
guide validator. MolSysSketcher used the index check. Seven temporary
merge trees passed their index checks, with 18 more reporting tests across
five trees. BindingMT's example recipe and resource checks passed on the
checkout and a fresh Git archive. Existing conformance findings stayed
unchanged. The same host, interpreter and administrative limits below apply.

## Earlier delivery at 20:49 Mexico City time

At 20:49 Mexico City time on 27 December 2026, all 15 proposed copies
matched the [published guide](https://git.uibcdf.org/MolI/depdigest/src/commit/4536f5b21a1862e5b00db995c06e451c74c2c5d4/standards/DEPDIGEST_GUIDE.md).
[MolSysMT](https://git.uibcdf.org/MolI/molsysmt/commit/d39313d8516e41d2e7f5225c633f82bd8fab49e1)
and [MolSysViewer](https://git.uibcdf.org/MolI/molsysviewer/issues/41#issuecomment-18586)
had integrated that revision. The [source inventory](../rollouts/depdigest_tracing_150_20261227.json)
records each notice, review, proposed commit and observed main commit.

### What changed and why

[DepDigest #25](https://git.uibcdf.org/MolI/depdigest/issues/25) corrected
an expectation that could mislead developers investigating missing dependencies.
`@dep_digest` and `check_dependency` add no trace frame. The
`DEP-ERR-MISS-001` event still identifies the caller. With tracing enabled,
an enclosing operation decorated with `@signal` supplies its own frame.
The [provider example test](https://git.uibcdf.org/MolI/depdigest/src/commit/4536f5b21a1862e5b00db995c06e451c74c2c5d4/tests/test_smonitor_guide.py)
checks both paths. Whether any consumer depended on the earlier wording
remains unknown.

The [first correction](https://git.uibcdf.org/MolI/MolSysSuite/issues/150#issuecomment-17896)
at `1387ecb` reached the review branches. During distribution, DepDigest
[published a replacement](https://git.uibcdf.org/MolI/MolSysSuite/issues/150#issuecomment-18350)
at `4536f5b`. It retains the example and adds migration notes for unreleased
source `69511a4`. Keep the existing package requirements. [MolSysSuite #152](https://git.uibcdf.org/MolI/MolSysSuite/issues/152)
tracks audit behavior, registry reads and defaults separately. This delivery
does not qualify those changes for installed consumers or change 0.15.2.

### Owner reviews at 20:49

| Owner issue | Review | File on main at the recorded revision |
| --- | --- | --- |
| [MolSysMT #795](https://git.uibcdf.org/MolI/molsysmt/issues/795#issuecomment-18540) | [#796](https://git.uibcdf.org/MolI/molsysmt/pulls/796) | Current |
| [MolSysViewer #41](https://git.uibcdf.org/MolI/molsysviewer/issues/41) | [#417](https://git.uibcdf.org/MolI/molsysviewer/pulls/417) | Current |
| [BindingMT #122](https://git.uibcdf.org/MolI/bindingmt/issues/122) | [#124](https://git.uibcdf.org/MolI/bindingmt/pulls/124) | Tracing only |
| [Metabasis #1](https://git.uibcdf.org/MolI/metabasis/issues/1) | [#2](https://git.uibcdf.org/MolI/metabasis/pulls/2) | Missing |
| [ModelMT #1](https://git.uibcdf.org/MolI/modelmt/issues/1) | [#4](https://git.uibcdf.org/MolI/modelmt/pulls/4) | Missing |
| [ArgDigest #30](https://git.uibcdf.org/MolI/argdigest/issues/30) | [#40](https://git.uibcdf.org/MolI/argdigest/pulls/40) | Previous |
| [PharmacophoreMT #4](https://git.uibcdf.org/MolI/pharmacophoremt/issues/4) | [#201](https://git.uibcdf.org/MolI/pharmacophoremt/pulls/201) | Previous |
| [ElastNetMT #6](https://git.uibcdf.org/MolI/elastnetmt/issues/6) | [#17](https://git.uibcdf.org/MolI/elastnetmt/pulls/17) | Previous |
| [Lindelint #2](https://git.uibcdf.org/MolI/lindelint/issues/2) | [#9](https://git.uibcdf.org/MolI/lindelint/pulls/9) | Previous |
| [Ackredit #2](https://git.uibcdf.org/MolI/ackredit/issues/2) | [#110](https://git.uibcdf.org/MolI/ackredit/pulls/110) | Previous |
| [PeptideMT #4](https://git.uibcdf.org/MolI/peptidemt/issues/4) | [#22](https://git.uibcdf.org/MolI/peptidemt/pulls/22) | Previous |
| [AlloMT #1](https://git.uibcdf.org/MolI/allomt/issues/1) | [#57](https://git.uibcdf.org/MolI/allomt/pulls/57) | Previous |
| [MolSysSketcher #1](https://git.uibcdf.org/MolI/molsyssketcher/issues/1) | [#73](https://git.uibcdf.org/MolI/molsyssketcher/pulls/73) | Previous |
| [PyUnitWizard #5](https://git.uibcdf.org/MolI/pyunitwizard/issues/5) | [Pre-PR branch](https://git.uibcdf.org/MolI/pyunitwizard/issues/5#issuecomment-18544) | Previous |
| [TopoMT #51](https://git.uibcdf.org/MolI/topomt/issues/51) | [Pre-PR branch](https://git.uibcdf.org/MolI/topomt/issues/51#issuecomment-18552) | Previous |

MolSysViewer and BindingMT had already integrated the first correction
through [#416](https://git.uibcdf.org/MolI/molsysviewer/pulls/416#issuecomment-18358)
and [#123](https://git.uibcdf.org/MolI/bindingmt/pulls/123#issuecomment-18507).
Their follow-ups start from those owners' main branches. The two existing
onboarding PRs retain their other changes. Every guide update in this
round touches only `DEPDIGEST_GUIDE.md`.

### Reproduction and evidence

Use isolated sibling checkouts at the [recorded revisions](../rollouts/depdigest_tracing_150_20261227.json)
and the central registry at `df34b21`. Run the following twice, first with
the 15 main commits and then with the 15 proposed commits. Select only
`DEPDIGEST_GUIDE.md` rows from the second command.

```bash
python -B devtools/scripts/sync_vendored_guides.py "$workspace" --guide DEPDIGEST_GUIDE.md
python -B devtools/scripts/adoption_status.py "$workspace" --kind guide --format json
```

Check mode reported 13 differences on main and passed on all 15 proposed
commits. Distribution used the same synchronizer with `--write` after it
verified the canonical source against Forgejo main. Local edits to consumer
copies would lose the byte identity required by the [guide policy](../vendored_guides.md).

On Ixtlilton, Linux x86-64, Python 3.14.10 in `MolI_dev@3.14`, the
focused provider run passed 190 tests. All 15 instruction and index checks
passed. The isolated reporting modules passed 502 tests across 13 members.
MolSysMT passed its developer guide validator. MolSysSketcher used the
index check. Repository audits retained their existing findings. The
inventory lists the exact test commands and remaining findings per owner.
Temporary merge trees for
AlloMT, ModelMT, PharmacophoreMT and TopoMT passed another 11 reporting
tests. These trees describe local checks only.

The administrative checks ran serially with native thread limits.
Peak demand was unmeasured. No shared heavy-work turn or systemd
containment was claimed. Full suites require an operator-confirmed
[site turn](https://git.uibcdf.org/MolI/MolI-Infraestructura/src/commit/1abd05f015bb1a6be9a2b837041c2fa8d69b84e8/operations/ixtlilton-local-ci.md#interim-manual-work-on-ixtlilton).

## Acceptance and follow-up

- [x] Notify every registered owner and verify all proposed copies through
  `3bb2364`. Preserve separate receipts for each delivery.
- [x] Record both PyUnitWizard runs and open the owner's review.
- [ ] Recheck TopoMT against current main and complete `pytest tests/`
  under the site procedure before opening its PR.
- [ ] Record each owner's integration commit and recheck fresh main
  snapshots against the current provider. Reconcile later guide revisions
  before closing [#150](https://git.uibcdf.org/MolI/MolSysSuite/issues/150).
