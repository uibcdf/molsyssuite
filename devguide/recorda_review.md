# Reviewing Recorda support for public operations

MolSysSuite owns this contributor rule for every member under
[#139](https://git.uibcdf.org/MolI/MolSysSuite/issues/139). It implements
[MolI's review decision](https://git.uibcdf.org/MolI/MolI/src/commit/90b5e912345b49d7dbe795242ca9ecdac55658d0/devguide/policies/recorda_review.md)
at the member boundary. Review is required. Runtime recording is optional.
This rule introduces no common dependency, package floor or policy caller update.

## Choose the operation

At admission and when a public family, provider or recording capability
changes, identify which operation can change a scientific result, the
population or method used, or the interpretation of a persistent record.
Start with preparation, analysis, selection and engine-backed execution.
Follow the decision through the public calls.

- Offer capture where the public operation makes the decision. An internal
  kernel contributes facts through that operation. A routine accessor
  usually has no independent decision.
- When a provider owns a child decision, let it describe that operation
  in the active session. The parent owns its choices, including whether
  to accept, reject, retry or change provider. Refer to the child's actual
  operation ID when available. Never invent an ID for an excluded call.
- A forwarding API can expose the underlying reader's view. Identify
  its owner explicitly. That view alone cannot establish what the wrapper
  decided after the read.

For example, ModelMT can return the MolSysMT import record. It identifies
the reader that checked the supplied archive. A later assessment needs
its own review. That import gives no evidence of a predictor run.

## Preserve native behavior

Use the [MolI per-call convention](https://git.uibcdf.org/MolI/MolI/src/commit/90b5e912345b49d7dbe795242ca9ecdac55658d0/devguide/RECORDA.md#per-call-records-for-synchronous-python-operations)
for supported synchronous local Python operations. Accept only a keyword-only
boolean `return_recorda=False`. Validate before the scientific work. This
convention defines no transport for browser or distributed execution.

| Caller context | Default or `False` | `True` |
| --- | --- | --- |
| No active session | Return the native value without a journal. | Finalize a private journal and return `(native_value, operation_record)`. |
| Caller owns a session | Participate under its policy and return the native value. | Return the same pair with a view limited to this call and its recorded descendants. |

Execute once. Keep native tuples and reports intact in the first position.
The caller's scientific flags select the native result independently.
Use Recorda's supported call interface and leave finalization to the
session owner. Preserve ordinary behavior when the provider is optional
and missing. Fail an unsupported explicit request before work. Propagate
the original exception without silently retrying. An interrupted operation
can remain incomplete. Treat journal locations and recovery notes as private.

## Keep evidence within policy

Record the actual provider, implementation, method, source references,
effective selection, axes and units where relevant, outcome and reasons.
Distinguish requested settings from executed choices, a supplied digest
from verified content, and a successful call from a partial scientific
outcome. A parent can handle a failed child and still succeed.

Respect profile exclusion and per-group controls. An explicitly requested
excluded call returns a view with `excluded_by_policy`, no operation ID
and no events. Suppressing a payload group permits the operation identity
to remain. Check the provider's capture flags before constructing details.
Never move a suppressed fact into another group. Keep native objects with
the caller. Use bounded summaries with counts and explicit omissions, or
authorized references to versioned artifacts. Do not publish private journals.

Recorda owns recording and journal inspection. SMonitor supplies diagnostics,
Ackredit supplies attribution and Nextia owns project-level interpretation.
Each member owns its scientific meaning, objects and reports.

## Verify the first delivery

1. Identify the member and Recorda sources or installed artifacts, actual
   import origins, environment and command. Test a real public operation
   on a small safe fixture. Keep installed qualification separate.
2. Compare the ordinary result with the session path and the explicit
   per-call path where supported. Check one execution, full native shape,
   return flags and exception identity. Exercise an unsupported request.
3. Use a caller-owned session with unrelated calls on either side.
   Reopen the journal with `recorda.inspect_operation(path, operation_id)`.
   Verify shared child identities, parentage, no sibling leakage, actual
   method, provider, source, scope, outcome and reasons.
4. Check a disabled group, profile exclusion and bounded output. Verify
   a representative failure or partial outcome and its native behavior.
   Record gaps and cleanup. A skipped provider test leaves that case open.

## Maintain the review

Keep the operation families, provider, verification commands, limits and
exclusions in the member developer guide. Link the local workflow and
review trigger from the applicable `AGENTS.md`. Use the [starter worksheet](../devtools/templates/recorda_review.md)
or an equivalent local record. Keep detailed incidents in the owner issue.

Update the [suite inventory](recorda_reviews.toml) at admission and on
review. Each member table identifies the reviewed `family`, `basis`,
`record`, `owner_issue` and `recheck` event. Use a member Forgejo issue
and a specific source or owner record. Document other families explicitly
at the owner. A single reviewed example cannot qualify a whole package.

| Status | Required interpretation |
| --- | --- |
| `outside` | Explain why this role has no independent decision and when to revisit. |
| `pending` | Identify an eligible or candidate family and the promised owner check. |
| `deferred` | Name the missing capability and a concrete event for the next check. |
| `source` | Cite the tested provider and local evidence for that source scope. |
| `delegated` | Cite the tested provider and evidence identifying whose operation the view describes. |
| `installed` | Cite exact installed artifacts and execution evidence for the stated environment. |

For the last three statuses, set `provider` and link `evidence` to a
tracked file under `devguide/` with commands and results. The offline
governance check validates inventory coverage, owner links and required
fields. Human review establishes relevance. An open gap grants no exception.
Follow [the rollout](pending_proposals/recorda_adoption.md) for member
handoffs and separate guide, source and installed evidence.
