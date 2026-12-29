---
summary: Check DepDigest audit, installation hints and client isolation across 18 candidate consumers.
issue: https://git.uibcdf.org/MolI/MolSysSuite/issues/152
status: partial
opened: 2026-12-27
closed:
verification: measured
area: [governance, compatibility, dependencies]
guard:
normative: devguide/cross_component_feedback.md
blocked_by: [https://git.uibcdf.org/MolI/elastnetmt/issues/18, https://git.uibcdf.org/MolI/landscapemt/issues/5, https://git.uibcdf.org/MolI/metabasis/issues/3, https://git.uibcdf.org/MolI/topomt/issues/51]
supersedes: []
---

# DepDigest compatibility at consumer boundaries

On 27 December 2026 the [first](https://git.uibcdf.org/MolI/MolSysSuite/issues/152#issuecomment-18352)
and [second](https://git.uibcdf.org/MolI/MolSysSuite/issues/152#issuecomment-18825)
provider handoffs prompted a source comparison against tag 0.15.2. Keep
the published baseline and current requirements while the three installation
fixes and owner checks below remain open. The [0.16.0 source notice](../archive/depdigest_016_source_notice.md)
confirms the package tree at `321022d`. The [ArgDigest comparison](../archive/argdigest_depdigest_evidence.md)
adds focused consumer results on the internal tag. [AlloMT #59](https://git.uibcdf.org/MolI/allomt/issues/59)
later added a direct optional DepDigest check. The [AlloMT review](../archive/allomt_optional_integrations.md)
records that integration and checks it against both DepDigest source tags.

## Which consumers need review

The [source inventory](../rollouts/depdigest_compatibility_152_20261227.json)
pins the provider and 25 other members. The [dependency graph](../component_dependencies.md)
names 16 runtime consumers. Thirteen also belong to the 15 registered
[guide routes](../rollouts/depdigest_isolation_150_20261227.json).

- [LandscapeMT](https://git.uibcdf.org/MolI/landscapemt/issues/5#issuecomment-18897),
  [MembraneMT](https://git.uibcdf.org/MolI/membranemt/issues/1#issuecomment-18893)
  and [ViableMT](https://git.uibcdf.org/MolI/viablemt/issues/1#issuecomment-18895)
  received runtime notices outside the guide distribution. MembraneMT
  probes `ackredit` directly. ViableMT's seven entries agreed across sources.
- AlloMT and MolSysSketcher receive the guide without a declared Python
  runtime edge. The original scan found three desktop and adapter inventories
  in MolSysSketcher and preceded AlloMT's deferred `is_installed` import.

The search covered Python imports, registry constructors and bases, and
literal `dep_digest` conditions outside tests, docs, examples, benchmarks
and devguide. None of the 35 MolSysMT or seven TopoMT conditional functions
had positional-only parameters. Only MolSysMT directly subclassed
`DeclaredRegistry`. No direct `LazyRegistry` call or base was found.
Aliases, generated callers and external scripts can escape these checks.

## What changed in the audit

From each recorded repository root, use the directory containing each
`_depdigest.py` as `root` and join its sorted soft Python import names
with commas as `names`. The inventory records all 104 selectors in 17
scopes, including repeated names. Use the matching source on `PYTHONPATH`.

```bash
python -B -m depdigest audit --src-root "$root" --soft-deps "$names" --json
```

The comparison called `depdigest.cli.main` with these arguments. Completed
scans retained the four JSON fields and exit 0 or 1. An absent root returned
an empty success on 0.15.2 and exit 2 with no JSON on both development
sources, even with `--allow-violations`. Handle incomplete scans before
parsing output. A search for the audit command, `--soft-deps`, CLI and AST
imports in Python, shell, build, configuration and JS/TS files found only
a [historical BindingMT control](https://git.uibcdf.org/MolI/bindingmt/src/commit/de4d6cd751b24158930fdc6e73f2ca3a523bb98a/devguide/validation/data/depdigest47_receiving_2026-11-04/control.py).

| Audit | 0.15.2 | 4536f5b | 321022d |
| --- | ---: | ---: | ---: |
| PyUnitWizard, 14 literal names | 9 | 11 | 11 |
| PyUnitWizard, six documented roots | 11 | 11 | 11 |
| Either selection with the six owner exceptions | 0 | 0 | 0 |
| MolSysMT, raw / scoped | 5 / 0 | 5 / 0 | 5 / 0 |
| BindingMT viewer add-on, raw / scoped | 1 / 0 | 1 / 0 | 1 / 0 |

Only PyUnitWizard gained raw findings. The imports at
`forms/api_openmm_unit.py:7` and `forms/api_astropy_unit.py:12` are already
inside the [six exact file exceptions](https://git.uibcdf.org/MolI/pyunitwizard/src/commit/e26492d6eace02d64307b99e214d533be41fffe6/docs/content/developer/implementation-patterns.md#optional-import-audit-boundary)
reviewed in [PyUnitWizard #34](https://git.uibcdf.org/MolI/pyunitwizard/issues/34).
Expanding every dotted key to its import root also gave zero scoped
findings. Keep the existing exceptions. For MolSysMT the comparison used
`--exempt-file molsysmt/_depdigest.py` and separate `--exempt-dir` values
under `molsysmt` for `data/_make`, `docs/generate_static_views`, `attic` and
`tests`. Its own `python -B devtools/scripts/validate_dependencies.py`
passed. The add-on check used only `molsysviewer_bindingmt/panels/_base.py`
as a file exception. Other raw counts stayed unchanged and remain visible
in the inventory. These comparisons grant no new exemptions.

## Installation advice and owner fixes

For 19 mappings in 16 repositories, compare `get_info` in dictionary, JSON
and table formats with all probes present and all absent. Read literal
`LIBRARIES` assignments with `ast.literal_eval`. For Metabasis evaluate the
reviewed standalone mapping comprehension with `runpy.run_path`. Register
each mapping with `temporary_package_config("fixture", DepConfig(libraries=mapping))`.
Patch `depdigest.core.checker._is_available` on the first two sources and
`_is_discoverable` on 321022d. Check every installed flag and JSON round trip.

Of 184 entries, only five Metabasis entries changed their output. Omitting
`pypi` inferred a pip name on 0.15.2 and suppressed that route on the later
sources. A separate defect affected **13 Conda commands on all three
sources**. The mappings used the function argument `conda_channel` where
`LIBRARIES` expects `channel`. Four other entries happened to match the
default channel.

| Owner finding | Proposed correction |
| --- | --- |
| [ElastNetMT #18](https://git.uibcdf.org/MolI/elastnetmt/issues/18) | [PR #19](https://git.uibcdf.org/MolI/elastnetmt/pulls/19) restores UIBCDF for Ackredit and Bioconda for Cooler. A second commit corrects three more entries. |
| [LandscapeMT #5](https://git.uibcdf.org/MolI/landscapemt/issues/5) | [PR #6](https://git.uibcdf.org/MolI/landscapemt/pulls/6) restores six UIBCDF routes. |
| [Metabasis #3](https://git.uibcdf.org/MolI/metabasis/issues/3) | [PR #4](https://git.uibcdf.org/MolI/metabasis/pulls/4) restores five UIBCDF routes and sets `pypi` to `None` for those imports. |

Each regression failed on the original mapping with 0.15.2 and 4536f5b.
All nine runs against the corrected mappings passed across the three
sources. The six format and availability combinations agreed after each
fix. No suggested install command ran. For the Python checks only, the
unbuilt LandscapeMT extension exposed an empty integrator tuple and the
Metabasis stub rejected any `CountGraph` construction. The later source-tag
checks below repeat the regressions with both compiled extensions.

## Client isolation and registry behavior

In fresh Python 3.14 processes, compare root log handlers and
`warnings.showwarning` across import. Wrap a function with a side effect
in a deferred annotation and a nonmatching `when` condition. Both earlier
sources changed the hooks and evaluated the annotation once. At 321022d
the hooks stayed intact and the annotation remained deferred.

For the seven dotted declarations in MolSysMT and PyUnitWizard, put
temporary packages first on the import path with a marker in each parent
initializer and empty child modules. Without mocked availability, all
seven entries were visible. On the earlier sources `get_info` initialized
all four parents. On 321022d it initialized none. Following with explicit
`check_dependency` calls initialized all four. Dynamic search paths and
real engine execution still need owner checks.

For MolSysMT at `0df47e27`, use its form manifests and force
`depdigest.core.registry.import_module` to raise the same controlled
`ImportError` for `molsysmt.form.file_pdb_gz`. Two calls to
`catalogue.module_of("file:pdb.gz")` made one load attempt. Each preserved
`MolecularSystemVerificationError → KeyError → ImportError` and the original
cause object. An absent name returned `None`. A retry with a stand-in module
loaded once and subsequent lookup reused it. A weak reference to the first
caller's local marker survived garbage collection only on 0.15.2. Both
development sources detached the traceback and retained a location note.
[MolSysSuite #12](https://git.uibcdf.org/MolI/MolSysSuite/issues/12) tracks
the remaining conversion and owner acceptance criteria separately.

## Checks against the two source tags

On 27 December, we compared DepDigest 0.15.2 and 0.16.0 using the
[recorded sources, selectors and hashes](../rollouts/depdigest_receiving_152_20261227.json).
The [earlier channel review](receive_current_public_channel_guidance.md)
identified three more ElastNetMT entries. At `990397f` PyUnitWizard,
MolSysMT and Lindelint still suggested pip and conda-forge. The new tests
failed for precisely those names on both tags. [a5ff55c](https://git.uibcdf.org/MolI/elastnetmt/commit/a5ff55c43048efef42cf4886a7be424974e3809d)
uses the routes from `python -B devtools/scripts/package_channels.py MEMBER`
and preserves each dependency type. MembraneMT's two routes stay disabled.

| Proposal and evidence | Entries compared | Conda commands corrected | Tests passed per tag |
| --- | ---: | ---: | ---: |
| [ElastNetMT #19](https://git.uibcdf.org/MolI/elastnetmt/pulls/19#issuecomment-20031) | 17 | 5 | 5 |
| [LandscapeMT #6](https://git.uibcdf.org/MolI/landscapemt/pulls/6#issuecomment-20034) | 10 | 6 | 6 |
| [Metabasis #4](https://git.uibcdf.org/MolI/metabasis/pulls/4#issuecomment-20037) | 9 | 5 | 3 |

The original 13 channel corrections and the three additional ones change
16 Conda commands. The proposals remove eight pip suggestions on 0.15.2
and three on 0.16.0. The latter already omits the five inferred Metabasis
names. The 36 corrected entries agree across tags and all three formats.
No install command was executed.

We built each Rust extension once with its locked sources during the
[reserved turn](https://git.uibcdf.org/MolI/MolI-Infraestructura/issues/1#issuecomment-19929).
Both proposals preserve their base Rust trees. The same binary per owner
reproduced the wrong channel on each base and passed the proposed tests.
The [five systemd units](https://git.uibcdf.org/MolI/MolI-Infraestructura/issues/1#issuecomment-19985)
exited successfully. The highest reported memory peak was 338.6 MiB.
The remaining focused checks ran serially outside that turn.

Use fresh processes with the consumer and selected providers first on
`PYTHONPATH`. Check their imported paths. Shared distribution metadata
reported `0.15.2+7.g60179c1` for both DepDigest source trees.
The tests used Python 3.14.10 in `MolI_dev@3.14` on Ixtlilton, Linux x86-64.

### Application policy and guarded calls

- For each proposal and tag, configure SMonitor with a memory handler
  before importing the client. Run once with `capture_logging` and
  `capture_warnings` both enabled and once with both disabled. In all 12
  processes, root handlers, log level and `warnings.showwarning` survived
  import and dependency queries. Calling `check_dependency` with an absent
  name emitted one `DEP-ERR-MISS-001` with the supplied caller. With CuPy
  absent, ElastNetMT's `diagonalize_gpu` raised ImportError and identified
  itself in the event. No GPU operation ran.
- PyUnitWizard's five dependency tests passed per tag. In a fresh process,
  `get_info("pyunitwizard", format="dict")` found `openmm.unit` on both.
  Only 0.15.2 imported OpenMM during that query. Loading Pint and OpenMM
  explicitly checked both backends. Converting one meter to centimeters
  through OpenMM returned 100 on each tag.
- Three MolSysMT registry tests passed per tag. They cover replacement,
  failure with the original cause followed by explicit retry and successful
  conversion, and four concurrent reads of the same gzip fixture. Mutating
  one result left the others independent. The 26 selected DepDigest 0.16.0
  cases also passed, including concurrent first reads and capture policy.
  The [28 December MolSysMT follow-up](../archive/coordinate_depdigest_declared_registry_adoption.md#independent-source-checks-on-28-december-2026)
  expanded the selection from three to eleven cases and included the
  0.15.1 minimum. It adds selective loading, comparison with the legacy
  loader and refusal to run an unavailable engine. Application capture and
  initialization across threads still need owner review.

The static review selected 6,785 Python paths in 18 consumer revisions.
We inspected syntax matching registry names, capture settings and thread
operations. The only direct registry call or base using the provider class
names was MolSysMT's `DeclaredRegistry` subclass. Four logging helpers
called `logging.captureWarnings`. No direct thread or executor construction
was found under `molsysmt/form`. This search cannot exclude aliases,
indirect waits or application-specific configuration. The owner reviews
remain open for those cases.

## TopoMT dependency tests on 28 December

The [full guide check](depdigest_tracing_guide.md#pre-pr-checks-on-28-december)
exposed a use of a private DepDigest name in tests. Searching tracked
Python files in all 24 Python members found one consumer, TopoMT. The
[manual receipt](../rollouts/digest_guides_150_151_20261228.json) records
the import pattern and eleven test selectors under
`manual_validation.focused_topomt`. Dynamic references can escape this search.

On [main b7e94a3](https://git.uibcdf.org/MolI/topomt/commit/b7e94a305233c71f34038b4f5fc4d733f2d53cf0),
50 cases tried to patch a name in `depdigest.core.decorator` that
0.16.0 resolves in `core.checker`. Fixing the lookup alone still left
25 pyCASTA failures with each tag. The test double intercepted the
optional Ackredit check before argument admission. Those 25 also failed
on unmodified main with 0.15.2.

The [test-only branch](https://git.uibcdf.org/MolI/topomt/commit/b2c8a2ff726076cfa7bad346fab907700a3c0272)
patches the active lookup and forwards the attribution check to the
original function. The [owner receipt](https://git.uibcdf.org/MolI/topomt/issues/51#issuecomment-20743)
lists the command, both source tags and controls. On Linux x86_64,
Python 3.14.10, all 52 focused cases passed with each tag. The same
five complete files passed 141 cases with 13 AlphaSpace2 skips per tag.
The two selections overlap. Four existing mypy findings remained.
TopoMT owns review of this test change and full-suite validation.

## OpenFF installation hints in MolSysMT

The [MolI environment review](https://git.uibcdf.org/MolI/MolI/issues/103#issuecomment-20934)
observed three failures at DepDigest `321022d`. The package tree matches
the internal 0.16.0 tag. The [MolSysMT test](https://git.uibcdf.org/MolI/molsysmt/src/commit/1e838a157f6e836517a00f7f5cd8987281cd4eb1/tests/test_openff_dependency_contract.py#L72-L105)
also matches the file at the earlier `942c8483`. We repeated the affected
cases on 28 December with both tags.

| Check | 0.15.2 | 0.16.0 |
| --- | ---: | ---: |
| Existing simulated absence of OpenFF Interchange, Toolkit and Units | 3 passed | 3 failed |
| Ackredit, MolSysViewer, PyTraj and the Interchange guard | 4 passed | 4 passed |
| Independent absence control using the original checker | 3 passed | 3 passed |

The test substitutes a one-argument callable for `checker.is_installed`.
When `get_info` inspects a dotted name, [the newer checker](https://git.uibcdf.org/MolI/depdigest/src/commit/3bb2364aac8fb3eae7cd369cd7b32d8042925a7f/depdigest/core/checker.py#L24-L27)
passes `_metadata_only=True`. The callable raises `TypeError` before the
installation assertions. For the independent control, use a fresh process
per tag, set `sys.modules[capability] = None` for each dotted name, clear
`is_installed`'s cache and leave the provider functions intact. Use the
actual `LIBRARIES` entry in a temporary package configuration. Check
`get_info`, then invoke the decorated probe whose body must never run.

Both tags reported each capability absent and raised `ImportError` with
only the expected conda-forge command for `openff-interchange-base`,
`openff-toolkit-base` or `openff-units`. This isolates a test compatibility
problem. The controls simulate absence and make no installation claim.
[MolSysMT #49](https://git.uibcdf.org/MolI/molsysmt/issues/49) retains the
owner decision. Preserve the lookup, guarded call and Conda-only assertions
when reviewing the fixture with both tags.

Use the [pinned sources](../rollouts/integration_review_20261228.json)
under `main` for MolSysMT, Ackredit, ArgDigest, SMonitor and PyUnitWizard.
Put the exports and one DepDigest source at a time on `PYTHONPATH`,
[0.15.2](https://git.uibcdf.org/MolI/depdigest/commit/028f8dd8fdcdbaae4d52897deabb690383379195)
or [0.16.0](https://git.uibcdf.org/MolI/depdigest/commit/3bb2364aac8fb3eae7cd369cd7b32d8042925a7f).
Disable the six corresponding editable finders in the test process.
An additional run with a temporary pytest plugin verified the loaded
module paths against the exports at setup and reproduced the same results.
The existing MolSysMT development extension was copied
privately with SHA-256 `baf0ea84c0e5bfd9974f9edac54e307962b8772d3ea42e3f3e37270422c096ce`.
Its build revision is unknown. We ran the two commands from the MolSysMT
export on Ixtlilton, Linux x86_64, Python 3.14.10, pytest 9.2.0,
`MolI_dev@3.14`. Source checks used lowered priority, one CPU and native
thread limits without a protected allocation or measured peak.

```bash
python -B -m pytest --receptor=llm --noconftest -p no:cacheprovider -q \
  tests/test_openff_dependency_contract.py::test_absent_openff_provider_reports_its_supported_conda_route
python -B -m pytest --receptor=llm --noconftest -p no:cacheprovider -q \
  tests/test_dependencies_architecture.py::test_missing_suite_provider_offers_only_its_uibcdf_conda_route \
  tests/form/pytraj_Trajectory/test_runtime_provider_contract.py::test_absent_pytraj_reports_the_bundle_route_without_importing_the_engine \
  tests/test_openff_dependency_contract.py::test_interchange_transfer_checks_its_optional_provider_before_reading
```

## Provenance and remaining work

Ixtlilton, Linux x86-64, `MolI_dev@3.14`, Python 3.14.10. Use fresh
interpreters with the pinned provider and SMonitor `dd332330` ahead of
installed packages. The [inventory](../rollouts/depdigest_compatibility_152_20261227.json)
lists commands, dependency versions, revisions and test selectors.
The 321022d provider selection passed 129 tests, including capture policy
and concurrent reads. In PyUnitWizard, four backend tests initially
failed on each of the first two sources because unyt, Astropy, Physipy and
Quantities were missing. Adding eight wheels on a temporary import path
gave 12 passes on each of the three sources. The shared environment stayed
unchanged.

The original three-source comparison ran serially with native thread
limits and no measured peak or systemd containment. The later controlled
builds cover only the two named extensions. These results establish source
behavior. Full suites require a confirmed [site turn](https://git.uibcdf.org/MolI/MolI-Infraestructura/src/commit/61bdb94c086f46812f9ffe0a0efd64fee3059f27/operations/ixtlilton-local-ci.md#interim-manual-work-on-ixtlilton).

- [x] Compare the three sources and notify all 18 candidates using the
  [cross-component protocol](../cross_component_feedback.md).
- [x] Repeat the three regressions against both tags, verify the two
  native extensions and return results to the three owner PRs.
- [ ] Record each owner's decision and verify the accepted changes on
  their respective main branches. All three proposals were open at 23:51 CDMX.
- [ ] Record the TopoMT decision on dependency test compatibility.
- [ ] Record MolSysMT's decision and repeat the three OpenFF cases against
  both source tags after the owner review.
- [ ] Obtain owner results or explicit deferrals for application capture,
  guarded engine paths and initializer dependencies across threads.
  Reconcile those results with the candidate identity before closing
  [#152](https://git.uibcdf.org/MolI/MolSysSuite/issues/152). Guide reception,
  installed packages and scientific acceptance have separate owners.
