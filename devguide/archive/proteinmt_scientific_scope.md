---
summary: Assign standalone protein inference and general protein design to ProteinMT.
issue: https://git.uibcdf.org/MolI/MolSysSuite/issues/145
status: resolved
opened: 2026-12-15
closed: 2026-12-28
verification: measured
area: [governance, ownership]
guard:
normative: devguide/member_classification.md
blocked_by: []
supersedes: []
---

# Scientific responsibilities for protein inference

## Decision and alternatives

Two uses remain useful without a design step. A Praxis reader reopened
two saved predictions with the same displayed identifier and term while
retaining their different evidence. It also distinguished two assay
endpoints for the same sequence. The [comparison of possible owners](https://git.uibcdf.org/MolI/proteinmt/src/commit/0b56c8602e88171e16e6b5d0641393984a907cf4/devguide/charter.md)
shows the gap in the existing specialist roles. ProteinDesignMT would
leave both uses without an owner. A general design component would
duplicate part of PeptideMT's remit.

Under the [classification rules](../member_classification.md), these
independent questions justify a primary scientific component. ProteinMT
owns interpretation and task validation. PeptideMT keeps peptide function
and design, including target-directed binders. BindingMT keeps association
of specified partners. MolSysMT keeps correspondence, edits and its existing
[single-chain proposal](https://git.uibcdf.org/MolI/molsysmt/issues/755).
[ModelMT](../rollouts/component_admissions_20261227.md#modelmt) owns
structural prediction and model assessment. Sabueso keeps retrieval and
Praxis keeps study methodology.

Use the [documented exchanges](https://git.uibcdf.org/MolI/proteinmt/src/commit/0b56c8602e88171e16e6b5d0641393984a907cf4/devguide/integration_with_molsyssuite.md#dependency-direction).
Saved results must remain readable without a prediction engine or a
reverse dependency from a specialist. Any optional provider needs its
own scope and validation review. [Registration](admit_proteinmt.md)
was a separate decision.

## Evidence and limits

On 28 December, the [pinned offline replay](https://git.uibcdf.org/MolI/proteinmt/src/commit/0b56c8602e88171e16e6b5d0641393984a907cf4/devguide/evidence/README.md)
passed all 15 cases on Ixtlilton, Linux x86_64, Python 3.14.10 in
`MolI_dev@3.14`. Export ProteinMT `0b56c86` and Praxis
`34f6c23ef485d294a06fc2aaba0aa5e8609cad85`, verify the imported Praxis
path and run from the ProteinMT export with that Praxis `src` on `PYTHONPATH`.

```bash
python -B -m pytest --receptor=llm -p no:cacheprovider --basetemp="$scratch/cases" devguide/evidence/test_replay.py
```

The reader rejected changed occurrence associations and preserved
missing values, zero, coverage and provenance. The fixtures establish
that a separate consumer can recover these distinctions. Independent
production demand and predictive accuracy remain unmeasured.
