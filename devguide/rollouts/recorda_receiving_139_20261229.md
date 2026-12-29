# Recorda source checks for MolSysMT and ModelMT

On 28–29 December 2026 [suite #139](https://git.uibcdf.org/MolI/MolSysSuite/issues/139)
exercised two boundaries. MolSysMT owns the recorded operation. ModelMT
returns the reader's view when opening a synthetic archive. The selected
member tests passed 6 and 2 cases respectively. The additional suite
test passed one case. No tests in those selections skipped.

Use the [original suite probe](https://git.uibcdf.org/MolI/MolSysSuite/src/commit/3d88084a46524f04ca07c8c3f56d4162b002cc4a/devtools/probes/recorda_delegation.py)
for this historical selection. The [subsequent checks](recorda_integration_139_20261229.md)
also cover a second ModelMT entry point introduced after this revision.

## Sources and environment

Use clean checkouts at these revisions. The version strings below are
observations from the imported modules. Editable metadata can lag behind
the imported files. Recorda reporting 0.3.3 does not establish that an
installed release contains this development API.

| Source | Commit | Module version |
| --- | --- | --- |
| MolSysMT | `831c0f7a06627a4804da7af121b94323a35a1f0e` | `0+unknown` |
| ModelMT | `9736e16e00ac5bf6f90634aef6b48584b0ee5a4a` | `0.1.0+unknown` |
| Recorda | `90017534c0d4019111f143f5b25c0301a901bb5a` | `0.3.3` |
| SMonitor | `2688d699b66ddb51be25e6d11e4d52895d608489` | `0.23.0+7.g0319f65` |
| ArgDigest | `6401c8dbf25f93af38cbf04cf4c528d3d7b97e8a` | `0.17.1+10.g39e10ff` |
| DepDigest | `00703b03abf276d75d3a963073eba11af6e45b6d` | `0.15.2+7.g60179c1` |
| PyUnitWizard | `9438a918b25ea453e5ccfd63a9b161aa2bf9f1c7` | `0.29.5+5.g4b68ca4` |
| Ackredit | `a95a95beece69748e1d5c5d936a7d4e58a1e786a` | `0.12.2+6.g7b4814d` |

Ixtlilton, Linux x86_64, `MolI_dev@3.14`, Python 3.14.10, NumPy 2.5.5,
pytest 9.2.0, pytest-receptor 1.2.3+6.g4687c72. Each fresh interpreter
used the listed source roots, excluded conflicting editable finders and
checked the resolved paths of the imported members. MolSysMT's installed
metadata read `0.23.0+1045.gbe9aadc06`. The private copy used an existing
`molsysmt/_rust.abi3.so` with SHA-256
`baf0ea84c0e5bfd9974f9edac54e307962b8772d3ea42e3f3e37270422c096ce`.
No new build or binary provenance claim. Checks ran serially on one CPU
with native thread limits and per-command timeouts. No reserved allocation
or measured peak.

## Reproduction

Set `sources` to the directory with the eight lower-case checkout names
above and `suite` to the MolSysSuite checkout at `3d88084`. Use a compatible private
environment. Confirm import paths before accepting results. Keep temporary
files, caches and journals private. The fixture generates synthetic data.

```bash
export MODELMT_MOLSYSMT="$sources/molsysmt"
export PYTHONPATH="$sources/recorda/src:$sources/molsysmt:$sources/modelmt:$sources/smonitor:$sources/argdigest:$sources/pyunitwizard:$sources/depdigest:$sources/ackredit"
cd "$sources/molsysmt"
b=tests/basic/test_recorda_call_provenance.py
p=tests/build/test_preparation_recorda.py
python -B -m pytest --receptor=llm -q -p no:cacheprovider -o addopts= \
  "$b::test_conversion_record_retains_actual_reader_axes_and_native_report" \
  "$b::test_nested_requests_keep_the_same_session_and_exclude_sibling_calls" \
  "$b::test_validation_failure_has_a_recoverable_journal" \
  "$b::test_previous_recorda_package_keeps_ordinary_calls_working" \
  "$p::test_assembly_record_bounds_transforms_and_chain_copies" \
  "$p::test_preparation_capture_policy_and_unchanged_outcome"
cd "$sources/modelmt"
python -B -m pytest --receptor=llm -q -p no:cacheprovider -o addopts= \
  tests/test_offline.py::test_recorda_delegation_preserves_the_failed_slot \
  devguide/evidence/test_reader_capture.py::test_recorda_capture_preserves_import
cd "$suite"
PYTHONPATH="$sources/modelmt/devguide/evidence:$PYTHONPATH" \
  python -B -m pytest --receptor=llm -p no:cacheprovider -q devtools/probes/recorda_delegation.py
```

## Results and limits

- [MolSysMT](https://git.uibcdf.org/MolI/molsysmt/issues/817) kept its
  native result and report. The reopened conversion identified the file
  reference, actual adapter, atom indices 0 and 2 and structure index 0.
  The caller's session preserved parent and child identities and excluded
  unrelated operations. A native argument error led to a recoverable failed
  operation. Removing `recorda.call` preserved ordinary conversion and
  rejected the explicit request. The assembly fixture counted one merge
  per invocation and checked bounded summaries and policy controls.
- [ModelMT](https://git.uibcdf.org/MolI/modelmt/issues/1) checked delegation
  with a test double and a separate real reader. The reopened view preserved
  the manifest digest and counts of two valid, one invalid and one missing
  slot. Native results, coordinates, confidence values and axes matched.
- The original suite probe checked
  the real reader in a caller-owned session. Six valid requests called it
  once each. An integer flag failed before the reader. The parent had
  eight operations including itself, and the reader view contained the
  seven descendants. Neither included the two surrounding reads. A disabled
  payload preserved identity without the manifest path or digest. An excluded
  profile returned no operation ID. Reopening used the original IDs.

The selected worktrees stayed clean. Keep journals in disposable scratch.
No predictor, full suite, installed package qualification, project routing
or independent ModelMT assessment was exercised. Other families remain
with their [owners](../recorda_reviews.toml).
