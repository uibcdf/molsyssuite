---
summary: Associate ArgDigest 0.18.0 on Forgejo with the existing consumer notices and staged dependency review.
issue: https://git.uibcdf.org/MolI/MolSysSuite/issues/157
status: resolved
opened: 2026-12-27
closed: 2026-12-28
verification: measured
area: [dependencies, distribution]
guard:
normative: devguide/release_notifications.md
blocked_by: []
supersedes: []
---

# ArgDigest 0.18.0 internal source notice

**Reported** on 27 December 2026 by [ArgDigest #42](https://git.uibcdf.org/MolI/argdigest/issues/42).
**Resolved** on 28 December for source notification and consumer routing.

## What

The annotated [Forgejo tag 0.18.0](https://git.uibcdf.org/MolI/argdigest/src/tag/0.18.0)
has object `e7999bdd8148a9d07448b82c29667c0b5d281f26` and target
[35b40ab](https://git.uibcdf.org/MolI/argdigest/commit/35b40ab21eac2a214711399fae8528d2b9cc6bfc).
Public Conda selection remains ArgDigest 0.17.1 and DepDigest 0.15.2.
The provider reported no 0.18.0 package publication, hosted Release or DOI.

## How

The [source receipt](../rollouts/source_review_157_159_20261228.json)
associates the tag with 18 verified [advance notices](argdigest_depdigest_evidence.md).
The 15 direct runtime constraints all allow 0.18.0. The other entries
cover PeptideMT test tooling and the AlloMT and MolSysSketcher guides.
The earlier review compared the constraints with 0.17.2. This check
uses the tagged version and the 28 December member snapshot.

## Why

The DepDigest floor increases from 0.11.0 to 0.12.0. PyUnitWizard's
[staged package workflow](https://git.uibcdf.org/MolI/pyunitwizard/src/commit/9438a918b25ea453e5ccfd63a9b161aa2bf9f1c7/.github/workflows/test_staged_conda_package.yaml)
still pins `uibcdf::argdigest=0.14.0=py_0` and `uibcdf::depdigest=0.11.0=py_2`.
Replacing only ArgDigest with 0.18.0 would violate its minimum. Keep
the historical pair together for the owner to review. The
[upgrade notes](https://git.uibcdf.org/MolI/argdigest/src/commit/35b40ab21eac2a214711399fae8528d2b9cc6bfc/devguide/0.18.0_release_notes_draft.md)
also cover omitted aliases, positional calls, configuration imports,
rule registration and unsuccessful audit and health exit codes.

## What is measured and what is assumed

Checked `git ls-remote origin 'refs/tags/0.18.0*'`, the local tag type
and peeled commit against the Forgejo tag API. The Release inventory
had no corresponding event. In the ArgDigest checkout, compare
`git rev-parse "$rev:argdigest"` and the SHA-256 of
`git show "$rev:standards/ARGDIGEST_GUIDE.md"` for `a088543`, the tag
and `6401c8d`. Both identities match across all three.

With the 23 available Python manifests at the recorded revisions,
`python devtools/scripts/dependency_graph.py --check --workspace "$workspace"`
passed. Parse `project.dependencies` with `packaging.requirements.Requirement`
and evaluate `requirement.specifier.contains("0.18.0")` for each direct
consumer. All 15 constraints match the [#153 inventory](../rollouts/argdigest_compatibility_153_20261227.json).
ProteinMT supplied no static package manifest at this snapshot.

In the tagged ArgDigest checkout, with the source roots from the
[joint checks](smonitor_diagnostic_handoff.md) first on the import path, run

```bash
python -B -m pytest --receptor=llm -q -p no:cacheprovider \
  tests/test_call_shape_errors.py tests/test_normalization_rules.py \
  tests/test_cli.py tests/test_config_file.py
```

All 59 passed with each of the two tested private SMonitor revisions.
The [provider's 578 tests per lane](https://git.uibcdf.org/MolI/argdigest/issues/42#issuecomment-19800)
cover source and an unpublished local wheel. The suite did not repeat
that full qualification.

## Alternatives and refuted paths

Reissuing all 18 notices would repeat existing owner discussions. The
receipt keeps each original comment linked to the immutable target.
Only the staged pair needs a specific dependency decision here.

## Scope and exclusions

This is a source notice under the [release policy](../release_notifications.md).
Constraint checks leave solver, scientific and installed behavior open.
Keep [guide delivery](https://git.uibcdf.org/MolI/MolSysSuite/issues/151)
and [direct platform consumers including Praxis](https://git.uibcdf.org/MolI/MolI/issues/112#issuecomment-19922)
with their respective owners.

## Acceptance criteria

The source identity, 18 owner links, constraints, guide disposition,
public baseline and remaining package work are recorded. Update
[#157](https://git.uibcdf.org/MolI/MolSysSuite/issues/157) for a later
package event and verify the actual artifact separately.

## Local implementation issues

[PyUnitWizard #5](https://git.uibcdf.org/MolI/pyunitwizard/issues/5#issuecomment-19453)
owns the staged pair review. [ArgDigest #42](https://git.uibcdf.org/MolI/argdigest/issues/42)
owns staged Conda and platform qualification.

## Dependencies and risks

The shared environment and all consumer requirements remain unchanged.
Accepting a source tag does not authorize a version bump.

## Provenance

28 December 2026 on Ixtlilton, Linux x86_64, `MolI_dev@3.14`, Python
3.14.10, packaging 26.3, pytest 9.2.0. The member main snapshot spans
23:20:05–23:20:09 CDMX. The pair also matched at `9438a91`. Private
copies ran serially with single-CPU affinity and native thread limits.
No protected allocation or peak measurement.
