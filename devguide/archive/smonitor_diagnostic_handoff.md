---
summary: Verify the private SMonitor diagnostic changes at the ArgDigest and Recorda boundaries.
issue: https://git.uibcdf.org/MolI/MolSysSuite/issues/159
status: resolved
opened: 2026-12-28
closed: 2026-12-28
verification: measured
area: [diagnostics, integration]
guard:
normative: devguide/cross_component_feedback.md
blocked_by: []
supersedes: []
---

# SMonitor diagnostic delivery and catalog observation

**Reported** on 28 December 2026 by [SMonitor #51](https://git.uibcdf.org/MolI/smonitor/issues/51).
**Resolved** for the suite's source impact assessment and both owner
handoffs. Public selection remains 0.23.0.

## What

The [original notice](https://git.uibcdf.org/MolI/MolSysSuite/issues/159)
covered capture, explicit profiles, handler instances, transformed
summaries and optional scoped receipts. The [history update](https://git.uibcdf.org/MolI/MolSysSuite/issues/159#issuecomment-21023)
added bounded reads. The [next notice](https://git.uibcdf.org/MolI/MolSysSuite/issues/159#issuecomment-21188)
covered filtered previews and opt-in comparison of attempts. We checked
both `0d1744d` and [2688d69](https://git.uibcdf.org/MolI/smonitor/commit/2688d699b66ddb51be25e6d11e4d52895d608489),
whose runtime tree matches `ee9e758`.

## How

The [source receipt](../rollouts/source_review_157_159_20261228.json)
lists 17 required runtime consumers plus AlloMT's optional integration
and MolSysSketcher's guide. [OpenCASTp](https://git.uibcdf.org/MolI/opencastp/src/commit/078140c192286741a81726db97151a5cad779c09/tests/test_molecular_preparation.py#L212)
uses a MolSysMT exception indirectly. Keep its dependency classification.
The SMonitor guide hash is unchanged from `dd332330`. The command
`python devtools/scripts/python_distribution_status.py --publisher-kind shared-noarch`
listed nine publishers. No publisher input change was identified.

Across the other 25 member revisions, `git grep -n -I -i -E` found no
`preview_filtered|compare_attempt_guidance|smonitor[.]guidance|from smonitor import guidance|smonitor[.]attempt-guidance`
in tracked Python, TypeScript or TSX files. This lexical check cannot
exclude dynamic access. Keep the default preview when a return value
is needed. Omit the new options on earlier versions. Report retry
evidence separately from any comparison of guidance.

## Why

ArgDigest enables logging capture while keeping native warnings.
Explicit profiles can change its effective level. Clients needing a fixed
level should set it. Recorda needs bounded call metadata with the
original exception intact. Redirection of warning text into a journal
would change that boundary.

## What is measured and what is assumed

Use fresh processes, put the recorded source directories first and
exclude conflicting editable import finders. For the profile checks,
use [ArgDigest 0.18.0](argdigest_018_source_notice.md), DepDigest 0.15.2,
PyUnitWizard `0b63c42` and Ackredit `a95a95b`. Clear `SMONITOR_PROFILE`
and `SMONITOR_LEVEL`. In the ArgDigest tree run

```bash
python -B -m pytest --receptor=llm -q -p no:cacheprovider \
  tests/test_health_check.py tests/test_smonitor_contracts.py tests/test_compatibility_matrix.py
```

All 33 passed on each source below. To exercise the difference directly,
use `smonitor.configure(config_path=Path(argdigest.__file__).resolve().parent,
profile=profile, handlers=[sink], **overrides)` with a fresh
`smonitor.handlers.MemoryHandler`, logging capture enabled and warning
capture off. Under `user`, emit one `warnings.warn` with the filter set
to `always` and one logger warning. Then select `dev`, first without an
override and then with `level="ERROR"`. All five `run_health_check()`
entries passed on each source.

| SMonitor source | Native warning on stderr | Warning in sink | Log in sink | user / dev / explicit |
| --- | ---: | ---: | ---: | --- |
| 0.23.0 tag | 0 | 1 | 1 | WARNING / WARNING / ERROR |
| `0f3f888` | 1 | 0 | 1 | WARNING / INFO / ERROR |
| `0d1744d` | 1 | 0 | 1 | WARNING / INFO / ERROR |
| `2688d69` | 1 | 0 | 1 | WARNING / INFO / ERROR |

### Joint checks

For each of `0d1744d` and `2688d69` use the same ArgDigest tag and
PyUnitWizard revision with DepDigest `00703b0`. The four checkouts
were clean. Use `python -B -m pytest --receptor=llm -q -p no:cacheprovider`
from the named tree. Add `--noconftest -o addopts=` for the four
isolated consumer selections below. Counts are per SMonitor revision.

| Tree | Selection | Passed |
| --- | --- | ---: |
| ArgDigest | [call, rule, CLI and config checks](argdigest_018_source_notice.md#what-is-measured-and-what-is-assumed) | 59 |
| ArgDigest | `devtools/tests/receive_smonitor_nested_signals.py` | 28 |
| PyUnitWizard | `tests/e2e/test_collective_error_path.py` | 1 |
| PeptideMT | `tests/test_w2_macrel.py::test_diagnostic_bundle_export_has_the_emitted_consumer_identity` | 1 |
| MolSysSketcher | `devtools/tests/test_rdkit_diagnostics.py::test_same_process_support_bundle_contains_triage` | 1 |
| Recorda `9001753` | `tests/test_call_observations.py::test_only_scoped_delivered_catalog_metadata_is_retained` | 2 |

From DepDigest, `python -B devtools/integration_probe.py --case contracts --workspace "$workspace" --output "$receipt"`
preserved two simulated `DEP-ERR-MISS-001` incidents, the dimensional
diagnostic and one successful Pint body call on each revision.

Recorda's existing adapter retained only the expected source, code and
level, excluded private text and propagated the identical exception on
failure. Both journals were temporary. The [provider's five additional controls](https://git.uibcdf.org/MolI/recorda/issues/27#issuecomment-20560)
used the optional observer on `0f3f888`. Only the existing adapter was
exercised here.

The provider reported [1,212 passes and a Sentinel pilot](https://git.uibcdf.org/MolI/smonitor/issues/51#issuecomment-21004)
on `0d1744d`. Its [2688d69 report](https://git.uibcdf.org/MolI/MolSysSuite/issues/159#issuecomment-21253)
records 1,268 passes with zero skips, an isolated wheel and independent
numerical agreement for 32 contact maps. A different maintainer still
needs to repeat the Sentinel check.

## Alternatives and refuted paths

Requiring the optional observer would remove the current fallback on
older releases. Allow Recorda to evaluate feature detection. No required
consumer edit follows from these checks.

## Scope and exclusions

The suite reviewed source behavior and delivered owner feedback under
the [cross-component policy](../cross_component_feedback.md). Independent
Sentinel replay, full consumer suites, actual package installations and
[provenance adoption](https://git.uibcdf.org/MolI/MolSysSuite/issues/139)
remain separate.

## Acceptance criteria

Both receiving records are linked, the profile difference is reproducible,
the adapter checks cover success and failure, and each follow-up has
an owner. No guide, package, pin or shared environment change is required.

## Local implementation issues

[ArgDigest #42](https://git.uibcdf.org/MolI/argdigest/issues/42#issuecomment-20328)
owns any profile decision. [Recorda #27](https://git.uibcdf.org/MolI/recorda/issues/27)
owns the optional adapter. [SMonitor #51](https://git.uibcdf.org/MolI/smonitor/issues/51)
owns final provider qualification and independent replay.

## Dependencies and risks

Callers using transformed fields should compare against a fresh baseline.
Handler entries need instances. Keep names in routes. The controls above
leave application-specific policies to the owners.

## Provenance

28 December 2026, Ixtlilton, Linux x86_64, `MolI_dev@3.14`, Python
3.14.10, NumPy 2.5.5, pytest 9.2.0 and pytest-receptor 1.2.3+6.g4687c72.
The receipt separates the initial main snapshot from the later private
source. Checks ran serially on one CPU with native thread limits and
private scratch. No protected allocation or peak measurement.
