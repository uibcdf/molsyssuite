# Integration review on 28 December 2026

At 22:59 CDMX, 82 of 122 guide copies matched their registered sources
on main. [MolSysViewer #429](https://git.uibcdf.org/MolI/molsysviewer/pulls/429#issuecomment-20867)
accounts for the increase from [81 at 20:27](pyunitwizard_guide_160_20261228.json).
The [revisions and results](integration_review_20261228.json) identify
the 27 main commits, review heads, local trees and remaining findings.
The Forgejo reads were sequential. Each row applies to its recorded inputs.

## Which changes can be reviewed independently?

| Source trees | Current guides | Current policy callers | Compatible older callers | Missing callers |
| --- | ---: | ---: | ---: | ---: |
| Published main branches | 82 | 14 | 9 | 4 |
| With 16 open guide and onboarding PRs and the TopoMT guide branch | 122 | 14 | 9 | 4 |
| Also including eight policy and three installation PRs | 122 | 22 | 1 | 4 |
| Separate TopoMT trial with its policy patch and two test revisions | 122 | 23 | 0 | 4 |

The [caller proposals](policy_review_17_20261227.md#older-callers) and
[installation corrections](../pending_proposals/depdigest_source_compatibility.md)
can be reviewed separately from the guides at these revisions. The
following combinations changed disjoint paths. Every order reproduced
the same tree and preserved each proposal's files.

| Repository | Proposals | Orders checked |
| --- | --- | ---: |
| Ackredit, Lindelint, PeptideMT, PharmacophoreMT | Guides and caller | 2 each |
| [ElastNetMT](https://git.uibcdf.org/MolI/elastnetmt/pulls/19) | Guides, caller and installation hints | 6 |
| [Metabasis](https://git.uibcdf.org/MolI/metabasis/pulls/4) | Onboarding and installation hints | 2 |
| [TopoMT](https://git.uibcdf.org/MolI/topomt/issues/51#issuecomment-20743) | Guides, caller patch, CLI collection and dependency tests | 24 |

TopoMT main was `842573fc`. We checked the LF-terminated
[patch](https://git.uibcdf.org/MolI/topomt/issues/51#issuecomment-17837)
against its recorded digest and applied it to a private index. The
13 paths in the separate trial leave the source package unchanged.
The [eight periodic SASA failures](https://git.uibcdf.org/MolI/topomt/issues/74#issuecomment-20696)
were observed on the earlier `b7e94a3`. Their disposition and the full
pre-PR run remain with the owner. This comparison ran no TopoMT tests.

## New members

The [admission decisions](component_admissions_20261227.md) and review
routes remain in force. All four owner issues reference the registration
commit. These results compare main with the combined proposals.

| Review | Guides missing on main | Main findings | Combined findings | Tests passed |
| --- | ---: | ---: | ---: | ---: |
| [ModelMT #4](https://git.uibcdf.org/MolI/modelmt/pulls/4) | 5 | 3 | 3 | 2 |
| [Metabasis #2](https://git.uibcdf.org/MolI/metabasis/pulls/2) and [#4](https://git.uibcdf.org/MolI/metabasis/pulls/4) | 6 | 14 | 11 | 1 |
| [T-Ruxy #18](https://git.uibcdf.org/MolI/truxy/pulls/18) | 2 | 11 | 7 | 1 |
| [ProteinMT #2](https://git.uibcdf.org/MolI/proteinmt/pulls/2) | 0 | 6 | 5 | 1 |

ModelMT main `1d224092` retains the three badge findings. T-Ruxy,
Metabasis and ProteinMT still lack a current policy caller, as does
LandscapeMT. The dependency graph matched all 23 available manifests
in the first three inventories. [ProteinMT #1](https://git.uibcdf.org/MolI/proteinmt/issues/1)
retains the missing-manifest review. The [offline replay](../archive/proteinmt_scientific_scope.md#evidence-and-limits)
ran separately on ProteinMT main.

## Reproduction and limits

On Ixtlilton, Linux x86_64, `MolI_dev@3.14`, Python 3.14.10 and Git
2.56.0, use isolated repositories at the recorded commits. For each
permutation start at main, run `git merge-tree --write-tree` with each
head and use `git commit-tree` with both parents for intermediate
results. Compare final trees and changed paths against each proposal
applied alone. For the TopoMT patch use `git read-tree` on main with a
private `GIT_INDEX_FILE`, then `git apply --cached --check`, `git apply
--cached` and `git write-tree` to obtain a trial tree based on main.

Export the registered canonical sources and copies, workflows, root
manifests and central `suite.toml` into sibling directories for each
inventory. Use the official tools in read-only mode. The synchronizer
returned 40 differences on main. The guide and combined inventories
passed both guide checks. For the last row only the policy workflow
differs among the files used by the guide and caller checks.

```bash
python -B devtools/scripts/sync_vendored_guides.py "$workspace"
python -B devtools/scripts/check_vendored_guides.py "$workspace"
python -B devtools/scripts/adoption_status.py "$workspace" --kind guide --format json
python -B devtools/scripts/adoption_status.py "$workspace" --kind policy --format json
python -B devtools/scripts/dependency_graph.py --check --workspace "$workspace"
python -B devtools/scripts/adoption_status.py "$trial" --kind policy --verify-published-policy --format json --receipt "$receipt"
```

For each new member use complete Git exports. Compare both exports
with the live checker. On the combined export also check the published
registry with the separate admission revision. Both registry checks
returned the same finding codes. From the central checkout run the
following commands, selecting the reported target and repository.

```bash
python -B devtools/scripts/check_repository.py "$target" --repository "$repo" --skip-guide-content --json
python -B devtools/scripts/check_repository.py "$combined" --repository "$repo" --skip-guide-content --json --published-policy --admission-root . --admission-sha 20166aa343637df56fb214ebada4d941edb8f626
python -B devtools/scripts/agent_instructions.py "$combined" --repository "$repo"
```

From each combined export, run the following checks. Append
`tests/test_import.py` to the pytest command for ModelMT.

```bash
python -B devtools/devguide_index.py --check
python -B -m pytest --receptor=llm --noconftest -o addopts= -p no:cacheprovider -q tests/test_reporting_protocol.py
```

The [registry test](../../tests/test_governance.py) now checks role,
maturity and development mode alongside membership, capability, guides
and review routes. Changing each of those three fields separately in
temporary registries for each of the four members produced 12 failures
in `test_incubating_python_members_have_local_review_routes_and_guides`.
The previous selector accepted all 12 changes.

Checks ran serially with CPU affinity, lowered priority and one native
thread per library. No protected allocation or peak measurement was
available. These checks cover source integration and administrative
contracts. Owner acceptance, installed packages, hosted jobs and
scientific validation require separate evidence.
