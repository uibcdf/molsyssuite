---
summary: Deliver the ArgDigest domain guide to 11 registered consumers and review positional bypass.
issue: https://git.uibcdf.org/MolI/MolSysSuite/issues/151
status: partial
opened: 2026-12-27
closed:
verification: measured
area: [governance, documentation, compatibility]
guard: tests/test_governance.py::VendoredGuideSynchronizationTests::test_registered_guide_can_be_synchronized_byte_identically
normative: devguide/vendored_guides.md
blocked_by: []
supersedes: []
---

# ArgDigest domains and positional bypass

## Main branches on 28 December 2026

The [19:30 CDMX inventory](../rollouts/digest_guides_150_151_20261228.json)
verified two integrations on main, [MolSysMT](https://git.uibcdf.org/MolI/molsysmt/commit/e03152f3bb809dac3784a8016072a5bdf8f88ad6)
and [MolSysViewer](https://git.uibcdf.org/MolI/molsysviewer/commit/4fc537ee61f56843569ccfb0bf8d87c532108208).
Seven copies were stale. [Metabasis #2](https://git.uibcdf.org/MolI/metabasis/pulls/2)
and [ModelMT #4](https://git.uibcdf.org/MolI/modelmt/pulls/4#issuecomment-20352)
still supply the two missing copies. All 11 local integrations match
[ArgDigest main](https://git.uibcdf.org/MolI/argdigest/src/commit/6401c8dbf25f93af38cbf04cf4c528d3d7b97e8a/standards/ARGDIGEST_GUIDE.md),
which retains the handoff digest. The [joint check](depdigest_tracing_guide.md#main-branches-on-28-december-2026)
explains how we confirmed the MolSysViewer merge and verified the trees.

The [20:27 inventory](../rollouts/pyunitwizard_guide_160_20261228.json)
retained those counts after the PyUnitWizard update. The
[TopoMT attempt](depdigest_tracing_guide.md#pre-pr-checks-on-28-december)
remains incomplete. The owner has the collection and dependency test
corrections separately from the three guides.

## Delivery on 27 December 2026

The [provider handoff](https://git.uibcdf.org/MolI/MolSysSuite/issues/151#issuecomment-18024)
named ten destinations. The current registry also includes ModelMT. At
23:08 Mexico City time on 27 December all 11 [published review commits](../rollouts/digest_guides_150_151_20261227.json)
matched the [canonical guide](https://git.uibcdf.org/MolI/argdigest/src/commit/a08854335b965bf34572268aca62e950f3d72e19/standards/ARGDIGEST_GUIDE.md).
The file at `a088543` is identical to the one supplied at `7704029`.

### Receiving decisions

Nine main branches still had the earlier guide. The two first copies
were in the onboarding reviews for Metabasis and ModelMT. All eleven
routes also carry the [DepDigest source guide](depdigest_tracing_guide.md).
The shared inventory records each base, review commit, main copy, owner
notice and validation result. Each latest commit touches only registered
guide files.

| Owner | Review | Main at observation |
| --- | --- | --- |
| AlloMT | [#57](https://git.uibcdf.org/MolI/allomt/pulls/57) | Earlier |
| BindingMT | [#126](https://git.uibcdf.org/MolI/bindingmt/pulls/126) | Earlier |
| ElastNetMT | [#17](https://git.uibcdf.org/MolI/elastnetmt/pulls/17) | Earlier |
| Lindelint | [#9](https://git.uibcdf.org/MolI/lindelint/pulls/9) | Earlier |
| Metabasis | [#2](https://git.uibcdf.org/MolI/metabasis/pulls/2) | Missing |
| ModelMT | [#4](https://git.uibcdf.org/MolI/modelmt/pulls/4) | Missing |
| MolSysMT | [#803](https://git.uibcdf.org/MolI/molsysmt/pulls/803) | Earlier |
| MolSysSketcher | [#73](https://git.uibcdf.org/MolI/molsyssketcher/pulls/73) | Earlier |
| MolSysViewer | [#421](https://git.uibcdf.org/MolI/molsysviewer/pulls/421) | Earlier |
| PharmacophoreMT | [#201](https://git.uibcdf.org/MolI/pharmacophoremt/pulls/201) | Earlier |
| TopoMT | [Pre-PR branch](https://git.uibcdf.org/MolI/topomt/issues/51#issuecomment-19479) | Earlier |

[Ackredit](https://git.uibcdf.org/MolI/ackredit/issues/2#issuecomment-19528)
has a separate root copy marked 0.12.0 outside the registered relationships.
It was left untouched. The owner received a request to choose managed
synchronization or retirement.

## Which behavior matters

Section 4.5 uses a bound selector to choose allowed keywords. In fresh
interpreters the example returned true for OpenMM, false for MolSysMT and
no decision for an unknown or unhashable engine. Validate a selector
separately when an unsupported value must fail. Seven literal delegating
domain declarations were found in Ackredit, MolSysMT, PharmacophoreMT
and TopoMT.

With the old positional bypass, `read("demo", True, seletion="one")`
could enter a closed function and use its default selection. Both decorator
forms now raise `TypeError` before entry. On older sources pass bypass by
name when the signature permits. The [source comparison](../archive/argdigest_depdigest_evidence.md)
records the separate correction for validated calls and owner tests.

For the [bounded search](../rollouts/argdigest_compatibility_153_20261227.json),
parse Python source with `ast` on the recorded revisions. Exclude tests,
devtools, examples, archives, documentation and benchmarks. Match calls
by final function name and the positional index of `skip_digestion` in
decorated definitions, adjusting for `self` and `cls`. Inspect a literal
`True` there and omit calls with unpacked positional or keyword arguments.
The 107 possible matches reduce to 15 MolSysViewer lines. Each was a
mapping default or a mask count. No affected caller was confirmed.
Dynamic dispatch, aliases, unpacking, computed flags and callers outside
the repositories remain unmeasured.

## Reproduction and follow-up

Use isolated sibling checkouts at the recorded consumer revisions with
ArgDigest at `a088543`. Check before and after distribution. Only the
central synchronizer with `--write` updates copies. Filter adoption rows
to `ARGDIGEST_GUIDE.md`.

```bash
python -B devtools/scripts/sync_vendored_guides.py "$workspace" --guide ARGDIGEST_GUIDE.md
python -B devtools/scripts/adoption_status.py "$workspace" --kind guide --format json
```

Ixtlilton, Linux x86-64, Python 3.14.10 in `MolI_dev@3.14`. All eleven
differences cleared. The [joint validation](depdigest_tracing_guide.md)
used the same review checkouts. No package requirement changed.

- [x] Verify all published copies, notify the owners and inspect positional calls.
- [ ] Complete the [TopoMT pre-PR checks](https://git.uibcdf.org/MolI/topomt/issues/51#issuecomment-20743)
  after the owner resolves the remaining failures.
- [ ] Record each integration or bounded exception and recheck the main
  copies before closing [#151](https://git.uibcdf.org/MolI/MolSysSuite/issues/151).
