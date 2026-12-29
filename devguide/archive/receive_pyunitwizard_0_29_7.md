---
summary: Verify PyUnitWizard 0.29.7 on both Git hosts and identify the older quantities scale error.
issue: https://git.uibcdf.org/MolI/MolSysSuite/issues/161
status: resolved
opened: 2026-12-29
closed: 2026-12-29
verification: measured
area: [quantities, compatibility, distribution]
guard:
normative: devguide/release_notifications.md
blocked_by: []
supersedes: []
---

# PyUnitWizard 0.29.7 source notice

On 29 December 2026 the suite verified the common source tag announced in
[PyUnitWizard #111](https://git.uibcdf.org/MolI/pyunitwizard/issues/111).
The maintainer's clarification includes public clients. The original tag
message remains unchanged. The owner reported a source release only.
Keep any later package or channel event for this version in
[MolSysSuite #161](https://git.uibcdf.org/MolI/MolSysSuite/issues/161).

**Check older measurements before reuse** if a client supplied values
and units separately with `form="quantities"`. Compare them to the original
inputs with an explicit target unit. A physically incorrect magnitude can
have the correct dimensions. Upgrading the provider cannot repair a saved
value. Avoid rescaling historical data without evidence of its input path.

## Source and package decisions

At 15:26 CDMX [Forgejo](https://git.uibcdf.org/MolI/pyunitwizard/src/tag/0.29.7)
and [GitHub](https://github.com/uibcdf/pyunitwizard/tree/0.29.7) advertised
the same annotated object `cb7ef543a7dab479b85a376121c8a654bd59a7f8`
and target `9438a918b25ea453e5ccfd63a9b161aa2bf9f1c7`. The target adds
only developer records to the [tested provider revision](https://git.uibcdf.org/MolI/pyunitwizard/commit/8d8d5e9fb11cb93ffe1ed536bcf781777c972047).
The package tree is identical. In a fetched PyUnitWizard clone run

```bash
git ls-remote --tags origin refs/tags/0.29.7 'refs/tags/0.29.7^{}'
git ls-remote --tags https://github.com/uibcdf/pyunitwizard.git refs/tags/0.29.7 'refs/tags/0.29.7^{}'
git diff --name-only 8d8d5e9 0.29.7
git diff --exit-code 0.29.5 0.29.7 -- pyproject.toml devtools/conda-build/meta.yaml
git show 0.29.7:standards/PYUNITWIZARD_GUIDE.md | sha256sum
```

The manifest and recipe are unchanged. The guide matches `3c23d7c` and
all 12 prior review deliveries. No fresh synchronization, dependency
floor or package selection follows from this event. The [consumer review](../pending_proposals/pyunitwizard_unit_boundaries.md#receiving-the-0297-source)
continues under [#160](https://git.uibcdf.org/MolI/MolSysSuite/issues/160).
The provider owns publication. [MolI #114](https://git.uibcdf.org/MolI/MolI/issues/114)
retains direct platform consumers.

## Scale and registry controls

The [suite probe](../../devtools/probes/quantity_boundaries.py) alternated
two independent Pint registries with the managed one. MolSysMT recovered
the expected signed charge counts in selection order. The second check
compared a synthetic array with its independently scaled SI values before
handing it to MolSysMT, then read the coordinates back in nm. Both checks
ran under nm/ps/elementary charge and pm/fs/coulomb policies.

| Provider input | Charge counts | Pint lengths | quantities lengths |
| --- | --- | --- | --- |
| Source 0.29.7 | 2 passed | 2 passed | 2 passed |
| Source 0.29.6 | 2 passed | 2 passed | 2 failed |
| Source 0.29.5 | 2 passed | 2 passed | 2 failed |
| Public Conda 0.29.5 py_0 payload | 2 passed | 2 passed | 2 failed |

The six failures reproduced [PyUnitWizard #110](https://git.uibcdf.org/MolI/pyunitwizard/issues/110)
before MolSysMT received the array. The first value was 2 m instead of
2 × 10⁻⁹ m. These controls say nothing about the origin of an existing
dataset. The [review of tracked Python files](../pending_proposals/pyunitwizard_unit_boundaries.md#optional-quantities-backend)
found no direct selection of this backend.

## Reproduction and limits

The [revisions, digests and test results](../rollouts/pyunitwizard_0297_161_20261229.json)
cover Ixtlilton, Linux x86_64, `MolI_dev@3.14`, CPython 3.14.10,
pytest 9.2.0, Pint 0.25.3, quantities 0.17.0 and NumPy 2.5.5.
Use a private checkout at the recorded MolSysMT revision and a fresh
interpreter per provider input. Generate ignored version files with
`python -B -m versioningit --write .` in source copies. The probe used
an existing MolSysMT extension with the recorded digest. It makes no
claim about the build provenance of that extension.

Verify the [previously received public file](receive_pyunitwizard_0_29_5.md)
from the suite checkout. Use a private directory for `scratch`.

```bash
python -B devtools/scripts/verify_public_conda.py --owner uibcdf \
  --package pyunitwizard --version 0.29.5 --subdir noarch \
  --filename pyunitwizard-0.29.5-py_0.tar.bz2 \
  --sha256 4f348207721f7f57400d697506c9149e9a6733e4ff010ce82b915731b00ecac7 \
  --output "$scratch/public.json" --attempts 1 --interval 1
```

The verifier confirmed the main label and solver index. The downloaded
98,829 bytes matched the SHA-256 above. For that run use the extracted
`site-packages` as `provider`. For the others use the checkout root.
Place the optional backend in `extras`. Exclude conflicting editable
finders and verify the imported module paths in every process.

```bash
PYTHONPATH="$provider:$molsysmt:$extras" python -B -m pytest \
  --receptor=llm -p no:cacheprovider -q devtools/probes/quantity_boundaries.py
```

These focused checks ran serially with one CPU, one native thread per
library, private reports and a 68 s timeout per command. Peak memory was
unmeasured. The payload check used the shared interpreter with private
imports. It provides no fresh Conda solve, full suite or 0.29.7 package
qualification.
