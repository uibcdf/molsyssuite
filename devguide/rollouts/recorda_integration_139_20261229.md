# Recorda guide integration and source checks

On 29 December 2026 [MolSysSuite #139](https://git.uibcdf.org/MolI/MolSysSuite/issues/139)
verified the common guide on three default branches. The other 23 changes
still need integration. See the [member revisions and review links](recorda_integration_139_20261229.json)
and the [operation inventory](../recorda_reviews.toml) for the separate
question of what each member can actually record.

## Which guide reached main?

The Forgejo observations from 17:05:25 to 17:05:35 CDMX cover all 26 main
revisions, the [delivered reviews](recorda_delivery_139_20261229.json)
and their owner issues. The check verified file sizes and Git blob IDs
and confirmed missing files against complete root trees. All 26 review
heads still matched the delivered commits. The 22 open PRs were marked
mergeable at observation. This is a snapshot of the named reviews.

| Guide on main | Members | Evidence |
| --- | ---: | --- |
| Current | 3 | [Ackredit #111](https://git.uibcdf.org/MolI/ackredit/pulls/111) and [MolSysMT #820](https://git.uibcdf.org/MolI/molsysmt/pulls/820) merged. [MolSysViewer #432](https://git.uibcdf.org/MolI/molsysviewer/pulls/432#issuecomment-21841) closed after a local merge. |
| Previous | 21 | 20 open PRs and the [TopoMT branch](https://git.uibcdf.org/MolI/topomt/commit/4550e599d7b70d303427fb5a2b36e34cd073c3e2). |
| Missing | 2 | The admission PRs for [T-Ruxy](https://git.uibcdf.org/MolI/truxy/pulls/18) and [Metabasis](https://git.uibcdf.org/MolI/metabasis/pulls/2) also contain other changes. Review each full diff. |

For each merge, `git merge-base --is-ancestor "$merge" "$main"` succeeded,
the second parent was the delivered commit and only the guide changed
relative to the first parent. In particular, [the viewer merge](https://git.uibcdf.org/MolI/molsysviewer/commit/b39da2b0cef91465441e4081947230aa9fc0cf3d)
preserves the submitted head even though Forgejo reports the PR as closed.

For 20 pending changes, run `git merge-tree --write-tree "$main" "$head"`
in a disposable object store and check `git diff --name-only "$main" "$tree"`.
All changed only `MOLSYSSUITE_GUIDE.md`. For T-Ruxy, Metabasis and
ProteinMT, the Forgejo PR base and merge base both equalled the observed
main. Use the head bytes directly. Stage the actual and projected guide
files separately under each registered checkout name. Include the suite
source in both directories. Run in check mode on each directory.

```bash
python -B devtools/scripts/sync_vendored_guides.py "$workspace" --guide MOLSYSSUITE_GUIDE.md
```

The main check reported 23 differences and exited 1. The projected check
matched all 26 copies and exited 0. Neither run wrote a member checkout.
Recheck the new main revision after each integration.

## Contributor workflows

Four root `AGENTS.md` files linked a specific Recorda workflow in the
observed revisions. The snapshot stores those links as `workflow`.
This search covers root instructions only. A mention, guide delivery
or an open owner issue does not resolve the local review.

- [Ackredit](https://git.uibcdf.org/MolI/ackredit/src/commit/5dc8fc9d078def322f00493d12423d7d430b2532/devguide/recorda_review.md)
  confirmed the scoped exclusion. An observed call can earn credit and
  still fail. The caller owns the retry and acceptance decisions. Revisit
  if Ackredit starts selecting methods or accepting results. The owner
  [closed the review](https://git.uibcdf.org/MolI/ackredit/issues/2#issuecomment-22500)
  after the snapshot.
- [MolSysMT #817](https://git.uibcdf.org/MolI/molsysmt/issues/817#issuecomment-21868)
  closed with a [46-case owner review](https://git.uibcdf.org/MolI/molsysmt/src/commit/c868173cc702566e5a4cee8999a4d24d71e884bc/devguide/archive/resolved_proposals/recorda_owner_review.md)
  on earlier revisions. It covers conversion, extraction and preparation
  including assembly. Other families retain their own review triggers.
- [MolSysViewer](https://git.uibcdf.org/MolI/molsysviewer/src/commit/3afb806d20aafe2d4d34a43a691dae3a252b17de/devguide/recorda_provenance.md)
  reopened a saved distance of 0.109 nm. An empty selection succeeded
  in MolSysMT and failed to save in the viewer. The parent in the test
  belongs to the caller. Native viewer recording remains pending.
- [BindingMT #127](https://git.uibcdf.org/MolI/bindingmt/issues/127#issuecomment-21925)
  reports two provider reads under a caller operation and a later rejection
  of an incorrect map. This is owner evidence. Native BindingMT capture
  remains pending. The suite did not repeat the BindingMT run.

## Four incubating members

| Member | Decision and follow-up |
| --- | --- |
| [ModelMT](https://git.uibcdf.org/MolI/modelmt/issues/1) | Both [experimental](https://git.uibcdf.org/MolI/modelmt/src/commit/7f5329b850accf4e134165373ac9c9fbf0f35475/devguide/offline.md) and [Boltz](https://git.uibcdf.org/MolI/modelmt/src/commit/7f5329b850accf4e134165373ac9c9fbf0f35475/devguide/technologies.md) entry points delegate the offline read. Link the local review and repeat it when either route or the provider changes. Review assessment separately. |
| [T-Ruxy](https://git.uibcdf.org/MolI/truxy/issues/17) | Compare [triangulate](https://git.uibcdf.org/MolI/truxy/src/commit/e10fc89b18635f81235de04196469681db85ae2a/README.md) on the same valid points with and without weights. Expect the default profile to change from `minimal` to `regular` when adding weights. Check actual CPU execution with one thread and a rejected array layout. The consumer owns its atom map. |
| [Metabasis](https://git.uibcdf.org/MolI/metabasis/issues/1) | The [documented example](https://git.uibcdf.org/MolI/metabasis/src/commit/887cfe53baa06b8d127bdf4a4bbaeb79837ad20b/README.md) at `dt="2 ps"` has five frames and three transitions across two runs, including a self-transition. Compare independent and continued blocks. Only continuation may add a boundary edge. A `-1` gap must break it. |
| [ProteinMT](https://git.uibcdf.org/MolI/proteinmt/issues/1) | The [architecture](https://git.uibcdf.org/MolI/proteinmt/src/commit/0b56c8602e88171e16e6b5d0641393984a907cf4/devguide/architecture.md#recorda-and-supporting-tools) describes a design. Revisit at the first executable public result or independent provider choice. [Admission](component_admissions_20261227.md) is complete while the technical review remains deferred. |

Only ModelMT has executed evidence in this group here. The remaining
entries are review cases derived from their owners' documents.

## TopoMT collection

In a private copy combining [TopoMT main](https://git.uibcdf.org/MolI/topomt/commit/abde54be8bfbc04bc884831d3ff6b48c78669aaa)
with the guide branch, the following selection failed during collection
with an import mismatch and exit 2. Both JUnit errors arose from the same
module name.
With only the two package markers from [the owner's correction](https://git.uibcdf.org/MolI/topomt/commit/1e277e9da089eca36808b7f5f852c3e317f3a98f)
added, a fresh process collected four tests per directory and exited 0.

```bash
python -B -m pytest --receptor=llm -q -p no:cacheprovider --collect-only \
  tests/methods/mole/test_original_cli.py tests/methods/molovol/test_original_cli.py
```

Zero tests ran. [TopoMT #53](https://git.uibcdf.org/MolI/topomt/issues/53)
owns the correction. The full pre-PR suite remains due after integration.

## Reproducing the source checks

Ixtlilton, Linux x86_64, `MolI_dev@3.14`, CPython 3.14.10. The source
selection was frozen at 16:37 CDMX. Use these revisions with the
[suite probe](../../devtools/probes/recorda_delegation.py) in this revision.
Keep the temporary home, caches, working directories and journals private.
The tests use local fixtures. No predictor or external service is needed.

| Imported source | Git revision |
| --- | --- |
| MolSysMT and viewer add-on | `4f3575e85c03675841affa9882ddc79c0537708d` |
| MolSysViewer | `3afb806d20aafe2d4d34a43a691dae3a252b17de` |
| ModelMT | `7f5329b850accf4e134165373ac9c9fbf0f35475` |
| Recorda | `90017534c0d4019111f143f5b25c0301a901bb5a` |
| PyUnitWizard | `9438a918b25ea453e5ccfd63a9b161aa2bf9f1c7` |
| SMonitor | `46bd386844e4ea96e0186d9876a862ddfd1956d7` |
| ArgDigest | `6401c8dbf25f93af38cbf04cf4c528d3d7b97e8a` |
| DepDigest | `00703b03abf276d75d3a963073eba11af6e45b6d` |
| Ackredit | `cd4958408bb5e1d6c978034fbe79917c60a10443` |
| pytest-receptor | `894c3b65df7f4c9afcc1c720994c5e848da01c3c` |

Use clean source exports with generated version files from the matching
Git revisions where required. For PyUnitWizard, check out tag `0.29.7`, run
`python -B -m versioningit --write .` and prepare editable metadata with
`setuptools.build_meta.prepare_metadata_for_build_editable`. Place the
resulting `.dist-info` in the private source root. Check the commit,
Git-derived version, module and distribution version in each interpreter
using the [client check](../quantity_boundaries.md#check-a-client-environment).
All three version readings must agree for this replay.

An initial setup without the pytest-receptor export stopped before testing.
With the plugin present, the existing MolSysMT extension from the
[earlier check](recorda_receiving_139_20261229.md) gave 46 passes and an
import error in the XTC trajectory case. The binary with SHA-256
`baf0ea84c0e5bfd9974f9edac54e307962b8772d3ea42e3f3e37270422c096ce`
lacked `XtcFileReader`. The 4 ModelMT, 3 viewer and 3 initial suite cases
passed separately. This isolated a local binary mismatch. The later suite
probe also compares the result ID on an empty archive.

### Private extension and test commands

Set `sources` to the directory of lower-case source copies, `suite` to
this checkout and `scratch` to a private disk workspace. Use a prepared
offline Cargo cache. The MolSysMT `rust/` tree was
`b21027cfd2a2fd76a858b0dd2a73220b06565b16` with lockfile SHA-256
`9dcd71e4171834ca0471bbd0640842085eeef9c37103eb5d7a6342f03d1ed3cc`.

```bash
cd "$sources/molsysmt"
export CARGO_HOME="$scratch/cargo" CARGO_TARGET_DIR="$scratch/target"
export CARGO_BUILD_TARGET=x86_64-unknown-linux-gnu CARGO_NET_OFFLINE=true
export CARGO_INCREMENTAL=0 CARGO_PROFILE_DEV_DEBUG=0 PYO3_PYTHON="$(command -v python)"
cargo build --locked --offline -j 1 --manifest-path rust/Cargo.toml
cp "$CARGO_TARGET_DIR/$CARGO_BUILD_TARGET/debug/lib_rust.so" molsysmt/_rust.abi3.so

export MODELMT_MOLSYSMT="$sources/molsysmt"
export PYTHONPATH="$sources/modelmt/devguide/evidence:$sources/pyunitwizard:$sources/recorda/src:$sources/smonitor:$sources/depdigest:$sources/argdigest:$sources/ackredit:$sources/molsysmt:$sources/molsysviewer:$sources/modelmt:$sources/pytest-receptor"
python -B -P -m pytest --receptor=llm -q -p no:cacheprovider -o addopts= \
  tests/basic/test_recorda_call_provenance.py tests/build/test_preparation_recorda.py \
  tests/build/make_bioassembly/test_structure_selection.py
cd "$sources/modelmt"
python -B -P -m pytest --receptor=llm -q -p no:cacheprovider -o addopts= \
  tests/test_offline.py::test_recorda_delegation_preserves_the_failed_slot \
  devguide/evidence/test_reader_capture.py::test_recorda_capture_preserves_import \
  devguide/evidence/test_profiles.py::test_modelmt_receives_empty_archive
cd "$sources/molsysviewer"
python -B -P -m pytest --receptor=llm -q -p no:cacheprovider -o addopts= \
  tests/integration/test_recorda_receiving.py
cd "$suite"
python -B -P -m pytest --receptor=llm -q -p no:cacheprovider -o addopts= \
  devtools/probes/recorda_delegation.py
```

These are the equivalent pytest selections. The measured runs used
`pytest.main` in separate interpreters with JUnit output. The launcher
removed conflicting editable import hooks, verified PyUnitWizard before
pytest startup and checked resolved module paths under the requested
source roots at exit. This included the MolSysMT viewer add-on. Import
paths and revisions matter when version metadata lags behind the source.

## Results with the matching extension

**57 passed, zero skipped, zero errors and zero failures.** All four
interpreters loaded the same private `molsysmt/_rust.abi3.so`, SHA-256
`ec1984c527979985d3ac3c1dcf20ae8242949ae462fd9d9cf5a59d20439c0a1b`.
Each verified PyUnitWizard 0.29.7 and loaded Recorda from the listed
source reporting 0.3.3. ModelMT reported `0.1.0+unknown` and ArgDigest
reported `0.17.1+10.g39e10ff` despite its newer source. The file counts
below cover distinct resolved files from the selected imports per process.

| Service | Cases passed | Files checked | Wall time | CPU time | Peak memory |
| --- | ---: | ---: | ---: | ---: | ---: |
| Cargo and rustc 1.100.0 | — | — | 190.435 s | 188.812 s | 1.3 GiB |
| MolSysMT | 47 | 2,015 | 23.743 s | 22.624 s | 396 MiB |
| ModelMT | 4 | 1,368 | 6.576 s | 6.447 s | 199.3 MiB |
| MolSysViewer | 3 | 2,184 | 9.230 s | 9.102 s | 299.9 MiB |
| Suite probe | 3 | 1,368 | 9.875 s | 9.342 s | 198.3 MiB |

- The XTC case exercised the Rust reader. Two source intervals with
  three distinct structures produced four rows in the requested order
  `[4, 0, 1, 4]` for atoms `[3, 1]`. The coordinates matched the fixture
  in nm and reopening by operation ID preserved the view.
- Each ModelMT entry point called the reader once per valid request.
  A non-boolean request failed before reading. The reopened caller operation
  contained the reader and its descendants without unrelated reads. Two of
  four requested slots were valid. The others retained `invalid_ptm` and
  `missing_mmcif`. Suppressing payloads kept the identity and omitted the
  manifest path and digest. Excluding the profile left no operation ID.
  In a second fixture, a successful read retained four missing slots and
  zero candidates. The ordinary and recorded result IDs agreed.
- The viewer cases confirmed the saved distance, the rejection of an empty
  selection and the omission of the 1,441-index payload while preserving
  its count and the native selection.

Rust warned about deprecated `fetch_update` in
[`neighbors.rs`](https://git.uibcdf.org/MolI/molsysmt/src/commit/4f3575e85c03675841affa9882ddc79c0537708d/rust/src/neighbors.rs#L165).
Preloading PyUnitWizard caused one SMonitor assertion rewriting warning
per process. Five MolSysMT warnings described dropped structural attributes
in the preparation examples.

### Turn and limits

The [operator turn](https://git.uibcdf.org/MolI/MolI-Infraestructura/issues/1#issuecomment-22460)
started at 17:06:33 CDMX with 43.8 GiB available and 31.7 GiB free on
disk. Run each job serially under `systemd-run --user --wait --collect --pipe`
with `CPUQuota=400%`, `MemoryHigh=10G`, `MemoryMax=12G`, `TasksMax=128`
and `KillMode=control-group`. The build limit was 780 seconds and each
test limit was 150 seconds. Native thread pools were limited to one
and GPU access was disabled. No unit reported swap use. Seven-second
samples showed at least 43.4 GiB available. The ModelMT run finished
before the first sample.

All five services exited 0 and were inactive with no main PID or cgroup
at 17:10:52. The [release](https://git.uibcdf.org/MolI/MolI-Infraestructura/issues/1#issuecomment-22513)
was recorded at 17:11:03, before the agreed 17:55 stop. Private source
copies, journals and build outputs were removed after checking the results.
No member checkout or shared installation changed.
These checks cover selected development sources. Full member suites,
installed packages, public artifacts and independent scientific decisions
remain outside this run.
