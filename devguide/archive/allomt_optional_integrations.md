---
summary: Record AlloMT's optional Ackredit, DepDigest and SMonitor integrations.
issue: https://git.uibcdf.org/MolI/MolSysSuite/issues/155
status: resolved
opened: 2026-12-27
closed: 2026-12-27
verification: measured
area: [dependencies, governance]
guard: tests/test_dependency_graph.py::DependencyGraphTests::test_allomt_attribution_is_an_optional_source_integration
normative: devguide/dependency_graph_policy.md
blocked_by: []
supersedes: []
---

# AlloMT attribution in the dependency graph

[AlloMT #59](https://git.uibcdf.org/MolI/allomt/issues/59) introduced
optional recording. Its [manifest](https://git.uibcdf.org/MolI/allomt/src/commit/fcd67c119546aa2bb2fafc5ad0dfd130966a8980/pyproject.toml)
declares an empty runtime dependency list and only a test extra. A manifest
audit alone therefore misses the clients affected by changes to recording.
Under [the conditional integration rule](../dependency_graph_policy.md#conditional-source-integrations),
the registry now records three optional `runtime-integration` edges.

## When the providers run

The [availability declarations](https://git.uibcdf.org/MolI/allomt/src/commit/fcd67c119546aa2bb2fafc5ad0dfd130966a8980/src/allomt/_depdigest.py)
mark all three providers as soft. We checked the following calls at that
revision and verified identical files at [247285c](https://git.uibcdf.org/MolI/allomt/commit/247285cf48debf55be30bca2eeffb830d8f59e7c).

- Inside `allomt.attribution()`, [the loader](https://git.uibcdf.org/MolI/allomt/src/commit/fcd67c119546aa2bb2fafc5ad0dfd130966a8980/src/allomt/_ackredit.py#L44-L59)
  asks DepDigest whether Ackredit is available.
- [The recorder](https://git.uibcdf.org/MolI/allomt/src/commit/fcd67c119546aa2bb2fafc5ad0dfd130966a8980/src/allomt/_ackredit.py#L62-L71)
  uses Ackredit's capture, scope, registration and tracking operations
  in the application's session. Completed results keep detached references.
- On recording failure, [the diagnostic handler](https://git.uibcdf.org/MolI/allomt/src/commit/fcd67c119546aa2bb2fafc5ad0dfd130966a8980/src/allomt/_private/smonitor/__init__.py)
  uses SMonitor's diagnostic bundle for `ALLOMT-W001`. Python warnings
  provide the fallback when SMonitor is unavailable.

## Verification

The regression failed on `34df9b8` because all three providers were absent.
It checks the selected providers, source paths, optional flags and absence
of package extras. The default graph before and after the change was
byte-identical across all 68 required edges. Reverse queries for each
provider found AlloMT only when optional integrations were selected.

```bash
python -B -m unittest tests.test_dependency_graph
python -B devtools/scripts/dependency_graph.py --consumer allomt --kind runtime-integration --include-optional --json
python -B devtools/scripts/dependency_graph.py --workspace "$workspace" --manifest-member allomt
python -B devtools/scripts/dependency_graph.py --check
```

On 27 December 2026 on Ixtlilton, Linux x86-64, Python 3.14.10 in
`MolI_dev@3.14`, the [16 attribution cases](https://git.uibcdf.org/MolI/allomt/src/commit/247285cf48debf55be30bca2eeffb830d8f59e7c/tests/test_method_credit.py)
passed with each DepDigest source below. Run from the AlloMT export with
its examples and validation fixtures, placing `src` and the selected
provider roots first on `PYTHONPATH`.

```bash
python -B -m pytest --receptor=llm -p no:cacheprovider -q tests/test_method_credit.py
```

| Source | Revision |
| --- | --- |
| AlloMT | `247285cf48debf55be30bca2eeffb830d8f59e7c` |
| Ackredit | `a95a95beece69748e1d5c5d936a7d4e58a1e786a` |
| DepDigest 0.15.2 | `028f8dd8fdcdbaae4d52897deabb690383379195` |
| DepDigest 0.16.0 | `3bb2364aac8fb3eae7cd369cd7b32d8042925a7f` |
| SMonitor | `dd332330035600f9b8d050a2966bf4ba52dc4d5f` |
| ArgDigest | `35b40ab21eac2a214711399fae8528d2b9cc6bfc` |

An independent probe wrapped `depdigest.is_installed` around
`combine_site_ranks({"one": {"x": 1}, "two": {"x": None}})`. Ordinary
use made zero calls. Requested recording made one lookup for Ackredit
and captured one reference. Forcing `track_item` to raise emitted a
catalog warning and preserved the result and references. Under
`python -I -S -B` with only AlloMT's `src` added, all three providers
were absent and requested recording returned `unavailable`.

The parent used pytest 9.2.0 and Pytest Receptor 1.2.3+6.g4687c72.
The isolated reader subprocess used the shared editables. Distribution
metadata came from that environment even when the source changed.
These checks establish source behavior only. Package delivery, installed
compatibility and release decisions remain with the owners.
