# Rural Scan methodology

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25051850.svg)](https://doi.org/10.5281/zenodo.25051850)

Rural Scan scopes where nature-based solutions could fit rural landscapes, which climate risks matter, and how people, production systems and development priorities overlap those opportunities.

It supports early investment scoping. It does not replace feasibility studies, engineering design, ecosystem-service modelling or full cost-benefit analysis.

**Status: draft technical reference.** This repository contains an incomplete definition baseline, not a runnable application or a complete analytical release. Scientific limitations and unresolved dependencies are listed in the [baseline reference](data-model/baseline.md).

## Citation and archive

[All versions on Zenodo](https://doi.org/10.5281/zenodo.25051850) · [Archived release v0.31.1](https://doi.org/10.5281/zenodo.25051851) · [RuralScan Zenodo collection](https://zenodo.org/communities/ruralscan/)

The DOI badge identifies this repository across all archived versions. For reproducibility,
cite the specific version you used; the default branch may contain changes made after that release.

## Start here

[Open the live evidence dashboard](https://ruralscan.github.io/method/) to inspect suitability relationships, hazard ratings and their sources. Open [T3 hazard review](https://ruralscan.github.io/method/#review-t3) or [T4 suitability review](https://ruralscan.github.io/method/#review-t4) for finding cards. The version selector includes November 11–13 design drafts. [Build and verify a dashboard draft](dashboard/README.md).

- [Understand the approach](handbook/start-here.md): seven modules and the evidence-to-rule chain.
- Download the bench-terrace evidence tables and their field definitions from the [machine-readable evidence catalogue](https://ruralscan.github.io/method/catalog.json).
- [Choose a practice and suitability family](cookbook/README.md). Compare spatial outputs and family-level evidence counts. [Download the six-practice print edition](cookbook/rural-scan-cookbook.html).
- [Work through the Haiti notebook and prepare a scoping brief](handbook/implement-a-scan.md).
- [Record or look up a scientific method decision](decisions/README.md). Cite the decision code and method revision to trace its ruling and implementation.
- [Understand evidence types and source limitations](methodology-reference/content/evidence-principles.md), then [combine evidence across analytical tables](methodology-reference/content/compiling-evidence.md).
- [Read the current T2 climate-variable registry](priority/t2/README.md): preserved IDs, candidate data, proposed roles and explicit classification blockers; no composite-index defaults.
- [Read the data model](data-model/spec.md): fields, controlled vocabularies, table structure and configuration.
- [Reuse the confidence matrix and badge lookup](configuration/reference/README.md): exact files, immutable origins and SHA-256 checks. [Import evidence safely](data-model/importing-evidence.md).
- [Label schema tables in figures, notebooks and printouts](design/README.md).
- [Browse all six practice definitions](data-model/configuration/recipes). [Check their source versions, dependencies and limitations](data-model/baseline.md).
- [Run the implementation](https://github.com/RuralScan/runtime): data access, computation and reproducible notebooks.
- [Open the public evidence workbook](https://github.com/RuralScan/evidence/blob/1532768de6c688e2c8eb26097eb7618848390b1d/workflows/public_workbook/README.md) to trace a compiled row to its claims and sources. Download the HTML for offline use.
- [Explore the evidence workflow](https://github.com/RuralScan/evidence): discovery, extraction, review and compilation.

## How the repositories fit together

`method` contains concepts, schema definitions, analytical configuration, recipe guidance and visual identity. `evidence` contains source records, claims and the workflows that compile candidate tables. `runtime` contains data access, spatial computation and executable examples.

Definitions feed evidence compilation. Runtime consumes immutable analytical releases with explicit compatibility and input hashes. A draft configuration or reviewed claim does not by itself establish an executable or transferable analytical rule.

The [licence](LICENSE) covers the included original material. Dataset and publication terms remain with their sources.

[Update compiler registers and rule lookups](configuration/README.md)
