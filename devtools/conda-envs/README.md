# MolSysSuite Conda environments

## Development with local clones

The default [Python 3.14 recipe](molsyssuite-dev-py314.yaml) creates
`MolSysSuite_dev@3.14`, the default Linux development base for the eligible
registered cohort. Use it for routine local development and Python tests.
For the controlled migration from the retained legacy prefix, current #82 pause,
notebook/kernel checks and future production names, read the
[workspace migration route](../../devguide/development_workspace.md#controlled-name-migration-and-future-production-profiles).
New environments require `ipykernel>=7.4.0` under #200; use the
[notebook qualification and transition route](../../devguide/development_workspace.md#notebook-kernel-baseline).
The registry-derived profile now authorizes sixteen Python members, including
PeptideMT under uibcdf/molsyssuite#146 / uibcdf/peptidemt#1. Use the `profile`
command below for their current states and the
[W0 receipt](../../devguide/rollouts/peptidemt_w0_receiving_146_20261027.json)
for its original expanded-cohort integration evidence. AlloMT's later authorization
under #202 does not establish its actual shared installation. Development authorization is distinct
from public admission. TopoMT remains outside that cohort under
`uibcdf/topomt#16` and `uibcdf/molsyssuite#51`. Other unqualified members use a
compatible component-owned Python 3.14 environment while tracking integration;
an older interpreter needs the existing bounded migration exception. The main
developers use Linux; macOS and Windows are not acceptance gates for this environment.
It is not an installed-package release gate or a suite-wide support claim. The older
`molsyssuite-dev.yaml` remains a separate Python
3.12 profile; `molsyssuite.yaml` is for published component packages, not editable
development.

From this repository, use Mamba when available and fall back to Conda. Resolve
external dependencies with strict channel priority, using `uibcdf` before
`conda-forge`. The `uibcdf` channel supplies external packages such as
`py-mmcif`. Install participating members from their local clones.

```bash
env_manager=$(command -v mamba || command -v conda)
CONDA_CHANNEL_PRIORITY=strict "$env_manager" env create --file devtools/conda-envs/molsyssuite-dev-py314.yaml
conda activate 'MolSysSuite_dev@3.14'
python devtools/scripts/development_environment.py toolchain
python devtools/scripts/development_environment.py documentation
```

If your Conda installation has multiple environment directories, pass an explicit
`--prefix /absolute/path/to/envs/MolSysSuite_dev@3.14` to `conda env create` and activate
that same path. Mamba accepts the same environment file. The recipe uses only `uibcdf`
and `conda-forge`; its matching `pyside6`, `qt6-webengine`, and `qt6-positioning`
6.11.2 packages come from conda-forge. Do not install the retained UIBCDF
Qt/PySide family into the same environment.

The YAML also provides Git, the Python build backends, and the native Rust/Cargo
toolchain. `rust_linux-64>=1.97.1,<2` supplies matching Rust, standard libraries,
GCC, binutils, the linker and Linux sysroot through Conda-forge. Its activation
scripts select the environment's compiler and Cargo linker. Rust 1.97.1 is the
known working baseline; newer Rust 1.x versions are allowed and their actual
versions are recorded by the toolchain check. This Linux x86_64 recipe does not
require a system Rust installation or rustup. The existing Python 3.14 and
Qt 6.11.2 constraints remain in effect.

All environment dependencies come from Conda; there is no pip subsection or
manual pip dependency bootstrap. Creating the environment and building sources
requires network access: Cargo may download the components' declared Rust
crates. Connecting local Python clones still uses pip's editable installation
with dependency resolution and build isolation disabled.

To complete an environment created from an earlier revision of this recipe:

```bash
env_manager=$(command -v mamba || command -v conda)
CONDA_CHANNEL_PRIORITY=strict "$env_manager" env update --name 'MolSysSuite_dev@3.14' --file devtools/conda-envs/molsyssuite-dev-py314.yaml
conda deactivate
conda activate 'MolSysSuite_dev@3.14'
python devtools/scripts/development_environment.py toolchain
```

Reactivation loads the new compiler/linker settings. The toolchain check rejects
executables outside the active prefix, checks Conda-forge package provenance,
and compiles and runs small C and dependency-free Rust programs. The Rust check
runs Cargo offline in a managed temporary directory. It works before cloning
any components and is also required by the shared editable installer.

On 2026-10-24, a fresh task-owned environment from this YAML resolved 404 public
Conda packages, including Python 3.14.9, Rust/Cargo 1.99.0 and GCC 16.2.0.
The C/Rust compile/run probes, all fourteen eligible editable installations,
`pip check`, source imports and official Qt/WebEngine 6.11.2 imports passed.
MolSysMT and ElastNetMT's compiled Rust extensions also loaded directly.
The [local receipt](../../devguide/rollouts/native_development_toolchain_134_20261024.json)
records the exact source and package identities. This validates bootstrap and
imports for those inputs; it is separate from scientific/GUI or release gates.

On 2026-11-02, the unchanged recipe creates a separate clean candidate with
405 public Conda packages, Python 3.14.10 and Rust 1.99.1. The authorized fifteen
suite sources plus Sabueso/Praxis/Recorda pass actual editable installation,
closure and isolated source/version checks. The maintained runtime verifier
accepts all eighteen; official Qt and both Rust extensions load. Controlled
receptor/CLI probes pass after owned build-cache retirement. No scientific suite
or primary clone/environment replacement occurs. The candidate and its frozen
source copies remain available for human #82 adoption review. See the
[normalized receiving](../../devguide/rollouts/development_candidate_82_20261102.json)
and [dated base reproduction manifest](../../devguide/rollouts/development_candidate_82_20261102_base.explicit.txt).
The latter pins only this observed Conda base; its source editables are separate
and the moving canonical recipe/minimum-version policy remain unchanged.

The YAML resolved in Linux-64 dry runs with Conda 26.5.3 and Mamba using cached channel
metadata on 2026-09-26. On 2026-09-27, a fresh environment built from the
Qt-pinned recipe on this Linux host passed editable-install, dependency,
WebEngine transport, and MolSysMT–Viewer integration checks. The migrated
shared environment also passed Xvfb/SwiftShader render checks. The final
recipe, including two test dependencies discovered during validation, passed
an offline dry-run solve. On 2026-10-01, hosted run
[36925121745](https://github.com/uibcdf/molsyssuite/actions/runs/36925121745)
created the environment without caches on a fresh GitHub Linux runner: Python
3.14.7, all eight clean editable sources, successful `pip check`, verified import
origins and loaded official Qt/WebEngine 6.11.2. Its retained receipts name every
source SHA. This is development feasibility, not a full scientific/GUI or public
release qualification.

On 2026-10-03, [run 37135810313](https://github.com/uibcdf/molsyssuite/actions/runs/37135810313)
passed fresh environment creation, editable installation, `pip check`, actual
source imports for all fourteen eligible members and official Qt 6.11.2 on
Python 3.14.7. The eight-member receipt above is historical. The
[current integration summary](../../devguide/rollouts/development_workspace_82.json)
records exact source commits and the remaining exclusions; use the registered
profile to see later eligibility changes.

If an existing environment still contains the UIBCDF Qt/PySide family, do not
assume `conda env update` removes it: its package names are distinct from the
official ones. Prefer creating a fresh environment from this YAML. To migrate
an existing environment, remove the five UIBCDF packages deliberately, inspect
the solver transaction, then install the three pinned official packages and
rerun the runtime checks. Keep rollback artifacts in a separate environment.

The following commands assume this repository and its components are sibling
local clones and that the new environment is active. Check each clone's branch and
update it deliberately before installation; an editable install follows the working
tree, not a release tag. Activate the environment so its native toolchain is
available for MolSysMT and the other native components.

```bash
python -c 'import sys; assert sys.version_info[:2] == (3, 14); print(sys.executable, sys.prefix)'
python devtools/scripts/development_environment.py toolchain
python devtools/scripts/development_environment.py sources --workspace ..
python devtools/scripts/development_environment.py install --workspace ..
python -m pip check
python devtools/scripts/development_environment.py runtime --workspace ..
```

The reusable installer applies `--no-deps --no-build-isolation --editable` to
every source in the registry-derived profile, rather than a fixed partial list.
`--no-deps` preserves the Conda solution; `--no-build-isolation` uses the declared
build tools in this environment. Run the runtime check from the MolSysSuite clone
or another neutral directory: stale `*.egg-info` in a component root can shadow the
editable installation's version metadata. For relevant local tests, use
`python -m pytest --receptor=llm -n 12` from the component clone; graphical Qt tests need a
display or Xvfb. The full suite is not implied by these smoke checks. Ordinary
Python source edits are visible without reinstalling; metadata, entry points and
compiled extensions can require reinstalling or rebuilding. The maintained
[workspace contract](../../devguide/development_workspace.md) defines applicability,
verification, exceptions and cross-domain coordination.

## Refresh every local editable installation

From the MolSysSuite clone, with the completed Conda environment active:

```bash
python devtools/scripts/development_environment.py reinstall --dry-run
python devtools/scripts/development_environment.py reinstall
```

The first command previews the sources without installing. The second repeats
the no-deps/no-build-isolation editable installation in one pip invocation for
every selected clone, then runs `pip check` and reports installed versions.
For the eligible suite cohort, rerun `install --workspace ..` to refresh its
editables after fetching new tags. The broader `reinstall` operation selects all
registered Python sources, including TopoMT and the direct Python components in
MolI's local registry. This opt-in selection does not change integration admission.

Clones are expected beside this repository. The default registry path is
`MolI/moli.toml`, with `moli/moli.toml` accepted for historical checkout layouts.
Use `--workspace /path/to/clones` for another directory or
`--moli-registry /path/to/moli.toml` for a separate registry location.
Every selected clone must be present and admit Python 3.14 before installation
starts. Explicit exclusions, such as `--exclude topomt`, are repeatable and
remain visible in the output. Missing native tools, build failures and dependency
conflicts remain errors. The command installs each clone's current source
revision; it never pulls, fetches tags, switches branches or upgrades dependencies.
Source builds may regenerate version files or compiled extensions in those clones.

### Git tags and generated versions

For versioningit projects configured with `[tool.versioningit.write]`, the
generated file (for example `molsysmt/_version.py`) is refreshed during a build
or installation. Creating or publishing a tag alone leaves both that file and
the installed distribution metadata unchanged. After the relevant tag/commit
is present in the local clone, rerun `reinstall` to refresh both. The resulting
version follows that project's tag selection and version format; a tag on
another commit need not become the current working tree's version.

`versioningit --write` can regenerate the configured file without reinstalling,
but it does not refresh installed metadata. MolSysMT reads installed metadata
first for `__version__`. Restart existing Python processes/notebook kernels
after reinstalling to avoid retaining imported version values or native code.
See the [versioningit caveats](https://versioningit.readthedocs.io/en/stable/notes.html)
and [command reference](https://versioningit.readthedocs.io/en/stable/command.html).

## Qt/PySide route on Linux

The default development route is official PySide6/Qt 6.11.2 from conda-forge.
MolSysViewer selects this canonical binding when present. Validate the full
environment after any Qt change with `python -m pip check`, the Viewer
standalone-host tests, and a real WebEngine transport smoke. A solver result
alone does not establish that WebEngine resources work at runtime; see
`uibcdf/molsysviewer#109` and `uibcdf/molsyssuite#57`.

### Historical UIBCDF rollback lane

The five aligned UIBCDF Qt/PySide 6.10.1 artifacts were validated locally with Python
3.14 on Linux, but are not available from the public `uibcdf` channel. They
remain rollback assets, not a dependency of the portable YAML. Use a separate
environment with an indexed local channel; do not mix this lane with the
canonical packages:

```bash
QT_CHANNEL=/absolute/path/to/indexed/qt-py314/channel
test -f "$QT_CHANNEL/linux-64/repodata.json"
conda install --override-channels \
  -c "file://$QT_CHANNEL" -c uibcdf -c conda-forge \
  'qt6-main=6.10.1' 'shiboken6-uibcdf=6.10.1' \
  'pyside6-essentials-uibcdf=6.10.1' 'pyside6-addons-uibcdf=6.10.1' \
  'qt6-positioning-uibcdf=6.10.1' 'qt6-webengine-uibcdf=6.10.1'
```

The coordinated Qt work belongs to `uibcdf/molsysviewer#93` and the Qt package owners;
publishing the family is a separate decision, not a side effect of creating this Linux
development environment. The environment originally created on this host used
this five-package local lane; the canonical migration is tracked in
`uibcdf/molsyssuite#52`. Check the installed packages before assuming that a
particular host has completed the migration.

## Automated Linux development probe

`.github/workflows/check-development-environment.yaml` checks relevant changes,
runs weekly and accepts manual dispatch. It creates a fresh Linux-64 environment
from the public recipe without an environment/download cache, installs the complete
eligible cohort, runs `pip check`, verifies actual editable import origins, and
loads the official Qt/WebEngine libraries. After environment creation and
activation, it verifies native tool origins and executes the C/Rust compile/run
check. It retains the public toolchain receipt, source SHAs, admission
states, exclusions and actual Conda package metadata even after failure. This
probe is not a full scientific suite, GUI-rendering certificate or release gate.

The reusable module is `devtools/scripts/development_environment.py`:

```bash
python devtools/scripts/development_environment.py profile
python devtools/scripts/development_environment.py sources --workspace /path/to/checkouts
# Inside the Python 3.14 environment:
python devtools/scripts/development_environment.py toolchain
python devtools/scripts/development_environment.py install --workspace /path/to/checkouts
python devtools/scripts/development_environment.py runtime --workspace /path/to/checkouts
```

`profile(registry, recipe)` validates public channels and the coherent Qt stack,
and derives eligibility from the registered transition. `source_inventory(plan,
workspace)` checks every selected source's Python metadata before installation;
missing/incompatible sources fail instead of being silently omitted.
`install_editables(sources)` preserves the Conda solution with `--no-deps` and
`--no-build-isolation` and propagates installation/dependency failures.
`verify_toolchain()` verifies activated Conda tools and real C/Rust compilation
without source clones; the `install` operation runs it before invoking pip.
`verify_runtime(sources)` checks Linux/Python, official Qt provenance, editable
origins and actual runtime imports. `checkout_sources(plan, workspace)` is the
CI fresh-checkout operation; it refuses occupied member directories and fetches
tag history for version-derived metadata. Source receipts may show generated
version files after editable builds; they do not conceal dirty state.

The old six-repository `molsys_dev_setup.py` convenience script does not validate
this profile or the complete eligible cohort. Use the profile operations above
for this environment. A failed probe remains failed and belongs to #52 or the
component owning the exposed compatibility/dependency boundary; it is not a
reason to relax Python metadata or claim a green scientific matrix.

## Remaining component migrations

Members absent from the editable command still need source, dependency and
development-environment evidence before joining this shared recipe. Their
migration is tracked by `uibcdf/molsyssuite#51`, under the phased
admission program `uibcdf/molsyssuite#29`. AmberTools and PyTraj are also absent from
this initial 3.14 recipe; optional integrations should not force older NumPy or
Biopython into the shared development base.

`uibcdf/molsyssuite#52` owns the reproducible eligible Linux base and its automated
checks. It closed on 2026-10-01 with the maintainer-approved scope of the eight
eligible components, after the fresh hosted probe established independent creation
and basic editable/runtime closure. See the
[archived decision](../../devguide/archive/centralize_python_3_14_development_environment.md).
The six historical component migrations still have component-owned scientific
or public-delivery work under `uibcdf/molsyssuite#51`; that is distinct from their
measured participation in the fourteen-member development environment. TopoMT
is the one Python member outside the current profile. MolSys-AI's umbrella has
no installable Python-package capability. Sabueso belongs to MOLI and needs
its own joint source/dependency/import qualification under `uibcdf/moli#40`;
it is not covered by this member receipt or added to suite membership.
Broader scientific/GUI evidence and public admission retain their component owners.

## Production with published packages

[The Python 3.14 production recipe](molsyssuite-prod-py314.yaml) targets Linux
x86_64 users working with the published MolSysMT and MolSysViewer pair in
JupyterLab. The candidate requires [PyUnitWizard 0.29.7 or later](../../devguide/quantity_boundaries.md#minimum-pyunitwizard-version).
On 29 December 2026 the `uibcdf` main channel lacked a qualifying build.
Wait for a suitable package before trying either command. Keep the floor
when updating an existing environment.

Run creation or update from the repository root. After activation, stop
if the installed import check fails.

```bash
env_manager=$(command -v mamba || command -v conda)
recipe=devtools/conda-envs/molsyssuite-prod-py314.yaml
CONDA_CHANNEL_PRIORITY=strict "$env_manager" env create --file "$recipe"
CONDA_CHANNEL_PRIORITY=strict "$env_manager" env update --name 'MolSysSuite@3.14' --file "$recipe"
conda activate 'MolSysSuite@3.14' &&
  python -I -B devtools/scripts/pyunitwizard_clients.py runtime --production &&
  python -I -c 'import sys, molsysmt, molsysviewer; assert sys.version_info[:2] == (3, 14); print(molsysmt.__file__, molsysviewer.__file__)'
```

[MolSysSuite #107](https://git.uibcdf.org/MolI/MolSysSuite/issues/107) tracks
qualification of the complete recipe. Capture exact solved packages, verify
imports and run the selected representation and visualization smoke checks
from a fresh prefix before recording acceptance.
