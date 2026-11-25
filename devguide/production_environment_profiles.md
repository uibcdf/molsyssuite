# Production environment profiles

[MolSysSuite #107](https://git.uibcdf.org/MolI/MolSysSuite/issues/107)
tracks the transition to `MolSysSuite@<python>` for production and
`MolSysSuite_dev@<python>` for development. MolI owns the corresponding
`MolI@<python>` and `MolI_dev@<python>` profiles. The suffix names the actual
Python major.minor. Metapackage names and release versions have their own scope.

The first production profile must state its user/service purpose and selected
scientific capabilities before choosing packages. Use qualified installed
artifacts, not the mutable editable development cohort. Record exact package,
native engine, platform/minor and optional-feature closure; a source-only
component or unavailable public dependency remains an explicit blocker under
#45/#51. Optional engines are selected for an implemented purpose and keep their
owner's resource, scientific, licensing and availability contracts.

Qualification needs the actual clean solve/install, neutral-directory origins,
entry points/resources and representative capability tests of that profile.
Retain an exact package manifest/lock, immutable source/artifact digests, relevant
engine/build/tool versions and a tested recovery route. Environment recreation,
scientific reproducibility and public artifact compatibility are different claims.
Do not infer any of them from the development profile's name or import smoke.

The [first candidate recipe](../devtools/conda-envs/molsyssuite-prod-py314.yaml)
targets molecular representation and interactive visualization with the
published Linux/Python 3.14 MolSysMT and MolSysViewer builds. Follow the
[creation and update instructions](../devtools/conda-envs/README.md#production-with-published-packages).
Full profile qualification remains under #107. The older
`devtools/conda-envs/molsyssuite.yaml` is the historical published-package recipe.
The shared development prefix transition follows [its own review](development_workspace.md#controlled-name-migration-and-future-production-profiles).
