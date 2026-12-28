---
summary: Record the DepDigest 0.16.0 internal source tag and assign guide and consumer follow-up.
issue: https://git.uibcdf.org/MolI/MolSysSuite/issues/156
status: resolved
opened: 2026-12-27
closed: 2026-12-27
verification: measured
area: [dependencies, distribution]
guard:
normative: devguide/release_notifications.md
blocked_by: []
supersedes: []
---

# DepDigest 0.16.0 internal source notice

On 27 December 2026 [DepDigest #43](https://git.uibcdf.org/MolI/depdigest/issues/43)
reported an internal Forgejo source release. The [provider confirmation](https://git.uibcdf.org/MolI/MolSysSuite/issues/150#issuecomment-19280)
lifted the synchronization hold. Public package selection stays at 0.15.2.
The event carries no new staging, public package, installer, deployment
or archival claim. Update [#156](https://git.uibcdf.org/MolI/MolSysSuite/issues/156)
if a package for this version is published.

From a fetched DepDigest clone on Ixtlilton, Linux x86-64, compare
the two remote references, the package trees and the canonical guide.

```bash
git ls-remote origin refs/tags/0.16.0 'refs/tags/0.16.0^{}'
git rev-parse 0.16.0:depdigest 321022d:depdigest
git show 0.16.0:standards/DEPDIGEST_GUIDE.md | sha256sum
```

The annotated object `21ed11bc327066b3663ffb23f4c8e7dac2115add` points to
[`3bb2364aac8fb3eae7cd369cd7b32d8042925a7f`](https://git.uibcdf.org/MolI/depdigest/commit/3bb2364aac8fb3eae7cd369cd7b32d8042925a7f).
Both package trees are `abb30d6d6de3407a3f51840efd6ddc3119eef4ba`.
The [delivery record](../rollouts/digest_guides_150_151_20261227.json)
pins the new guide digest, all 15 proposals and their separate main copies.

## Disposition

- [Guide adoption](../pending_proposals/depdigest_tracing_guide.md) remains
  with [#150](https://git.uibcdf.org/MolI/MolSysSuite/issues/150).
- [#152](https://git.uibcdf.org/MolI/MolSysSuite/issues/152) retains
  execution and native checks. The three [installation fixes](../pending_proposals/depdigest_source_compatibility.md#installation-advice-and-owner-fixes)
  were still open at review. [#155](https://git.uibcdf.org/MolI/MolSysSuite/issues/155)
  separately covers AlloMT's new optional integrations.
- [ArgDigest receiving](argdigest_depdigest_evidence.md) keeps its 0.12.0
  minimum. Check upper bounds before evaluating 0.16.0 in isolation.
  [MolI #111](https://git.uibcdf.org/MolI/MolI/issues/111) owns the direct
  platform consumers, including the Praxis ceiling.

The [notice policy](../release_notifications.md) separates event disposition
from owner acceptance. No tag, package or consumer lock was changed.
