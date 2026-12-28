# Policy adoption on Forgejo, 27 December 2026

The [later ModelMT review](component_admissions_20261227.md#first-modelmt-manifest)
brings the total to 14 current repositories and four missing callers.
The [updated inventory](modelmt_manifest_146_20261227.json) also captures
the new DepDigest source and ModelMT guide registrations. The figures below
describe the earlier comparison.

[MolSysSuite #17](https://git.uibcdf.org/MolI/MolSysSuite/issues/17) remains
partial. On the [27 recorded main revisions](policy_review_17_20261227.json),
central governance and 12 members select `policy-v1.6.0`. Nine members
select older releases and five lack a caller. No policy exception applies.
The strict policy check exited 1 on both the published sources and the
comparison below.

| Sources | Current | Older compatible | Missing |
| --- | ---: | ---: | ---: |
| Forgejo main | 13 | 9 | 5 |
| Substitute eight caller PRs and the TopoMT patch | 22 | 0 | 5 |

The count is per repository. BindingMT has two policy jobs. MolSysSuite
uses its registry and governance checks. The inventory also records the
44 separate jobs calling other suite workflows by commit. Those pins stayed
unchanged. Guide delivery remains at 109 of 117 on main. The [admission
PRs](component_admissions_20261227.md#owner-pull-requests) for T-Ruxy and
Metabasis contain the eight outstanding copies.

## Older callers

[DepDigest #2](https://git.uibcdf.org/MolI/depdigest/issues/2) landed at
[`bff7a01`](https://git.uibcdf.org/MolI/depdigest/commit/bff7a016b72f1838517370e60d9a54219fe6147d)
during the review. We tested that published commit and discarded the
duplicate proposal. Its six reporting tests passed.

| Owner | Previous policy | Proposed source | Focused tests passed |
| --- | --- | --- | ---: |
| [Ackredit #2](https://git.uibcdf.org/MolI/ackredit/issues/2) | 1.5.6 | [PR #109](https://git.uibcdf.org/MolI/ackredit/pulls/109) | 1 |
| [ElastNetMT #6](https://git.uibcdf.org/MolI/elastnetmt/issues/6) | 1.5.4 | [PR #16](https://git.uibcdf.org/MolI/elastnetmt/pulls/16) | 3 |
| [GH Run Receptor #2](https://git.uibcdf.org/MolI/gh-run-receptor/issues/2) | 1.5.4 | [PR #67](https://git.uibcdf.org/MolI/gh-run-receptor/pulls/67) | 2 |
| [Lindelint #2](https://git.uibcdf.org/MolI/lindelint/issues/2) | 1.5.4 | [PR #8](https://git.uibcdf.org/MolI/lindelint/pulls/8) | 4 |
| [MolSys-AI #1](https://git.uibcdf.org/MolI/molsys-ai/issues/1) | 1.5.9 | [PR #2](https://git.uibcdf.org/MolI/molsys-ai/pulls/2) | 3 |
| [PeptideMT #4](https://git.uibcdf.org/MolI/peptidemt/issues/4) | 1.5.10 | [PR #21](https://git.uibcdf.org/MolI/peptidemt/pulls/21) | 1 |
| [PharmacophoreMT #4](https://git.uibcdf.org/MolI/pharmacophoremt/issues/4) | 1.5.4 | [PR #200](https://git.uibcdf.org/MolI/pharmacophoremt/pulls/200) | 6 |
| [Pytest Receptor #2](https://git.uibcdf.org/MolI/pytest-receptor/issues/2) | 1.5.4 | [PR #34](https://git.uibcdf.org/MolI/pytest-receptor/pulls/34) | 5 |
| [TopoMT #51](https://git.uibcdf.org/MolI/topomt/issues/51) | 1.5.4 | Patch against [`ed962f75`](https://git.uibcdf.org/MolI/topomt/commit/ed962f7558373981444bb0642867e292d5dd87b9) | Full suite due before PR |

Each proposed workflow preserves the existing triggers and permissions.
PeptideMT is already a member in the tagged registry, so its separate
admission input was removed. GH Run Receptor's exact packaging assertion
failed with the old workflow and passed with the new pin. Its assertion
inventory follows that change. PharmacophoreMT's generated badge reflects
the [existing Python 3.14 admission](pharmacophoremt_python314_admission_131_20261030.json).

The TopoMT issue contains the full patch. Its SHA-256 matched after reading
it back from Forgejo. It passed `git apply --cached --check` on the recorded
base. Arrange a [site turn](https://git.uibcdf.org/MolI/MolI-Infraestructura/src/branch/main/operations/ixtlilton-local-ci.md#interim-manual-work-on-ixtlilton)
for the owner's full pre-PR suite. Recheck any changed base first.

## Current callers with open findings

The live checker with the published registry passed for ten of the 12
members with current callers. The other two have separate badge findings.

- [BindingMT #7](https://git.uibcdf.org/MolI/bindingmt/issues/7) tracks
  Python 3.14 qualification. Its registry state is `authorized`.
  [PR #121](https://git.uibcdf.org/MolI/bindingmt/pulls/121) restores the
  generated Python 3.11 to 3.13 badge. The required source range still
  includes 3.14. Both checkers, the resource and example plan check,
  the index and two reporting tests passed on the PR commit and a fresh
  archive of it.
- [MembraneMT #1](https://git.uibcdf.org/MolI/membranemt/issues/1) still
  lacks the public policy, Python and license badges. Follow the
  [existing review](../pending_proposals/admit_membranemt_forgejo.md)
  before displaying those claims.

## Five missing callers

In disposable copies we added only the starter's
`.github/workflows/molsyssuite-policy.yml` and repeated the
[published registry check](../new_component_starter_kit.md#check-a-forgejo-admission-against-the-published-registry).
All five cleared `LATEST_POLICY`. LandscapeMT, T-Ruxy and Metabasis also
cleared `RELEASE_POLICY_GATE` and `RUFF_CI`. The trial workflows remain
unpublished. Each project still needs the three public badges above and
the work in its row.

| Tested owner source | Further findings after adding the caller |
| --- | --- |
| [LandscapeMT main](https://git.uibcdf.org/MolI/landscapemt/issues/2) | Role badge, sibling acquisition and Python matrix |
| [T-Ruxy PR #18](https://git.uibcdf.org/MolI/truxy/pulls/18) | Python matrix |
| [Metabasis PR #2](https://git.uibcdf.org/MolI/metabasis/pulls/2) | Python range, sibling acquisition, release version, Python matrix and Ruff configuration |
| [ModelMT PR #3](https://git.uibcdf.org/MolI/modelmt/pulls/3) | Role badge and first root manifest |
| [ProteinMT PR #2](https://git.uibcdf.org/MolI/proteinmt/pulls/2) | First root manifest |

For LandscapeMT use admission `ecb060dbf8bab087165dcea5561a13cf11defbcd`.
For the four December admissions use `20166aa343637df56fb214ebada4d941edb8f626`.
Generate the [starter](../new_component_starter_kit.md#generate-the-repository)
in an empty directory. Review its caller separately from the packaging,
native builds and dependency acquisition required by each owner.

The Python checks stop early on a missing manifest. When
[ModelMT](https://git.uibcdf.org/MolI/modelmt/issues/1) or
[ProteinMT](https://git.uibcdf.org/MolI/proteinmt/issues/1) publishes its
first manifest, record that commit, audit required dependencies and extras,
retire its missing-only exception and rerun the complete source check.
Both exceptions expire on 2027-01-31. They cover only manifest availability.

## Reproduction and scope

The [receipt](policy_review_17_20261227.json) identifies the verified tag,
every main commit, owner issue, policy job and workflow digest, the PR
commits and the trial inputs. The inventory used Git blobs from verified
Forgejo main revisions. The comparison substituted the nine candidate
trees. Run the first command on each set of exports.

```bash
python -B devtools/scripts/adoption_status.py "$exports" --check \
  --verify-published-policy --format json --receipt "$receipt"
python -B devtools/scripts/dependency_graph.py --check --workspace "$main_exports"
```

The main manifest audit passed. All ten selected repositories in the
comparison, including DepDigest, passed the strict caller and guide checks.
The same ten passed the frozen checker with `--skip-guide-content`, the live
checker with `--published-policy`, working instructions, reporting indexes
and Ruff 0.16.5 lint and format. We checked the eight existing dependency
route inventories with `--declared-only`. The PRs and TopoMT issue record
the commands. The eight caller PRs passed 25 focused tests.

The source reviews used Linux and Python 3.14.10 in `MolI_dev@3.14`.
Pytest Receptor used its named `molsyssuite@uibcdf_3.14` environment for
member checks. Serial checks used numerical thread limits without a
protected allocation. Peak demand remains unknown. Owner integration,
full suites, hosted jobs, installed packages and scientific qualification
remain outside these results. Recheck main after owner review.
