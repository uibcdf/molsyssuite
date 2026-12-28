---
summary: Qualify the Forgejo admission check for MembraneMT and account for pending hosted badges.
issue: https://git.uibcdf.org/MolI/MolSysSuite/issues/135
status: partial
opened: 2026-12-27
closed:
verification: measured
area: [admission, governance, policy-adoption]
guard: tests/test_suite_policy.py::ImmutableAdmissionTests::test_published_check_isolates_admission_and_keeps_badge_findings
normative: devguide/new_component_starter_kit.md
blocked_by: []
supersedes: []
---

# MembraneMT admission through Forgejo

## What and why

[Central admission](https://git.uibcdf.org/MolI/MolSysSuite/pulls/136)
registered MembraneMT as an active, incubating primary scientific component.
The published policy predates that registration. Its checker accepts only
historical GitHub origins for the separate admission, so a Forgejo owner
could not tell whether the published rules accepted the new member.

## How to reproduce

Follow the [published registry procedure](../new_component_starter_kit.md#check-a-forgejo-admission-against-the-published-registry)
from an up-to-date central checkout. Compare the same inputs with the
archived checker and its documented `--skip-guide-content` option. For the
live check, omit both admission arguments once to verify that membership
actually depends on the admission. Retain the exact tag, admission, member
and checker commits with the results.

## Measurements and alternatives

On 27 December 2026 on Ixtlilton, Linux x86_64, Python 3.14.10 in
`MolI_dev@3.14`, PyYAML 6.0.3 and Ruff 0.16.5, the [three-member comparison](../rollouts/component_admissions_20261227.md#published-registry-checks)
reproduced the archived origin failure. The live registry already lists
MembraneMT, so running the ordinary checker alone cannot exercise the
separate admission. The published registry check returned `UNREGISTERED`
without the admission and three badge findings with it.

## Acceptance and follow-up

- [x] Verify the registered classification, canonical guide and declared
  admission against the published registry from the official Forgejo origin.
- [x] Reject mismatched tags and workflow inputs. Keep public badge findings
  visible and distinguish generated projects from owner revisions.
- [ ] Resolve the [three public badge findings](../repository_badges.md#forgejo-admission-review)
  through verified surfaces or a centrally reviewed policy decision.
- [ ] Record an executed conformance result on the authorized route with its
  exact sources and scope. Preserve the historical result of `policy-v1.6.0`.

[MembraneMT #1](https://git.uibcdf.org/MolI/membranemt/issues/1) owns package,
test and installed evidence. Membership and source checks convey no
scientific validation or public distribution status.
