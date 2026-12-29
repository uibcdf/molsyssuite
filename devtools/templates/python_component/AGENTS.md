# __COMPONENT_NAME__ contributor instructions

__SUITE_INSTRUCTIONS__

Review [operation provenance](devguide/recorda_review.md) at admission and
when a public operation family, provider or capture capability changes.

## Local development commands

The generated `devtools/conda-envs/` files are CI/bootstrap and clean
qualification fixtures. Shared-development eligibility and actual import/closure
receiving are recorded centrally; use the named shared environment when eligible.

Select the applicable commands and test scope for the change:

Before expensive execution, follow the common guide's resource-aware rule and
record the local workload estimate, active policy/admission and actual limits.
Keep site configuration and recovery with the infrastructure owner.

```bash
ruff check .
ruff format --check .
python -m pytest --receptor=llm
python devtools/devguide_index.py --check
```

The issue-backed lifecycle is mapped to this repository in
`devguide/reporting_protocol.md`. For Discussions triage and resource upkeep,
read `devguide/discussions.md`. Add only accepted repository-specific actions
here, such as scientific contracts, source layouts, specialized gates and local
commands. Keep technical findings in issues, tests and maintained documentation.
