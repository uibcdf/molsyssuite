# PyUnitWizard minimum version notices on 29 December 2026

[MolSysSuite #160](https://git.uibcdf.org/MolI/MolSysSuite/issues/160) requires
[PyUnitWizard 0.29.7 or later](../quantity_boundaries.md#minimum-pyunitwizard-version)
wherever a client uses the provider. The [earlier scale tests](../archive/receive_pyunitwizard_0_29_7.md#scale-and-registry-controls)
explain why potentially affected saved measurements also need a review.

## Delivery

The links below identify 21 notices verified in Forgejo between 15:58:17
and 15:58:26 CDMX. They establish delivery only. The 13 manifests with
PyUnitWizard requirements all still allowed older versions. Package
requirements, release decisions and runtime confirmation remain with
their owners. Optional and development uses retain their scope.

| Owner notice | Scope | Example at the inspected revision |
| --- | --- | --- |
| [BindingMT](https://git.uibcdf.org/MolI/bindingmt/pulls/126#issuecomment-21991) | Required runtime | [`69d88cc55` · `bindingmt/__init__.py`](https://git.uibcdf.org/MolI/bindingmt/src/commit/69d88cc557c39a9027f72260fbaf8d3111451a2e/bindingmt/__init__.py#L14) |
| [ElastNetMT](https://git.uibcdf.org/MolI/elastnetmt/pulls/17#issuecomment-21996) | Required runtime | [`ef376ef07` · `elastnetmt/_private/arguments.py`](https://git.uibcdf.org/MolI/elastnetmt/src/commit/ef376ef07f1d6bdc6edf22191d323d86a8744622/elastnetmt/_private/arguments.py#L6) |
| [LandscapeMT](https://git.uibcdf.org/MolI/landscapemt/issues/2#issuecomment-21998) | Required runtime | [`3807806f0` · `landscapemt/_pyunitwizard.py`](https://git.uibcdf.org/MolI/landscapemt/src/commit/3807806f00b53fb2769acdbf1f404b8888c08d15/landscapemt/_pyunitwizard.py#L3) |
| [Lindelint](https://git.uibcdf.org/MolI/lindelint/pulls/9#issuecomment-22000) | Required runtime | [`150b2a401` · `lindelint/_pyunitwizard.py`](https://git.uibcdf.org/MolI/lindelint/src/commit/150b2a4010bbed6918be96f209c4d90c9dddd1a0/lindelint/_pyunitwizard.py#L3) |
| [Metabasis](https://git.uibcdf.org/MolI/metabasis/pulls/2#issuecomment-22004) | Required runtime | [`887cfe53b` · `metabasis/_private/arguments.py`](https://git.uibcdf.org/MolI/metabasis/src/commit/887cfe53baa06b8d127bdf4a4bbaeb79837ad20b/metabasis/_private/arguments.py#L9) |
| [ModelMT](https://git.uibcdf.org/MolI/modelmt/pulls/4#issuecomment-22006) | Required runtime | [`aca84809d` · `modelmt/experimental/assessment.py`](https://git.uibcdf.org/MolI/modelmt/src/commit/aca84809d1ddbe4bf6925206feb35ced94e07ee9/modelmt/experimental/assessment.py#L7) |
| [MolSysMT](https://git.uibcdf.org/MolI/molsysmt/issues/26#issuecomment-22008) | Required runtime | [`97a0ada09` · `molsysmt/_private/argdigest/_scientific_arrays.py`](https://git.uibcdf.org/MolI/molsysmt/src/commit/97a0ada0979dce2794d2f69f8601a34c311211b7/molsysmt/_private/argdigest/_scientific_arrays.py#L3) |
| [MolSysViewer](https://git.uibcdf.org/MolI/molsysviewer/issues/41#issuecomment-22012) | Required runtime | [`3afb806d2` · `molsysviewer/_pyunitwizard.py`](https://git.uibcdf.org/MolI/molsysviewer/src/commit/3afb806d20aafe2d4d34a43a691dae3a252b17de/molsysviewer/_pyunitwizard.py#L13) |
| [OpenCASTp](https://git.uibcdf.org/MolI/opencastp/pulls/25#issuecomment-22014) | Required runtime | [`078140c19` · `src/molsysviewer_opencastp/_downloads.py`](https://git.uibcdf.org/MolI/opencastp/src/commit/078140c192286741a81726db97151a5cad779c09/src/molsysviewer_opencastp/_downloads.py#L12) |
| [PharmacophoreMT](https://git.uibcdf.org/MolI/pharmacophoremt/pulls/201#issuecomment-22018) | Required runtime | [`2e7115490` · `molsysviewer_pharmacophoremt/panels/pharmacophore.py`](https://git.uibcdf.org/MolI/pharmacophoremt/src/commit/2e7115490f0f48be07db72682befb5e7f484596e/molsysviewer_pharmacophoremt/panels/pharmacophore.py#L13) |
| [TopoMT](https://git.uibcdf.org/MolI/topomt/issues/51#issuecomment-22022) | Required runtime | [`abde54be8` · `molsysviewer_topomt/payloads.py`](https://git.uibcdf.org/MolI/topomt/src/commit/abde54be8bfbc04bc884831d3ff6b48c78669aaa/molsysviewer_topomt/payloads.py#L10) |
| [ViableMT](https://git.uibcdf.org/MolI/viablemt/issues/1#issuecomment-22026) | Required runtime | [`2138441ea` · `src/viablemt/_private/openadmet_examples.py`](https://git.uibcdf.org/MolI/viablemt/src/commit/2138441eac76d0208d05c05ae90b7e551b7af562/src/viablemt/_private/openadmet_examples.py#L16) |
| [ArgDigest](https://git.uibcdf.org/MolI/argdigest/issues/42#issuecomment-21989) | Optional units support and pipelines | [`6401c8dbf` · `argdigest/contrib/pyunitwizard_support.py`](https://git.uibcdf.org/MolI/argdigest/src/commit/6401c8dbf25f93af38cbf04cf4c528d3d7b97e8a/argdigest/contrib/pyunitwizard_support.py#L26) |
| [AlloMT](https://git.uibcdf.org/MolI/allomt/pulls/57#issuecomment-21987) | Examples | [`951ca608e` · `examples/_a2a_minigs.py`](https://git.uibcdf.org/MolI/allomt/src/commit/951ca608e19220954b5d169d15eb321f61be7450/examples/_a2a_minigs.py#L8) |
| [MembraneMT](https://git.uibcdf.org/MolI/membranemt/issues/1#issuecomment-22002) | Lattice via MolSysMT | [`605a7d57c` · `src/membranemt/lattice.py`](https://git.uibcdf.org/MolI/membranemt/src/commit/605a7d57c21c101d6b75cb7a422958968699b1ef/src/membranemt/lattice.py#L16) |
| [MolSysSketcher](https://git.uibcdf.org/MolI/molsyssketcher/pulls/73#issuecomment-22010) | Python host adapter | [`a8c09c6b3` · `devtools/molsysmt_adapter/tests/test_measurements.py`](https://git.uibcdf.org/MolI/molsyssketcher/src/commit/a8c09c6b3adeb416e70c0ba414e15912593074b1/devtools/molsysmt_adapter/tests/test_measurements.py#L9) |
| [PeptideMT](https://git.uibcdf.org/MolI/peptidemt/issues/12#issuecomment-22016) | Interface calculations | [`78d23bf62` · `src/peptidemt/interface.py`](https://git.uibcdf.org/MolI/peptidemt/src/commit/78d23bf627933ef0badee616319d4023610c42e4/src/peptidemt/interface.py#L588) |
| [Ackredit](https://git.uibcdf.org/MolI/ackredit/issues/2#issuecomment-21985) | Qualification tests | [`a95a95bee` · `devtools/qualification/test_pyunitwizard.py`](https://git.uibcdf.org/MolI/ackredit/src/commit/a95a95beece69748e1d5c5d936a7d4e58a1e786a/devtools/qualification/test_pyunitwizard.py#L29) |
| [DepDigest](https://git.uibcdf.org/MolI/depdigest/issues/47) | Integration probe | [`00703b03a` · `devtools/integration_probe.py`](https://git.uibcdf.org/MolI/depdigest/src/commit/00703b03abf276d75d3a963073eba11af6e45b6d/devtools/integration_probe.py#L103) |
| [SMonitor](https://git.uibcdf.org/MolI/smonitor/issues/51#issuecomment-22020) | Sentinel benchmarks | [`db1671604` · `benchmarks/sentinel_collective.py`](https://git.uibcdf.org/MolI/smonitor/src/commit/db16716049c0993806ab31a3a8dc68fa9201ba8f/benchmarks/sentinel_collective.py#L27) |
| [T-Ruxy](https://git.uibcdf.org/MolI/truxy/issues/17#issuecomment-22024) | Benchmark inputs | [`e10fc89b1` · `benchmarks/device/trajectory_inputs.py`](https://git.uibcdf.org/MolI/truxy/src/commit/e10fc89b18635f81235de04196469681db85ae2a/benchmarks/device/trajectory_inputs.py#L24) |

[PyUnitWizard #111](https://git.uibcdf.org/MolI/pyunitwizard/issues/111#issuecomment-22028)
received the request for an upstream user warning, a canonical guide
revision and a qualifying distribution. [MolI #114](https://git.uibcdf.org/MolI/MolI/issues/114#issuecomment-22031)
received the notice for platform clients.

## Verification

On Ixtlilton, Linux x86_64, Python 3.14.10, inspect the Forgejo main
revisions observed at 15:52 CDMX against the [registered consumers and manifests](pyunitwizard_0297_161_20261229.json).
For each of the 25 members other than the provider, compare required
dependencies and extras in the root Python manifest where present.
Search tracked Python files with
`git grep --threads=1 -i -I -l pyunitwizard "$revision" -- '*.py'`.
Parse matching files with `ast.parse` and inspect imports, module
attributes and literal module loads. Include development paths. The
search does not resolve dynamic choices, notebooks or external clients.
No matching call or import was identified for GH Run Receptor, MolSys-AI,
ProteinMT or Pytest Receptor. Recheck on any new integration.

The [uibcdf file inventory](https://api.anaconda.org/package/uibcdf/pyunitwizard)
listed 0.29.5 as the highest main-label version. At 15:58 CDMX, checking
both package sections of the [noarch index](https://conda.anaconda.org/uibcdf/noarch/repodata.json)
and [linux-64 index](https://conda.anaconda.org/uibcdf/linux-64/repodata.json)
found no build at or above 0.29.7. The [verified source](https://github.com/uibcdf/pyunitwizard/tree/0.29.7)
remains available for isolated checks.

[Workspace follow-up](https://git.uibcdf.org/MolI/MolSysSuite/issues/107#issuecomment-22034)
records an editable checkout where the imported module and distribution
reported `0.29.5+5.g4b68ca4` while the tracked package matched the 0.29.7
tag. `python -B -m versioningit` in that checkout returned 0.29.7.
The discrepancy leaves that environment unqualified. No shared
installation or component checkout was changed.

## Environment checks

On 29 December, Ixtlilton ran the [client checks](../quantity_boundaries.md#check-a-client-environment)
on Linux x86_64 with CPython 3.14.10, packaging 26.3 and versioningit 3.3.0.

| Input | Command or operation | Result |
| --- | --- | --- |
| Existing `MolI_dev@3.14` editable | `python -B devtools/scripts/pyunitwizard_clients.py runtime` | Exit 1. Both stamps reported `0.29.5+5.g4b68ca4`. The checkout reported 0.29.7 at `9438a918`. |
| Same interpreter after importing the provider | `runtime_report()` through `runpy.run_path` | The same conflict was visible without restarting the interpreter. |
| Isolated 0.29.7 source and test metadata | `runtime` followed by `runtime --production` in fresh processes | Exit 0 with all three versions equal. Production rejected the editable input with exit 1. |

For the positive control, clone the [tagged source](https://git.uibcdf.org/MolI/pyunitwizard/commit/9438a918b25ea453e5ccfd63a9b161aa2bf9f1c7)
in scratch space. In the clone, run `python -B -m versioningit --write .`
and `setuptools.build_meta.prepare_metadata_for_build_editable` with an
empty private metadata directory. Supply the clone's file URI and
`dir_info.editable = true` in a test `direct_url.json`. Put the metadata
directory and clone first on `PYTHONPATH` for the two processes. This
exercises the source and generated metadata with a simulated installer
record. It leaves the shared installation untouched.

At 16:17 CDMX both main-channel indexes above still lacked a suitable build.
The highest versions were 0.29.5 in `noarch` and 0.25.0 in `linux-64`.
The [suite candidate](../../devtools/conda-envs/molsyssuite-prod-py314.yaml)
now requests `uibcdf::pyunitwizard>=0.29.7` explicitly. Its
[Conda record tests](../../tests/test_pyunitwizard_clients.py) use fixtures.
Clean production installation and capability checks remain open under
[MolSysSuite #107](https://git.uibcdf.org/MolI/MolSysSuite/issues/107).
[MolI's profile](https://git.uibcdf.org/MolI/MolI/issues/56#issuecomment-22182)
and [Sabueso and Praxis checks](https://git.uibcdf.org/MolI/MolI/issues/114#issuecomment-22115)
have separate evidence.

## Manifest check

At 16:18:47–16:18:50 CDMX, the Forgejo main branches of 23 Python members
other than the provider yielded 22 root manifests. ProteinMT still had its
registered missing-manifest exception. Use the revisions in the
[15:28 inventory](pyunitwizard_0297_161_20261229.json) with these updates.

| Member | Main revision |
| --- | --- |
| AlloMT | `bdb29a7c3f4799eec0c386b47260c8b8711de296` |
| BindingMT | `69d88cc557c39a9027f72260fbaf8d3111451a2e` |
| ModelMT | `7f5329b850accf4e134165373ac9c9fbf0f35475` |
| MolSysMT | `2fda82bbf4cd93204f40c590f79fbc53e0baaafb` |
| MolSysViewer | `3afb806d20aafe2d4d34a43a691dae3a252b17de` |
| PharmacophoreMT | `d7162ab16429af2ec6a32e97bed68238c2810569` |
| SMonitor | `46bd386844e4ea96e0186d9876a862ddfd1956d7` |

Read each root `pyproject.toml` at its recorded commit and check its Git blob
ID before export to `$workspace/<member>/pyproject.toml`. Check the complete
ProteinMT root tree before creating its empty directory. Run
`python -B devtools/scripts/pyunitwizard_clients.py manifests "$workspace"`.
The command returned 1 with 13 `allows-older` results and no unresolved
reads. Twelve members declare a required dependency. ArgDigest declares
the provider only in extras. The remaining nine manifests have no direct
declaration. Eight additional paths in the registry, including MolSysSketcher's
Python host adapter, still need checks in their actual environments.
