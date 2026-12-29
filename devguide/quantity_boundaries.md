# Quantity boundaries and unit authority

MolSysSuite coordinates uibcdf/molsyssuite#46 and uibcdf/molsyssuite#18.
PyUnitWizard owns quantity interchange design under uibcdf/pyunitwizard#83 and
its `QuantityRecord` implementation under uibcdf/pyunitwizard#82. Components own
scientific schemas and migrations.

## Minimum PyUnitWizard version

**Every MolSysSuite client using PyUnitWizard must load `pyunitwizard>=0.29.7`.**
This minimum applies to direct calls, calls through another component,
and optional features, adapters, notebooks and tools when they use the
provider. A feature that never uses PyUnitWizard needs no new dependency.

Check the import in the same interpreter or notebook kernel as the client.

```python
import pyunitwizard as puw

print(puw.__version__, puw.__file__)
```

If the version is older or unknown, pause the affected work until the
environment is verified. For an editable install, also check the checkout
behind the printed path. Its generated version and installed metadata
can lag behind Git. Check the source revision, refresh the **private**
environment as needed and restart the interpreter before checking again.

The [0.29.7 source tag](https://github.com/uibcdf/pyunitwizard/tree/0.29.7)
points to `9438a918b25ea453e5ccfd63a9b161aa2bf9f1c7`. On 29 December 2026
the highest version listed under the `uibcdf` Conda main label was 0.29.5.
Use a verified source checkout in an isolated environment or wait for
a qualifying package. A successful solve with older requirements does
not establish this minimum.

The [scale regression](archive/receive_pyunitwizard_0_29_7.md#scale-and-registry-controls)
turned 2 nm into 2 m when a client passed separate values and units to
the optional `quantities` backend. For potentially affected results,
compare the original value and unit with the stored measurement before
reuse. Upgrading cannot repair saved values. Avoid applying a blanket
scale factor. The minimum applies even when a different backend is selected.

Owners should communicate the minimum to users now and track verified
adoption in [the consumer review](pending_proposals/pyunitwizard_unit_boundaries.md#client-minimum).
Align manifests, recipes and environments when the installation route
can supply the required version. Preserve optional dependencies and check
the actual consumer boundary at the minimum.

### Check a client environment

From a MolSysSuite checkout, run the [client check](../devtools/scripts/pyunitwizard_clients.py)
with the Python executable used by the application. Use the second form
for the production candidate.

```bash
python -B devtools/scripts/pyunitwizard_clients.py runtime
python -I -B devtools/scripts/pyunitwizard_clients.py runtime --production
```

For a running notebook, inspect the kernel itself. A new process can miss a
cached import. Set `suite` to the trusted MolSysSuite checkout.

```python
import runpy
from pathlib import Path

suite = Path("/path/to/MolSysSuite")
check = runpy.run_path(str(suite / "devtools/scripts/pyunitwizard_clients.py"))
report = check["runtime_report"]()
print(report)
if report["errors"]:
    raise RuntimeError("Check the PyUnitWizard installation before continuing")
```

The check reads the minimum from [suite.toml](../suite.toml). It requires
Python 3.11 or later and `packaging`. It compares the loaded module's version
and resolved file with the distribution selected by that interpreter.
For a local editable installation it also checks the recorded directory,
Git commit and version derived by `versioningit` without writing a version file.
Use trusted checkouts with Git, local tags and the project's versioning tools.
Production also requires a non-editable package under the current Python
prefix. Exactly one Conda record must match its version, list the imported
file and identify a main-channel `uibcdf` build for `noarch` or `linux-64`.
This local check cannot authenticate the archive or prove availability.

The JSON report includes local paths. Remove private paths before sharing it.
Exit 1 means a check failed or the evidence was insufficient. Exit 0 applies
only to the inspected import. Check the client's operation and units separately.

### Track declarations by component

```bash
python -B devtools/scripts/pyunitwizard_clients.py manifests "$workspace"
```

Use the parent directory of the registered member checkouts or exported
manifests. This offline operation reads the working files. Record each
revision and any local edits alongside the result.
The JSON includes the manifest SHA-256, each required or extra declaration,
and any additional use identified in the [notice inventory](rollouts/pyunitwizard_minimum_160_20261229.md).
The command imports no member and never installs packages.

| State | Interpretation |
| --- | --- |
| `covered` | All inspected numeric release ranges meet the minimum. Each extra retains the base requirements. |
| `allows-older` | At least one range permits an older release. |
| `incompatible` | A range excludes every release at or above the minimum. |
| `review` | Missing, invalid, conditional or unsupported evidence, or a mismatch with the registered dependency graph. |
| `not-declared`, `outside-python-profile`, `manifest-exception` | No direct declaration to assess in this scope. Check any `other_use` when running that feature. |

`needs_attention` lists components with `allows-older`, `incompatible` or
`review`. A nonempty list gives exit 1. A clean report gives exit 0 for
declarations alone. Record actual imports in the relevant client issues,
including for indirect and optional paths. The report cannot discover all
dynamic imports or establish which solver result a user received.

## Applicability

Apply this contract to new or changed boundaries that persist physical quantities
or pass them to another component, backend, file, message or frontend. Unitless
utilities record non-applicability. Existing routes are reviewed in the
[adoption inventory](rollouts/quantity_boundaries.md); guide distribution is not
proof of runtime adoption.

## Boundary contract and evidence

- Preserve the physical value and its unit. Use the provider-owned record/codec
  route for general quantity interchange; do not invent another quantity format,
  backend registry, identity passport or value-certification cache. Provider
  format/API choices remain in uibcdf/pyunitwizard#83.
- A fixed-unit numerical protocol may extract a magnitude with explicit
  `get_value(..., to_unit=...)` when its receiving contract declares that unit.
  Never strip a standardized quantity and assume the current session unit is
  the receiver's unit. Do not apply a blanket ban to legitimate unitless values.
- Readers validate their expected field, unit and dimensionality and reject
  missing/inconsistent unit metadata rather than silently guessing a unit.
  Components retain ownership of versioned schema and legacy migration rules.
- Every applicable boundary has a component-owned regression under a non-default
  session policy, such as angstrom and nanosecond, proving physical invariance.
  Cover persistence in a fresh reader, reused quantities, shapes/dtypes and the
  relevant missing/invalid-unit path. Fixed-unit wire routes test the explicit
  target unit. Guards must exercise the actual boundary rather than only a mock.
- New or changed public outputs state whether they are fixed-unit,
  policy-following, backend-preserving or unitless. A fixed-unit output converts
  explicitly; a policy-following output documents that authority.

These are focused compatibility checks for relevant CI/release claims, not a
requirement to run full scientific suites before each internal direct push.
Scientific regressions and repairs remain with component teams.

## Session authority

Precedence is explicit operation parameter, local context, application policy,
then factory default. A member needing the suite baseline initializes it only
when `has_active_policy()` is false. Importing or lazily activating a sibling
must not replace an application choice. All current four scientific bridges use
the shared MolSysMT baseline; PyUnitWizard owns the generic mechanism.

The accepted context mechanism serializes writers in one process. It is not
thread/async-local: unrelated readers can observe a temporary policy. Do not
claim stronger isolation. Fast tracks name exact converters and are registered
idempotently with deterministic conflict diagnostics.

## Provisional provider API and exceptions

The inspected canonical `PYUNITWIZARD_GUIDE.md` documents the `record` form,
`QuantityRecord` and `QuantityRecordBundle`, with the API provisional until its
provider promotion gate. Refer to the
[owning implementation issue](https://github.com/uibcdf/pyunitwizard/issues/82)
and synchronized guide; do not promise unsupported API names or promote a draft
schema into a suite format. Adoption verifies the provider floor and dependency
closure for every claimed Python minor. Editable-source tests are not public
installation evidence.

A route needing an existing fixed schema or pending provider capability records
a reviewed member-owned exception naming the rule, reason, owner and issue,
interim unit-preserving controls, expiry and removal condition. This uses the
[ecosystem exception mechanism](python_ecosystem_policy.md#member-review-and-evidence).
An exception must preserve unit integrity; provisional API status is not permission
to send ambiguous bare numbers. Synchronize guides through the registered script.
