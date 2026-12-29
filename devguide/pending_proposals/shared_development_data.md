---
summary: Adopt MolI shared development data rules and verify member workflows from clean checkouts.
issue: https://git.uibcdf.org/MolI/MolSysSuite/issues/158
status: partial
opened: 2026-12-27
closed:
verification: measured
area: [governance, development]
guard: tests/test_development_data.py::DevelopmentDataTests::test_member_coverage_tracks_admissions_and_removals
normative: devguide/temporary_resources.md
blocked_by: []
supersedes: []
---

# Shared development data and temporary work

**Reported** on 27 December 2026 through [MolI #98](https://git.uibcdf.org/MolI/MolI/issues/98#issuecomment-19913).
**Partial** on 28 December. The suite adopted the procedure and reviewed
26 members. Independent use and recovery evidence remain incomplete.

## What

Use the [suite procedure](../temporary_resources.md#shared-development-data)
for reusable developer inputs, private working copies and retained outputs.
Each component owns its instructions and records. MolSysSuite reviews
the evidence and reports exceptions to the [platform rollout](https://git.uibcdf.org/MolI/MolI/issues/73).

## How

The [inventory](../development_data.toml) links a reviewed workflow at a
specific revision for every member. Fifteen use tracked or generated inputs
in that scope. Each has a trigger for renewed review. Eleven have an
external supplier or retained inputs and an owner thread. For example,
ProteinMT's offline reader uses a tracked file. Checking the original
inputs would require a separate review.

The [starter](../new_component_starter_kit.md) includes this decision at
admission. `python devtools/scripts/validate_governance.py` checks the
inventory against `suite.toml` offline. It cannot establish access,
coverage beyond the recorded workflow or reproducibility.

## Why

A clean checkout can expose a hidden dependency on a local directory.
Teams also need to distinguish access to the working copy from recovery
after data loss. A checksum of a migration manifest alone leaves every
referenced input unchecked.

## What is measured and what is assumed

The [28 December receipt](../rollouts/development_data_158_20261228.json)
records revisions, bytes, SHA-256 values, input counts and the scope of
each check. On Ixtlilton, read the owner files with `git show "$rev:$path"`
from the recorded commits. For AlloMT, first verify `SHA256SUMS` against
the digest in the archived owner record. For each inventory, reject
absolute, escaping or repeated paths and resolve files inside the
supplier's `local_data/`. Compare `hashlib.file_digest(stream, "sha256")`
with each expected digest. Count paths even when content repeats.

| Owner record | Verified on the working store | Remaining check |
| --- | --- | --- |
| [MolSysMT](https://git.uibcdf.org/MolI/MolI/issues/88) | 56 checksum lists. The two under `validation/` also matched 47 and 1 payloads. | Select a documented consumer and confirm its inputs. |
| [MolSysSketcher](https://git.uibcdf.org/MolI/MolI/issues/94) | 176 listed paths | Repeat the application check with the selected fixture. |
| [AlloMT](https://git.uibcdf.org/MolI/MolI/issues/95) | 193 listed paths | Identify the panel and run its documented check. |
| [MolSysViewer](https://git.uibcdf.org/MolI/MolI/issues/97) | 189 paths including 175 checksum lists | Check the selected nested payloads and run the consumer. |
| [PharmacophoreMT](https://git.uibcdf.org/MolI/MolI/issues/90), [BindingMT](https://git.uibcdf.org/MolI/MolI/issues/91), [TopoMT](https://git.uibcdf.org/MolI/MolI/issues/96) | Four migration files with owner digests, respectively one, one and two | Pin and verify a usable input, then exercise the consumer. |
| [OpenCASTp](https://git.uibcdf.org/MolI/MolI/issues/92) and [T-Ruxy](https://git.uibcdf.org/MolI/truxy/issues/17) | Four supplier inputs and eight prepared packets matched the pinned records below. | Confirm the native consumer result independently. Keep the broader migration and the TopoMT trial separate. |

The first four rows cover 614 listed paths, including 231 checksum lists.
The 48 selected MolSysMT payloads were checked separately. The four
migration files are outside both counts.

### T-Ruxy and OpenCASTp

The [T-Ruxy evaluation](https://git.uibcdf.org/MolI/truxy/src/commit/e10fc89b18635f81235de04196469681db85ae2a/devguide/evaluation.md#L114)
identifies the four cases. OpenCASTp's [screen records](https://git.uibcdf.org/MolI/opencastp/src/commit/078140c192286741a81726db97151a5cad779c09/devguide/artifacts/hidden_sites_2026_12_14.jsonl#L4)
pin the relative paths and input SHA-256 values independently of the
migration receipt. Use lines 4, 5, 9 and 10 for 2HGR, 5CNA, IH and QN.
Verify each original and its private copy before opening the arrays.

In clean checkouts of both revisions, a temporary Python module used
only `digest` from `benchmarks/topology.py` and lines 117–133 of
[the replay function](https://git.uibcdf.org/MolI/truxy/src/commit/e10fc89b18635f81235de04196469681db85ae2a/benchmarks/oracles.py#L117).
With NumPy 2.5.5, call `replay(oracle, case, private_copy)` for each
case using the [tracked oracle](https://git.uibcdf.org/MolI/opencastp/src/commit/078140c192286741a81726db97151a5cad779c09/devguide/artifacts/powertet_oracle_2026_12_15.jsonl).
The four files totaled 3,950,704 bytes. The eight plain and weighted
packet digests matched. All four input hashes remained unchanged.
These additional checks stop before the native call. They establish
input identity only. Geometry and the full oracle run remain with the owner.

### PeptideMT

Use the [owner locator](https://git.uibcdf.org/MolI/peptidemt/src/commit/f2a0d160b8c7d7b42e03df7ce2535a23f46eab28/devguide/peptide_evidence_distribution.md#L185)
and the archive digest in the receipt. With MolI `90b5e912` run

```bash
python -I -B devtools/scripts/check_development_input.py --root "$site_root" \
  --repository peptidemt --path "$relative_path" --bytes 824103 --sha256 "$expected"
```

The verifier rejected a missing path, wrong size and wrong hash. All
four ZIP members passed `ZipFile.testzip()`. Copy only the SQLite member
to private scratch and verify its 7,188,480 bytes and digest. In a clean
PeptideMT `f2a0d160` checkout, the imported `src` reader opened it with
`evidence.open_snapshot(private_copy, expected_id=logical_id)`. The ID
matched. A missing file and an incorrect ID raised `EvidenceSnapshotError`.
Both file hashes remained unchanged. This check queried no scientific records.

### ModelMT

At [ModelMT 9736e16](https://git.uibcdf.org/MolI/modelmt/src/commit/9736e16e00ac5bf6f90634aef6b48584b0ee5a4a/devguide/evidence/README.md),
check Sabueso's three files against `PINS` in `offline_support.py`.
Copy the verified files to private scratch and check them again.
The inputs totaled 364,570 bytes. Verify the tracked MolSysMT `1tcd.pdb`
separately. From the clean ModelMT checkout run

```bash
MODELMT_SAMPLE="$private_copy" python -B devguide/evidence/replay_offline.py
```

Six checks passed with zero blocked attempts. The isolated run verified
the imported Python sources and used an existing MolSysMT extension.
The receipt identifies the binary by digest. Build provenance and a
fresh predictor run are outside this measurement. Both consumer
checkouts remained clean.

## Alternatives and refuted paths

An ignored link in a personal checkout cannot tell another developer
which revision to use. The supplier's recorded locator and digest work
with a private copy and preserve the supplier's ownership. A second
suite data store would duplicate that responsibility.

## Scope and exclusions

This covers development use. Keep [archival decisions](https://git.uibcdf.org/MolI/MolSysSuite/issues/112),
[cleanup](https://git.uibcdf.org/MolI/MolSysSuite/issues/10) and the
[Git workflow](https://git.uibcdf.org/MolI/MolSysSuite/issues/108) separate.
No data, credentials or workstation-specific access paths belong in this inventory.

## Acceptance criteria

- Keep all current members covered, including newly admitted members.
- For each shared workflow, confirm owner instructions and an independent
  developer's clean-checkout result or record a reviewed exception. Include
  the input identity, source, environment, command, outcome, limits and cleanup.
- For material requiring recovery, link a verified deposit and restoration
  or an explicit pending decision with an owner. Report back to MolI #73.

## Local implementation issues

The table and inventory route the outstanding checks. [PeptideMT](https://git.uibcdf.org/MolI/MolI/issues/93)
and [ModelMT](https://git.uibcdf.org/MolI/modelmt/issues/1) have consumer
results above. Ask a second developer to confirm access and replay.
ModelMT and T-Ruxy should link the supplier route from their contributor
instructions. Member teams maintain their own tools and fixtures.

## Dependencies and risks

Access depends on site authorization. Keep restricted evidence with the
owner. Use the [infrastructure record](https://git.uibcdf.org/MolI/MolI-Infraestructura/issues/2)
for storage and recovery questions. No restoration was attempted.

## Provenance

28 December 2026, Ixtlilton, Linux x86_64, `MolI_dev@3.14`, CPython 3.14.10,
pytest 9.2.0. The [source snapshot](../rollouts/source_review_157_159_20261228.json)
fixes the 26 member revisions. Checks used private scratch and serial
execution with one CPU and native thread limits. No protected allocation
or peak resource measurement. An agent replay establishes an observed
result on this host. Independent developer confirmation remains open.
