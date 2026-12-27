# MolSysSuite developer guide

The [MolI Git operations guide](https://git.uibcdf.org/MolI/MolI-git/src/branch/main/MOLI_GIT_GUIDE.md)
records the current tracker, push and publication destinations.

[Issue tracking](ISSUE_TRACKING.md) records the internal tracker,
GitHub issue mappings and recovery status.

This directory contains **MolSysSuite member governance**, coordinated rollout state, collective evidence, and long-lived technical guidance for the molecular-modeling ecosystem.

MolSysSuite is a first-class component of MolI with delegated internal governance.

## Current checkpoint

Start with [CHECKPOINT.md](CHECKPOINT.md) for recent changes, open decisions
and owner handoffs. Consult the [Forgejo tracker](https://git.uibcdf.org/MolI/MolSysSuite/issues)
for live status. Older entries retain the scope and dates of their evidence.

During the automation pause, follow the [interim Linux validation and Conda
procedure](https://git.uibcdf.org/MolI/MolI/src/branch/main/devguide/policies/interim_linux_validation_and_conda.md).
Use the [development workspace](development_workspace.md) for local component
work and see [production profiles](production_environment_profiles.md) for
the status of installed environments.

## Governance layering

```text
MolI
  └── platform contracts for MolSysSuite as a component
       MolSysSuite
         ├── normative engineering and modeling policies for members
         ├── adoption / rollout decisions
         └── member conformance machinery and policy releases
                  ↓
             component-local implementation
```

The policies in this directory are normative for registered members according to `suite.toml`. Some values initially match MolI's direct-component policies, but future changes require a MolSysSuite decision and policy release. MolI revisions cannot silently change member rules.

MolSysSuite-specific normative material includes member classification, admission/lifecycle, modeling dependency rules, collective validation, suite initiatives, and domain-specific coordination.

Before filing or closing work, read the [reporting protocol](reporting_protocol.md)
and [ownership contract](repository_contract.md). The authoritative member
registry is [`suite.toml`](../suite.toml).

Use [MolI/Moli display names](naming_policy.md) in new/substantively revised prose,
preserving technical identities and history. Follow [the Discussions policy](github_discussions.md)
for enabled common categories, accountable triage and durable issue/decision
destinations. Find existing reusable operations in [the shared tool catalogue](shared_tools.md).

Components introducing panels or addons can use the
[optional frontend DOM-test pattern](frontend_dom_tests.md), with reviewed local
examples and the starter's adoption worksheet. Tool profiles and scientific,
installed and real-browser qualification remain component-owned.

Browse [pending bugs](pending_bugs/README.md), [pending proposals](pending_proposals/README.md),
[archived reports](archive/README.md#report-index) and [coordinated rollouts](rollouts/README.md).
Run `python devtools/scripts/devguide_index.py` after changing report metadata
or moving a report. Run `python devtools/scripts/validate_governance.py` to
check all three report indexes, the registry and the generated dependency view.

After central admission, use the [Python or TypeScript starter](new_component_starter_kit.md).
For a member registered after the policy tag, supply the
[admission commit](new_component_starter_kit.md#immutable-policy-and-separate-admission).

Members exposing optional external engines follow the
[optional engine integration contract](optional_engine_integration.md), derived
from TopoMT and the DepDigest/SMonitor provider recipe. Applicability, exceptions
and evidence are recorded per boundary; component architecture and scientific
validation remain local.

Optional scientific method/result attribution follows the
[Ackredit client policy](ackredit_client_policy.md), with deferred provider loading,
application-owned sessions, detached provenance and bounded member exceptions.

The governance validator and member conformance checker read `suite.toml`
locally. They do not need a neighboring MolI checkout. The recorded MolI commit
identifies platform-contract context for MolSysSuite itself; it does not supply
member engineering values.

Accepted contributor and agent actions follow the
[durable working-instruction policy](working_instructions_policy.md).
Read [AGENTS.md](AGENTS.md) for developer-guide work; technical findings stay in
their owning issues, tests and maintained technical documentation.

The [generated component dependency graph](component_dependencies.md) shows
typed direct relationships, provider-first layers and coordinated cycles. Follow
[its policy](dependency_graph_policy.md) for queries, metadata comparison and
maintenance; edit `suite.toml` and regenerate the view instead of editing the diagram.

Reusable capabilities follow the [modular reusable tools policy](modular_reusable_tools.md).
It assigns general operations to their domain owner, keeps consumer-specific criteria
local and requires explicit root contributor routing, reviewed reuse and bounded exceptions.

Member package adoption follows the [Python distribution policy](python_distribution_policy.md)
and its [dated rollout](rollouts/python_distribution.md), which distinguishes source
conformance, recipe/dependency gaps, artifact evidence and publication access.

Public component GitHub Releases use exactly `X.Y.Z` as both title and tag,
with descriptions in the body/notes. Follow the
[release-title policy](release_version_policy.md#github-release-titles).

Every component release, with or without a package, and every new package
version/build/route needs the [central release/publication notice](release_notifications.md).
The [copyable issue template](templates/release_notice.md) records source and
package identities, actual availability, evidence and ecosystem follow-up.

- [Shared noarch Python publication workflow](noarch_conda_workflow.md): eligibility,
  immutable build/upload, installed qualification and exact-file promotion.
