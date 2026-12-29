# New component starter kit

TypeScript-first members use the consumed `typescript-package` capability and
`devtools/scripts/bootstrap_typescript.py`, with the same published-policy and
separate-admission authority. See [the TypeScript profile](typescript_policy.md)
and [generic-resource artifact boundary](generic_resource_conda.md). The initial
feature is policy-v1.6.0; older frozen vocabularies cannot admit that capability.
The scaffold has ESM/declarations, native Node tests, a pinned public tool lock,
static Node reporting guards and administrative Python tooling, without a Python
package/runtime. Generate an empty stage, run npm ci and explicitly normalize
new rendered source with npm run format before its native checks. The sections
below describing pyproject/Ruff/pytest/environment files apply to the Python mold.

This guide defines how a new MolSysSuite component begins as a suite member instead of
acquiring shared conventions later. The executable template lives under
`devtools/templates/python_component/` and is instantiated by
`devtools/scripts/bootstrap_component.py`.

Under #201, the official CLI resolves the latest published policy before writing
and requires agreement with the central declared target. For internal work, run
from the official `MolI/MolSysSuite` Forgejo checkout. The generator reads policy
tags from that checkout's `origin`. Both generators compare the local tag object
and its underlying commit with the published identities before writing. Fetch
central `main` and the published policy tag before generation. The explicit
`--offline-policy-target` option is for offline fixtures; it does not establish
latest-publication evidence. Library-level generation follows its supplied
registry and retains that narrower scope. Existing immutable snapshots are not
rewritten, and admission alone does not require a policy release.

The generated component-facing guide carries the prospective macOS Apple Silicon
boundary. New components must not add Intel macOS runners or publication targets,
or claim arm64 compatibility without their own installed/runtime evidence. Use
the [shared support policy](python_ci_policy.md#platforms-and-experimental-versions).

## Mandatory common layer and local instructions

The official mold creates `MOLSYSSUITE_GUIDE.md`, the root mandatory scoped-
precedence entry and local `devguide/AGENTS.md` from the first source commit.
The common guide owns the applicable full policy set; keep scientific/product
contracts, local commands and directory conventions in owner-local instructions.
No second global AGENTS file or private template is needed. Common entry and
root/nested target checks use the same `agent_instructions` implementation as
live component audits. The actual canonical guide and registered integration
relationships remain governed by the official synchronizer and inventories.

At admission, register the component and applicable guide/tool relationships in
`suite.toml`, generate into an empty stage and review integration into any existing
repository. Then inspect the real dependency manifests, receive its applicable
CI/environment/tooling evidence and reconcile conflicting local instructions.
Record non-applicability without installing unused dependencies. Source generation,
notice delivery, guide bytes and executed/scientific/public admission are distinct.
Preserve authorizations, local scientific gates and justified special conditions.

For routine work use the named shared environment once the source is authorized
and jointly received in its registry-derived profile. Generated member YAMLs
are CI/bootstrap and clean qualification fixtures, including before shared
receiving; they do not require a second daily environment for an eligible source.
All-member separation and semantic review are tracked in uibcdf/molsyssuite#149.

## Admission before generation

Start with a central proposal describing the component's purpose, owner, relationship to
existing members, role, membership, maturity, development mode and required capabilities.
Add the accepted component to
`suite.toml` before generating its repository. Registration makes applicability explicit
and lets the central conformance checker distinguish a member from an unrelated project.

In the same change, add the member's [development data review](development_data.toml).
Record the first workflow, its owner record and either the reason tracked
or generated fixtures suffice with a review trigger, or the shared-input
follow-up issue. The admission proposal can serve as the initial record
before generation. Follow the [clean checkout procedure](temporary_resources.md#repeat-a-shared-input-check)
before accepting shared-input evidence.

Add the member to the [Recorda review inventory](recorda_reviews.toml).
Identify the first public decision, its owner and any delegated operation.
For a design-only or supporting role, record the reason and the change
that would require another review. Link the admission issue until the
component has its own workflow and verification record.

Do not use the kit to create a second implementation of a capability already owned by a
member without first resolving ownership in the proposal.

## Immutable policy and separate admission

From `policy-v1.5.5`, an admission after a policy snapshot can use an optional
`admission_sha` without publishing new engineering rules for that admission.
Publish the accepted member registration in central `main`, retain its full
lowercase 40-character commit, and fetch central history and the policy tag
before generation. The generator verifies the published policy registry before
writing files. If the member is absent, supply the admission commit:

```bash
python devtools/scripts/bootstrap_component.py ../newcomponent \
  --repository uibcdf/newcomponent --description "Component purpose" \
  --admission-sha FULL_PUBLISHED_CENTRAL_COMMIT
```

The generated reusable-workflow call retains the policy version and adds:

```yaml
    with:
      admission_sha: FULL_PUBLISHED_CENTRAL_COMMIT
```

The gate reads committed registry data from that exact central commit, verifies
central `main` ancestry, and imports only the requested missing member's `name`,
`repository`, `role`, `membership`, `maturity`, `development-mode` and `capabilities`.
Those values must fit the frozen policy's vocabulary and unique identity.
Existing registrations are preserved. Policies, exceptions, reviews, guide
relationships, unrelated admissions, Zenodo overrides and code from admission
are never loaded. Normal callers without this input retain their frozen route.

Use the frozen defaults for a new member. Conditions needing a different
vocabulary, special profile or exception require the existing reviewed policy
mechanism; an admission commit cannot override it. Old gate versions lack this
input: adopt a published feature version before using it, without moving old tags
or imposing a migration on existing callers. Source changes and scientific
qualification remain owned by the component. Tracking: uibcdf/molsyssuite#73.

For an offline local check with the same frozen provider clone:

```bash
python /path/to/frozen/policy/devtools/scripts/check_repository.py ../newcomponent \
  --repository uibcdf/newcomponent --admission-root /path/to/central/clone \
  --admission-sha FULL_PUBLISHED_CENTRAL_COMMIT --skip-guide-content
```

Byte-identical live guides remain checked by their separate synchronization
route. The admission input does not add new guide consumers to an old snapshot.
Register and distribute those relationships centrally at admission as usual.

### Check a Forgejo admission against the published registry

For [MolSysSuite #135](https://git.uibcdf.org/MolI/MolSysSuite/issues/135),
run the current checker from the official central checkout. Refresh
`origin/main` and the published tag first. Use the exact admission commit
reviewed for this member. For example, to inspect MembraneMT, run

```bash
python -B devtools/scripts/check_repository.py ../membranemt \
  --repository uibcdf/membranemt --published-policy --admission-root . \
  --admission-sha e0685579f48ba90cfea17d23f1df297fd62957cc
```

The live checker queries the central origin, verifies the release, tag
object and underlying commit, then loads only the committed registry data
from the tagged revision. The admission contributes one member as described
above. Each policy job must pass the supplied commit through
`with.admission_sha`. A different descendant that also lists the member
cannot stand in for that input. For members already in the snapshot with
no separate admission, omit both admission arguments.

The default check uses the working registry, which may already list a
recent admission. Use `--published-policy` to test the separate admission
path. Guide contents still use today's canonical source unless delegated
to the guide guard. Both modes keep the [README checks](repository_badges.md#forgejo-admission-review).
Exit 0 means the selected source checks passed. Exit 1 reports findings.
Exit 2 with `POLICY_TARGET` means the published registry could not be
verified. Check the official origin and tag identities before retrying.
The `--json` output remains a list of findings.

Record the checker commit, tag and member revisions with the results.
The [December comparison](rollouts/component_admissions_20261227.md#published-registry-checks)
shows the distinction from executing the archived `policy-v1.6.0` checker,
which only recognizes historical GitHub origins. Keep the Forgejo origin,
the immutable tag and the hosted workflow intact.

## Generate the repository

From a MolSysSuite checkout, run:

```bash
python devtools/scripts/bootstrap_component.py ../newcomponent \
  --repository uibcdf/newcomponent \
  --description "One sentence describing the component"
```

The command refuses unregistered repositories and non-empty destinations. It
derives the import name from the registered component name unless you supply
`--package`. The generator rejects names that collide with existing starter
directories such as `tests`, `devtools` or `devguide` before creating files.

The generated baseline contains:

- package metadata, Git-derived release parsing and Ruff settings generated from the
  [MolSysSuite member policies](README.md) and values in `suite.toml`;
- SPDX license metadata, an explicit `LICENSE` payload retaining the seed's MIT
  notice, and a qualified `setuptools>=77.0.3` floor aligned with both generated
  Conda fixture profiles; follow [license metadata receiving](python_license_metadata.md)
  and review actual project/author/third-party notices before release;
- a Python 3.14 local development environment generated from the routine
  development version, with compatibility tests retained for every supported
  minor;
- routine and full Python CI lanes generated from the MolSysSuite Python baseline,
  using committed Conda test and development environments with the `uibcdf` and
  `conda-forge` channels, plus independent Ruff format and lint gates and the exact
  published `pytest-receptor==1.1.0` tool pin;
- the canonical `MOLSYSSUITE_GUIDE.md` and an `AGENTS.md` that requires it and
  explicitly routes modular reusable tool design to its canonical section;
- the root mandatory entry delegates the version-only GitHub Release title
  action to the canonical guide; `devguide/release_titles.md` provides local
  release guidance. Public titles are exactly `X.Y.Z`, matching canonical tags,
  with descriptions in release notes;
- the same common entry delegates release/package-publication notices through
  the guide to [the central policy and template](release_notifications.md),
  including source-only releases and later package versions/builds/routes;
- a scoped `devguide/AGENTS.md` that points to the root instructions and the
  local reporting protocol, distinguishes active queues from archive/history,
  and is present in the generated repository from its first commit;
- a discoverable local `devguide/discussions.md` upkeep outline, preserving the
  three mandatory categories, individually optional resource suggestions and
  repository-specific labels/forms without claiming GitHub configuration;
- an explicit Ruff exclusion for that synchronized guide, leaving canonical and local
  documentation under the repository's own formatter;
- pending bug and proposal queues, a permanent archive, report template, generated
  indexes and an offline lifecycle validator;
- the importable Python package at the repository root, an installed import smoke
  test, a README and a Git ignore baseline.

For an import name of `example`, the package starts at `example/__init__.py`.
Setuptools includes that package and its regular subpackages. Both generated
CI test jobs install the project with `python -m pip install --no-deps
--no-build-isolation .` and run `python -P -m pytest --receptor=ci`. The
`-P` flag keeps Python from prepending the checkout to the import path.
Keep the checkout off `PYTHONPATH` during that check. The local editable
workflow remains available for development. Existing members keep their
chosen source layout.

The generated `devguide/optional_engine_review.md` worksheet links the
[optional engine integration contract](optional_engine_integration.md). Use it
when introducing an optional library, executable, service or saved-result adapter.
It records route-specific requirements, result boundaries, evidence and bounded
exceptions without installing unused engines or imposing a component layout.

This is a minimum for a component with no required runtime dependencies. When adding
one, use the general `provider>=X` runtime rule with an API-supported floor;
a component-specific ceiling/exclusion requires a justified incompatibility and
owning evidence/reassessment condition. Preserve native/optional-provider limits,
separate exact qualification/tool pins and Python support. Follow
[the runtime bound policy](python_distribution_policy.md#runtime-dependency-version-bounds).
Keep `project.dependencies`, the Conda test and development environments, and
the future recipe's run requirements aligned. Verify an installed import on every
claimed Python lane. A temporary full-commit source install for an unpublished
sibling can support tests but cannot establish a public installation route. Follow
the inherited [distribution contract](python_distribution_policy.md) and the
suite's [CI dependency resolution](ci_dependency_resolution.md) rule. Scientific
validation, documentation and UI tests are added according to the component's risks.

For a component introducing JavaScript panels or a scientific addon, the generated
`devguide/frontend_dom_review.md` worksheet routes to the
[optional frontend DOM-test pattern](frontend_dom_tests.md). It covers production
module identity, backend fixture drift, isolated context cleanup, actual execution
and remaining comm/browser/scientific gates. The default starter installs no Node
tools and creates no active frontend workflow. Existing qualified routes retain
their owner profiles; the example is not a common library/version mandate.

## Scoped iteration after bootstrap

The generated root instructions select local checks by changed code, inputs and
scope and route authorized internal pushes through the
[CI checkpoint policy](python_ci_policy.md#direct-push-decisions-and-validation-checkpoints).
Prose changes require their applicable governance checks; executable or
integration changes require relevant tests, with broader validation when needed.
Reusable local results retain only their tested scope. Full PR, admission and
release gates remain mandatory, including when the authorized manual route
qualifies an exact original producer and installed artifact. Generate from the
accepted immutable central source commit to obtain these instructions; existing
policy tags and member workflow pins are not moved by this clarification.
The initial qualification below remains necessary before admission claims.

## First-commit checklist

During the automation pause, follow MolI's [interim Linux validation
procedure](https://git.uibcdf.org/MolI/MolI/src/branch/main/devguide/policies/interim_linux_validation_and_conda.md).
Preserve the generated workflows and defer the hosted runs in step 5.
Record the manual result and outstanding checks in the owning Forgejo thread.

1. Run `python devtools/devguide_index.py --check` and
   `python -m pytest --receptor=llm` in the inherited routine Python version.
2. Run `ruff check .` and `ruff format --check .`.
3. From MolSysSuite, run `python devtools/scripts/check_repository.py <path>
   --repository uibcdf/<repository>`.
   For a separate admission also [check the published registry](#check-a-forgejo-admission-against-the-published-registry).
   Repeat this check whenever `project.dependencies` changes.
   Review the [data inventory](temporary_resources.md#maintain-member-coverage)
   against the first actual tests. Link any shared input workflow from
   the component instructions and developer guide.
   Verify the [Recorda review](recorda_review.md) against the actual public API.
   Check the local instruction link and the owner's evidence or open gap.
   A generated worksheet alone provides no execution evidence.
4. Replace the generated README description with a concrete purpose and initial public
   boundary; document any intentional policy exception with an issue and expiry.
5. Create the remote repository, protect `main` and enable the CI workflow. Stagger the
   generated cron minute, confirm the routine push/PR gate, manually dispatch the
   full matrix and confirm every supported minor passes before counting its schedule
   as evidence. Follow the [Python CI lane policy](python_ci_policy.md) thereafter.
   Enable Discussions with the common Announcements/Q&A/Ideas names, slugs and
   actual formats, record triage/durable destinations and preserve any existing
   content. Follow [the Discussions policy](github_discussions.md); generation
   of source files does not configure GitHub or verify UI-only formats.
6. Before public distribution, add `devtools/conda-build/` with a recipe whose run
   dependencies match `pyproject.toml`, and a reviewed workflow invoking
   a reviewed pinned `uibcdf/action-build-and-upload-conda-packages`. Follow the
   [Conda publication contract](conda_publication_policy.md): classify the artifact
   profile, commit the pre-tag route plan and adopt the lightweight publication
   guard plus common independent verifier (or a documented tested equivalent).
   Build and test the exact candidate;
   verify clean installation from the public channel before adding user installation
   claims. Follow the [member credential-access contract](python_distribution_policy.md#conda-publication-credential-access):
   request selected-repository access through the owning issue to Diego, record
   the trusted publisher/events/environments and administrator disposition, and
   verify presence-only readiness in that context before the authorized upload.
   The canonical secret is `ANACONDA_UIBCDF_TOKEN`; the shared reusable publisher
   keeps its explicit `ANACONDA_TOKEN` input mapping. Keep credential values out
   of the repository and retained evidence. A grant or successful build alone
   does not establish release authorization or public delivery.
7. Confirm that the initial public version and tag satisfy the MolSysSuite release
   policy; use staging for candidate evidence. Record this member's distribution
   review in `suite.toml` and its issue.
8. Add any coordinated rollout or compatibility work to its owning central issue.
9. When optional-engine boundaries exist, complete the generated review worksheet
   or a documented local equivalent and link the member ecosystem review. Separate
   absence guards, installed-engine evidence and live service checks. Verify the
   required provider release before claiming a public installation route.

10. Inspect existing tools before adding capabilities. Apply the
    [modular reusable tools policy](modular_reusable_tools.md), identify the owner
    and supported contract, and verify the consumer actually calls the reusable tool.
    Record any temporary implementation exception with ownership and expiry.
11. Check that root `AGENTS.md` distinguishes technical findings (owning
    issues, fixes, tests and documentation) from lasting instructions about
    how agents or contributors work; `devguide/AGENTS.md` must be present and
    point to the reporting route. A new member must have these files at
    creation, rather than waiting for a later member rollout (MolSysSuite #66).
    Generation uses the same [working-instruction route checker](working_instructions_policy.md)
    as the member-guide audit; comments and examples cannot satisfy active routes.
12. If the new component is a shared provider, follow the
    [consumer-impact notice rule](cross_component_feedback.md#shared-provider-changes-and-consumer-impact)
    before publishing or rolling out changes with plausible consumer effects.
    Use registered consumer inventories and linked owning issues, identify exact
    versions and evidence, and keep delivered notices separate from adoption.
    The generated root instructions and canonical guide carry this action.
13. Follow the [cross-repository contribution route](cross_component_feedback.md#contributing-a-fix-to-another-repository)
    for changes owned by another component: provider issue for a need, linked
    PR for a concrete fix, and an explicitly authorized route for urgent work
    by or directly with Diego or Liliana. Existing authorization for the same
    work remains valid within its scope. Keep owner review and consumer-impact
    notices as separate obligations.
    Agents must first apply the [external-publication authorization rule](cross_component_feedback.md#agents-external-publication-authorization):
    Diego Prada Gracia or Liliana Marisol Moreno Vargas must explicitly permit
    issues/PRs outside MolI's scope or in repositories not owned by us, in particular
    under the external-write boundary in the MolI Git operations guide. The generated canonical guide and local reporting
    route include this action, including remote drafts and internal handoff when
    permission is absent. Generic reporting duties do not authorize publication.
14. Use the [development workspace contract](development_workspace.md): routine
    local Python tests use a verified 3.14 Conda environment and an editable
    installation of the local clone. The generated component environment is a
    bootstrap until that member can join the named shared profile. Track its
    dependency/build integration, owner and exit condition; joining is not
    automatic on admission. Keep the older supported minors in compatibility CI.

## Ongoing maintenance

The mandatory guide carries [MolI/Moli display names](naming_policy.md) for new
or substantially revised prose. Preserve exact technical identifiers/history.
Use the [shared tool catalogue](shared_tools.md) to find existing operations;
adopt optional SDK capabilities explicitly at qualified immutable revisions.

Assess coverage applicability at admission, including auxiliary tools. When a
meaningful producer exists, verify its accepted default-branch report and upload
before adding the generated live Codecov percentage between tests and docs.
Explain coverage scope and cadence beside it. Until then, record the owner-local
reporting work or justified non-applicability; an unknown badge is not evidence.
Follow the [coverage contract](repository_badges.md#coverage-percentage-applicability-and-cadence)
without adding a full suite to every internal push or inventing a coverage floor.

The generated copies follow the policies named in `suite.toml`; the central policy is
the source of truth. Synchronize `MOLSYSSUITE_GUIDE.md` centrally, update the kit when a
new universal requirement is accepted, and test generation as part of central
governance validation. Existing components are not automatically rewritten when the kit
changes: their conformance is managed through explicit rollouts.

## First Conda publication

The generated checkout makes no public package claim. Classify the actual
artifact before its first Conda release. Eligible Python code and resources use
the [shared noarch workflow](noarch_conda_workflow.md) with pinned callers, reviewed
candidate plan, resource inventory and component installed gate. A tested
equivalent or bounded policy exception covers special build conditions. Do not
copy an arbitrary publisher or infer platform support from noarch.
