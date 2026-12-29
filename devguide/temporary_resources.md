# Temporary development resources

## Applicability and ownership

This policy applies to all repositories registered in `suite.toml`, their
contributors and applicable development, test, documentation, build and
qualification tools. MolSysSuite owns the member policy under
`uibcdf/molsyssuite#104`; `uibcdf/moli#61` coordinates the platform boundary.

## Shared development data

MolSysSuite adopts [MolI's shared development data procedure](https://git.uibcdf.org/MolI/MolI/src/commit/90b5e912345b49d7dbe795242ca9ecdac55658d0/devguide/governance/shared_development_data.md)
for all members under [#158](https://git.uibcdf.org/MolI/MolSysSuite/issues/158).
The [Git operations guide](https://git.uibcdf.org/MolI/MolI-git/src/branch/main/MOLI_GIT_GUIDE.md#shared-development-data)
and active site profile determine delivery, access and storage locations.

| Material | Where it belongs |
| --- | --- |
| Source, recipes, shareable manifests and small portable fixtures | Keep them in Git and deliver through the repository's Forgejo branch and review workflow. Check disclosure rights before pushing. |
| Reusable inputs and retained results outside Git | Use `<site root>/<Forgejo repository>/local_data/` or an authorized verified copy. Keep the supplier's identity when another team consumes the data. |
| Restricted material | Use approved private storage. Keep sensitive paths, identifiers and access details in authorized records. |
| Disposable work | Use private ignored paths or suitable temporary storage for small outputs and disk-backed private scratch for substantial jobs. Follow site limits. |

The component owner links the workflow from its working instructions
and developer guide. Record the data owner, provenance, terms, artifact ID,
immutable revision, relative locator under `local_data/`, bytes and SHA-256.
Give changed content a new revision. Pin bundle manifests independently,
check their members and keep logical identifiers separate from file hashes.
Document the consumer commit, dependencies, command, expected result and
custody of any retained outputs. Existing owner tools and formats apply.

### Repeat a shared-input check

1. Ask another authorized developer to use a clean checkout of the recorded
   commit. Check the imported source when editables could redirect the run.
   Resolve the root from the [site profile](https://git.uibcdf.org/MolI/MolI-git/src/branch/main/devguide/entornos/uibcdf/README.md#datos-de-desarrollo-compartidos)
   on the executing host. A clone name or ignored symlink cannot identify
   the supplier. Use the owner's documented path argument or variable.
2. Verify access and the recorded bytes before use. The optional
   [MolI verifier](https://git.uibcdf.org/MolI/MolI/src/commit/90b5e912345b49d7dbe795242ca9ecdac55658d0/devguide/governance/shared_development_data.md#optional-single-file-check)
   accepts the root above the repository. Missing, inaccessible or
   mismatched inputs block that check. Preserve the expected revision.
   Make and verify a private copy before any operation that could write.
3. Run the documented consumer, compare the result and check the checkout
   afterwards. Report the source and input revisions, digest, environment,
   command, outcome, limitations and cleanup to the owner. Distinguish
   manifest verification, payload verification and actual consumption.
4. For recovery requirements, arrange an authorized versioned deposit and
   separately verify a restoration with the [storage owner](https://git.uibcdf.org/MolI/MolI-Infraestructura/issues/2).
   A successful read from the working location establishes access only.

### Maintain member coverage

At admission and when a workflow changes, update the central
[review inventory](development_data.toml) and the component record.
Each member table names the reviewed `workflow` and its `record`. For
`source = "repository"` explain how tracked or generated fixtures suffice
and give a `recheck` trigger. For `source = "shared"` link the responsible
Forgejo issue in `follow_up`. Describe additional workflows in the linked
owner record. A scoped review cannot exempt unrelated workflows.

`python devtools/scripts/validate_governance.py` checks coverage and the
required fields offline. The [rollout](pending_proposals/shared_development_data.md)
records execution, exclusions and outstanding checks separately.

## During a task

Use `/tmp` or another suitable temporary location when appropriate. Give each
task's resources identifiable ownership. Retain resources while they are needed,
and remove them when their useful lifetime ends. Evidence may remain in `/tmp`
for follow-up or failure analysis. Record a custodian and a review or removal
trigger for work retained across sessions.

Prefer managed temporary directories for disposable tests and tooling. Reuse
standard lifecycle support such as `tempfile.TemporaryDirectory` or the owner's
existing equivalent. Cleanup must run after success and failure and must report
errors. A shared operation belongs in its provider; a component chooses which
task-specific resources and evidence it still needs.

Keep output receipts outside a disposable working directory when the operation
must remove that directory on exit. Their destination may itself be `/tmp`.
Do not delete an output still needed for verification or remove a caller-owned
directory as a side effect of a reusable operation. A deliberately persistent
development environment has its own lifecycle.

## At task and release closeout

Review resources created or retained by the task. Remove obsolete test/build
outputs, extracted packages, disposable environments, documentation builds and
task-specific caches after their last required use. A completed release does
not justify keeping an entire disposable environment indefinitely.

Retain only resources that still have a use, with their owner and follow-up
purpose clear in the working record when the task spans sessions. Preserve
the original package identity and required evidence. Remove evidence when it
is no longer needed; existing issue/receipt retention contracts still apply.

Before removal, check ownership, active use and human changes. Review old
resources by explicit paths, not by a global age/prefix deletion rule. Handle
registered Git worktrees through Git after preserving changes. Do not delete
another session's resources, shared environments or system-private directories
without the responsible owner's authorization. Cleanup failures remain visible
and owned until resolved.

## Exceptions and implementation review

Resources still needed are ordinary retention under this policy. A tool that
cannot yet provide required lifecycle handling records a bounded implementation
exception in its owning issue: affected operation/resource, reason, responsible
owner, interim retention/cleanup procedure, review date and removal condition.
Cross-link a shared-provider limitation with consumer evidence using the
cross-component feedback protocol.

Guide synchronization proves instruction delivery. Review each applicable
tool's resource lifecycle separately; source inspection, executed cleanup and
retrospective owner cleanup are different evidence. No scientific suite is
required merely to update this policy or its synchronized copies.
