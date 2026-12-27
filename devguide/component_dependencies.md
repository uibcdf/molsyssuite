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
  n10["molsys-ai"]
  n11["molsysmt"]
  n12["molsyssketcher"]
  n13["molsysviewer"]
  n14["opencastp"]
  n15["peptidemt"]
  n16["pharmacophoremt"]
  n17["pytest-receptor"]
  n18["pyunitwizard"]
  n19["smonitor"]
  n20["topomt"]
  n21["viablemt"]
  n0 --> n2
  n0 --> n4
  n0 --> n19
  n2 --> n4
  n2 --> n19
  n3 --> n2
  n3 --> n4
  n3 --> n11
  n3 --> n18
  n3 --> n19
  n4 --> n19
  n5 --> n2
  n5 --> n4
  n5 --> n8
  n5 --> n11
  n5 --> n18
  n5 --> n19
  n7 --> n2
  n7 --> n4
  n7 --> n18
  n7 --> n19
  n8 --> n2
  n8 --> n4
  n8 --> n18
  n8 --> n19
  n9 --> n2
  n9 --> n4
  n9 --> n11
  n9 --> n19
  n11 --> n2
  n11 --> n4
  n11 --> n13
  n11 --> n18
  n11 --> n19
  n13 --> n2
  n13 --> n4
  n13 --> n11
  n13 --> n18
  n13 --> n19
  n14 --> n2
  n14 --> n18
  n15 --> n4
  n15 --> n19
  n16 --> n2
  n16 --> n4
  n16 --> n11
  n16 --> n18
  n16 --> n19
  n18 --> n2
  n18 --> n4
  n18 --> n19
  n20 --> n2
  n20 --> n4
  n20 --> n11
  n20 --> n18
  n20 --> n19
  n21 --> n2
  n21 --> n4
  n21 --> n18
  n21 --> n19
```

## Provider-first layers

A bracketed group is one strongly connected unit; its members have no safe
internal topological order. Layers do not authorize releases or replace #27.

| Layer | Components / coordinated units |
| --- | --- |
| 1 | allomt; gh-run-receptor; molsys-ai; molsyssketcher; pytest-receptor; smonitor |
| 2 | depdigest |
| 3 | argdigest; peptidemt |
| 4 | ackredit; pyunitwizard |
| 5 | landscapemt; lindelint; [molsysmt, molsysviewer]; opencastp; viablemt |
| 6 | bindingmt; elastnetmt; membranemt; pharmacophoremt; topomt |

Runtime cycles: molsysmt, molsysviewer.

## All typed direct relationships

| Consumer | Kind | Providers |
| --- | --- | --- |
| ackredit | ci-tooling | gh-run-receptor |
| ackredit | documentation-tooling | argdigest, depdigest, smonitor |
| ackredit | runtime | argdigest, depdigest, smonitor |
| ackredit | test-tooling | argdigest, depdigest, pytest-receptor, smonitor |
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
| topomt | test-tooling | argdigest, depdigest, molsysmt, pytest-receptor (extras: test), pyunitwizard, smonitor |
| viablemt | runtime | argdigest, depdigest, pyunitwizard, smonitor |
| viablemt | test-tooling | pytest-receptor (extras: test) |

Only observed direct relationships are recorded. A runtime integration records
an explicitly reviewed conditional source route, not a package requirement or
installed/public qualification. A synchronized guide, incidental import or
platform architecture reference alone creates neither relationship. MolSys-AI
is a governed subsystem without a Python manifest; its child implementation
repositories are outside this registered-member graph.
