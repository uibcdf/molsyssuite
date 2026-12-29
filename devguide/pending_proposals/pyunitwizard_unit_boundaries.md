---
summary: Track the PyUnitWizard registry, standard unit and integer length changes across 15 candidate consumers.
issue: https://git.uibcdf.org/MolI/MolSysSuite/issues/160
status: partial
opened: 2026-12-28
closed:
verification: measured
area: [governance, documentation, compatibility]
guard: tests/test_governance.py::VendoredGuideSynchronizationTests::test_registered_guide_can_be_synchronized_byte_identically
normative: devguide/vendored_guides.md
blocked_by: [https://git.uibcdf.org/MolI/topomt/issues/51]
supersedes: []
---

# PyUnitWizard guidance and consumer boundaries

## What changed

The [provider handoff](https://git.uibcdf.org/MolI/MolSysSuite/issues/160#issuecomment-20611)
confirmed main `7f46e4c` after the earlier `e26492d` baseline. Development
changes isolate foreign Pint lookups, preserve active standards when an
entry is invalid and avoid modifying caller dimension dictionaries.
The [canonical guide](https://git.uibcdf.org/MolI/pyunitwizard/src/commit/7f46e4ce76243870e4bd065e0ff78ef5d03f864c/standards/PYUNITWIZARD_GUIDE.md#L66-L71)
adds the integer array rules for managed nm, angstrom and pm conversions.
All integers must be exactly representable in binary64. One unsafe value
keeps the full array on the existing Pint path.

The [follow-up at 6e15ba0](https://git.uibcdf.org/MolI/MolSysSuite/issues/160#issuecomment-20654)
kept the guide bytes. It also covers derived power and explicit backend
requests for compound standards. Request `form="string"` when parsing
text. Use explicit conversion targets on older versions. The PyUnitWizard
team owns implementation, provider tests and publication.

## Distribution on 28 December 2026

At 20:27 CDMX the [published inventory](../rollouts/pyunitwizard_guide_160_20261228.json)
showed ten older copies on main and two absent ones. The new source
accounts for all ten additional differences since the
[19:30 snapshot](../rollouts/digest_guides_150_151_20261228.json).
Only `PYUNITWIZARD_GUIDE.md` changed in each distribution commit.

| Review route | Consumer handoffs |
| --- | --- |
| New guide PRs | [MolSysMT](https://git.uibcdf.org/MolI/molsysmt/pulls/809), [MolSysViewer](https://git.uibcdf.org/MolI/molsysviewer/pulls/429), [OpenCASTp](https://git.uibcdf.org/MolI/opencastp/pulls/25) |
| Existing guide PRs | [AlloMT](https://git.uibcdf.org/MolI/allomt/pulls/57#issuecomment-20728), [BindingMT](https://git.uibcdf.org/MolI/bindingmt/pulls/126#issuecomment-20721), [ElastNetMT](https://git.uibcdf.org/MolI/elastnetmt/pulls/17#issuecomment-20713), [Lindelint](https://git.uibcdf.org/MolI/lindelint/pulls/9#issuecomment-20718), [MolSysSketcher](https://git.uibcdf.org/MolI/molsyssketcher/pulls/73#issuecomment-20731), [PharmacophoreMT](https://git.uibcdf.org/MolI/pharmacophoremt/pulls/201#issuecomment-20709) |
| First copies in onboarding proposals | [Metabasis](https://git.uibcdf.org/MolI/metabasis/pulls/2#issuecomment-20736), [ModelMT](https://git.uibcdf.org/MolI/modelmt/pulls/4#issuecomment-20739) |
| Full check pending | [TopoMT](https://git.uibcdf.org/MolI/topomt/issues/51#issuecomment-20743) |
| Runtime candidates outside the guide list | [ArgDigest optional pipelines](https://git.uibcdf.org/MolI/argdigest/issues/42#issuecomment-20763), [LandscapeMT](https://git.uibcdf.org/MolI/landscapemt/issues/2#issuecomment-20765), [ViableMT](https://git.uibcdf.org/MolI/viablemt/issues/1#issuecomment-20767) |

## MolSysViewer receipt

[PR #429](https://git.uibcdf.org/MolI/molsysviewer/pulls/429#issuecomment-20867)
is closed in Forgejo without a merge flag. The second parent of
[`bc553e56`](https://git.uibcdf.org/MolI/molsysviewer/commit/bc553e5604c6c278e14b5df6d440ffdf79def3a1)
is the reviewed `9ab527d2`. Only the guide changed against the first
parent. The merge is an ancestor of main `68bdd4aa`. Its copy matches
the canonical guide at PyUnitWizard `0b63c421`. This is the first
confirmed main integration among the 12 recipients. The
[22:59 CDMX inventory](../rollouts/integration_review_20261228.md)
still shows nine stale and two missing copies of this guide.

The [owner's recorded checks](https://git.uibcdf.org/MolI/molsysviewer/src/commit/68bdd4aa3769e1a4e84262cb1e2d0e951088d55e/devguide/development_data.md#length-conversions)
used Pint 0.25.3. For inputs `[249, 250, 251]` pm the strict comparison
`nm < 0.25` selected 249 and 250 on both signed and unsigned 64-bit
integer arrays at `e26492d`. At `7f46e4c` only 249 passed. The float64
control selected only 249 on both revisions. Both recorded the expected
section points and four fallback cases.

On Ixtlilton we matched the manifest digest to `devguide/development_data.sha256`
at `68bdd4aa`, checked all nine files with `sha256sum --check --strict SHA256SUMS`
and recomputed the masks from the saved conversions. Comparing SHA-256
against the two Git revisions verified 50 and 51 tracked imports respectively.
The generated `_version.py` was excluded. The [control hashes and arrays](../rollouts/integration_review_20261228.json)
describe a review of the owner's saved data. This leaves the MolSysSketcher
projection check and package qualification open.

## Consumer checks

- [MolSysSketcher](https://git.uibcdf.org/MolI/molsyssketcher/issues/67#issuecomment-20523)
  retains the checked float64 conversion until the adopted provider passes
  the strict 250 pm threshold. Compare 249, 250 and 251 pm and keep equality
  distinct from values on either side. Removing the guard on the strength
  of a source notice would leave older environments untested.
- [MolSysMT](https://git.uibcdf.org/MolI/molsysmt/issues/764#issuecomment-20520)
  retains the historical charge audit. A search of tracked Python source
  in the 15 candidates found seven direct `get_standard_units` calls.
  Six [H5MSM file labels](https://git.uibcdf.org/MolI/molsysmt/src/commit/950998d1e4703c7ba29ae48ba357726a6b30ad0e/molsysmt/native/h5msm_file_handler.py#L235-L277)
  request text. The [B-factor writer](https://git.uibcdf.org/MolI/molsysmt/src/commit/950998d1e4703c7ba29ae48ba357726a6b30ad0e/molsysmt/form/molsysmt_Structures/to_file_h5msm.py#L191-L197)
  omits the form and converts the label to text. No explicit backend
  request was identified among the seven. The inventory records the AST
  search and exclusions. Aliases, dynamic calls and stored data remain
  outside this check.

## Verification and acceptance

Ixtlilton, Linux x86_64, Python 3.14.10 in `MolI_dev@3.14`. Use isolated
sibling checkouts at the recorded revisions. Check the selected source,
write through the registered synchronizer, then check the copies again.

```bash
python -B devtools/scripts/sync_vendored_guides.py "$workspace" --guide PYUNITWIZARD_GUIDE.md
python -B devtools/scripts/sync_vendored_guides.py "$workspace" --guide PYUNITWIZARD_GUIDE.md --write
python -B devtools/scripts/sync_vendored_guides.py "$workspace" --guide PYUNITWIZARD_GUIDE.md
python -B devtools/scripts/adoption_status.py "$workspace" --kind guide --format json
```

The member instruction and index checks passed. The selected administrative
tests passed 494 cases, including 468 in MolSysViewer. Fourteen overlapping
cases passed again on five exported integrations. The inventory records
the commands and remaining repository findings. Both sets of 23 manifests
matched the dependency graph. At the same snapshot 81 of 122 guide copies
matched on main. All 122 matched after combining the published reviews
locally. These results cover source files and administrative checks.

- [x] Confirm provider bytes, deliver all 12 review copies and record the
  other three runtime notices.
- [ ] Record owner integrations or bounded exceptions and repeat the
  registry checks against fresh main branches.
- [ ] Record consumer outcomes or explicit deferrals for the strict
  threshold and registry boundaries. Keep artifact and release evidence
  separate when closing the coordination issue.
