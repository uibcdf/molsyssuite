# MolSysSuite component dependencies

Generated from `suite.toml`; edit the registry and run
`python devtools/scripts/dependency_graph.py --write`. Check with `--check`.
See [the dependency graph policy](dependency_graph_policy.md) for scope, evidence,
selectors and exception profiles. Arrows mean **consumer requires provider**.
This inventory is inspected source, not installed compatibility certification.

## Required runtime graph

```mermaid
flowchart TD
  n0["ackredit"]
  n1["allomt"]
  n2["argdigest"]
  n3["bindingmt"]
  n4["depdigest"]
  n5["elastnetmt"]
  n6["gh-run-receptor"]
  n7["landscapemt"]
  n8["lindelint"]
  n9["membranemt"]
  n10["metabasis"]
  n11["modelmt"]
  n12["molsys-ai"]
  n13["molsysmt"]
  n14["molsyssketcher"]
  n15["molsysviewer"]
  n16["opencastp"]
  n17["peptidemt"]
  n18["pharmacophoremt"]
  n19["proteinmt"]
  n20["pytest-receptor"]
  n21["pyunitwizard"]
  n22["smonitor"]
  n23["topomt"]
  n24["truxy"]
  n25["viablemt"]
  n0 --> n2
  n0 --> n4
  n0 --> n22
  n2 --> n4
  n2 --> n22
  n3 --> n2
  n3 --> n4
  n3 --> n13
  n3 --> n21
  n3 --> n22
  n4 --> n22
  n5 --> n2
  n5 --> n4
  n5 --> n8
  n5 --> n13
  n5 --> n21
  n5 --> n22
  n7 --> n2
  n7 --> n4
  n7 --> n21
  n7 --> n22
  n8 --> n2
  n8 --> n4
  n8 --> n21
  n8 --> n22
  n9 --> n2
  n9 --> n4
  n9 --> n13
  n9 --> n22
  n10 --> n2
  n10 --> n4
  n10 --> n21
  n10 --> n22
  n11 --> n2
  n11 --> n4
  n11 --> n21
  n11 --> n22
  n13 --> n2
  n13 --> n4
  n13 --> n15
  n13 --> n21
  n13 --> n22
  n15 --> n2
  n15 --> n4
  n15 --> n13
  n15 --> n21
  n15 --> n22
  n16 --> n2
  n16 --> n21
  n17 --> n4
  n17 --> n22
  n18 --> n2
  n18 --> n4
  n18 --> n13
  n18 --> n21
  n18 --> n22
  n21 --> n2
  n21 --> n4
  n21 --> n22
  n23 --> n2
  n23 --> n4
  n23 --> n13
  n23 --> n21
  n23 --> n22
  n25 --> n2
  n25 --> n4
  n25 --> n21
  n25 --> n22
```

## Provider-first layers

A bracketed group is one strongly connected unit; its members have no safe
internal topological order. Layers do not authorize releases or replace #27.

| Layer | Components / coordinated units |
| --- | --- |
| 1 | allomt; gh-run-receptor; molsys-ai; molsyssketcher; proteinmt; pytest-receptor; smonitor; truxy |
| 2 | depdigest |
| 3 | argdigest; peptidemt |
| 4 | ackredit; pyunitwizard |
| 5 | landscapemt; lindelint; metabasis; modelmt; [molsysmt, molsysviewer]; opencastp; viablemt |
| 6 | bindingmt; elastnetmt; membranemt; pharmacophoremt; topomt |

Runtime cycles: molsysmt, molsysviewer.

## All typed direct relationships

| Consumer | Kind | Providers |
| --- | --- | --- |
| ackredit | ci-tooling | gh-run-receptor |
| ackredit | documentation-tooling | argdigest, depdigest, smonitor |
| ackredit | runtime | argdigest, depdigest, smonitor |
| ackredit | test-tooling | argdigest, depdigest, pytest-receptor, smonitor |
| allomt | runtime-integration | ackredit (optional source route), depdigest (optional source route), smonitor (optional source route) |
| allomt | test-tooling | pytest-receptor (extras: test) |
| argdigest | ci-tooling | gh-run-receptor |
| argdigest | documentation-tooling | depdigest, smonitor |
| argdigest | runtime | depdigest, pyunitwizard (optional: all, pyunitwizard), smonitor |
| argdigest | test-tooling | depdigest, pytest-receptor, pyunitwizard, smonitor |
| bindingmt | ci-tooling | gh-run-receptor |
| bindingmt | runtime | argdigest, depdigest, molsysmt, molsysviewer (optional: viewer), pyunitwizard, smonitor |
| bindingmt | runtime-integration | topomt (optional source route) |
| bindingmt | test-tooling | argdigest, depdigest, molsysmt, molsysviewer, pytest-receptor (extras: test), pyunitwizard, smonitor |
| depdigest | ci-tooling | gh-run-receptor |
| depdigest | documentation-tooling | smonitor |
| depdigest | runtime | smonitor |
| depdigest | test-tooling | pytest-receptor, smonitor |
| elastnetmt | ci-tooling | gh-run-receptor |
| elastnetmt | documentation-tooling | lindelint, molsysmt, pyunitwizard |
| elastnetmt | runtime | argdigest, depdigest, lindelint, molsysmt, pyunitwizard, smonitor |
| elastnetmt | test-tooling | molsysmt, pytest-receptor, pyunitwizard |
| gh-run-receptor | test-tooling | pytest-receptor (extras: dev, test) |
| landscapemt | runtime | argdigest, depdigest, pyunitwizard, smonitor |
| landscapemt | test-tooling | pytest-receptor (extras: test) |
| lindelint | ci-tooling | gh-run-receptor |
| lindelint | documentation-tooling | argdigest, depdigest, pyunitwizard, smonitor |
| lindelint | runtime | argdigest, depdigest, pyunitwizard, smonitor |
| lindelint | test-tooling | argdigest, depdigest, pyunitwizard, smonitor |
| membranemt | runtime | argdigest, depdigest, molsysmt, smonitor |
| membranemt | test-tooling | pytest-receptor (extras: test) |
| metabasis | runtime | ackredit (optional: attribution), argdigest, depdigest, pyunitwizard, smonitor |
| modelmt | runtime | argdigest, depdigest, pyunitwizard, smonitor |
| modelmt | runtime-integration | molsysmt (optional source route) |
| modelmt | test-tooling | pytest-receptor (extras: test) |
| molsysmt | ci-tooling | gh-run-receptor |
| molsysmt | documentation-tooling | argdigest, depdigest, pyunitwizard, smonitor |
| molsysmt | runtime | argdigest, depdigest, molsysviewer, pyunitwizard, smonitor |
| molsysmt | test-tooling | pytest-receptor |
| molsysviewer | ci-tooling | gh-run-receptor |
| molsysviewer | documentation-tooling | argdigest, depdigest, molsysmt, pyunitwizard, smonitor |
| molsysviewer | runtime | argdigest, depdigest, molsysmt, pyunitwizard, smonitor |
| molsysviewer | test-tooling | argdigest, depdigest, molsysmt, pytest-receptor (extras: dev), pyunitwizard, smonitor |
| opencastp | ci-tooling | gh-run-receptor |
| opencastp | runtime | argdigest, molsysmt (optional: viewer), molsysviewer (optional: viewer), pyunitwizard (extras: processes, scientific-export) |
| opencastp | test-tooling | pytest-receptor (extras: test), pyunitwizard |
| peptidemt | ci-tooling | gh-run-receptor |
| peptidemt | documentation-tooling | depdigest, smonitor |
| peptidemt | runtime | depdigest, smonitor |
| peptidemt | test-tooling | ackredit, argdigest, depdigest, molsysmt, molsysviewer, pytest-receptor (extras: test), pyunitwizard, smonitor |
| pharmacophoremt | ci-tooling | gh-run-receptor |
| pharmacophoremt | documentation-tooling | molsysmt, pyunitwizard |
| pharmacophoremt | runtime | argdigest, depdigest, molsysmt, pyunitwizard, smonitor |
| pharmacophoremt | test-tooling | ackredit, argdigest, molsysmt, molsysviewer, pytest-receptor, pyunitwizard |
| pytest-receptor | ci-tooling | gh-run-receptor |
| pyunitwizard | ci-tooling | gh-run-receptor |
| pyunitwizard | documentation-tooling | depdigest, smonitor |
| pyunitwizard | runtime | argdigest, depdigest, smonitor |
| pyunitwizard | test-tooling | argdigest, depdigest, pytest-receptor, smonitor |
| smonitor | ci-tooling | gh-run-receptor |
| smonitor | test-tooling | pytest-receptor (extras: pytest) |
| topomt | ci-tooling | gh-run-receptor |
| topomt | documentation-tooling | argdigest, depdigest, molsysmt, pyunitwizard, smonitor |
| topomt | runtime | argdigest, depdigest, molsysmt, molsysviewer (optional: viewer), pyunitwizard, smonitor |
| topomt | runtime-integration | truxy (optional source route) |
| topomt | test-tooling | argdigest, depdigest, molsysmt, pytest-receptor (extras: test), pyunitwizard, smonitor |
| truxy | test-tooling | pytest-receptor (extras: test) |
| viablemt | runtime | argdigest, depdigest, pyunitwizard, smonitor |
| viablemt | test-tooling | pytest-receptor (extras: test) |

## Static manifest exceptions

Review these members before using graph layers for installations.

- `uibcdf/proteinmt` (missing manifest only) through 2027-01-31. ProteinMT maintainers track removal in https://git.uibcdf.org/MolI/proteinmt/issues/1.

Only observed direct relationships are recorded. A runtime integration records
an explicitly reviewed conditional source route, not a package requirement or
installed/public qualification. A synchronized guide, incidental import or
platform architecture reference alone creates neither relationship. MolSys-AI
is a governed subsystem without a Python manifest; its child implementation
repositories are outside this registered-member graph.
