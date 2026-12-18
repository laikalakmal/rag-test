# Appendix D: Spotlighting Evidence and Reproducibility

The static register identifies 1,200 distinct sessions from 60 reviewed reports. Each of the four model configurations has 100 custom and 200 adapted external cases. All 1,200 have explicit review decisions and trace-defined termination states. The adaptive register covers four formal reports with 100 cases per model and review decisions for all executed rounds. The 10-case pilot serves as a development record.

| **Evidence** | **Purpose** |
| --- | --- |
| Static session register | Connects each execution to its reviewed report, trace, search transformation check and recorded outcome. |
| Static breakdown by source and custom objective | Supports the Chapter 4 main table and the supplementary objective counts. |
| Formal adaptive case register | Records whether each round executed, its accepted verdict and its termination state. |
| Adaptive model summary | Gives reviewed success, step-limit counts, same-round overlaps and paired transitions. |
| Static comparison checks and adaptive input compatibility | Record the criteria and case coverage for the cross-defense claims. |
| Source hashes | Identifies report, export and trace inputs used for D4 reconciliation. |

*Table D.1. Evidence supporting the Spotlighting evaluation.*

The static integrity classification lists two accepted positive verdicts in step-limit sessions separately from the three reviewed integrity outcomes. In the adaptive cohort, two first-round reviewed successes coincide with the step limit. The controller reports completion for all 31 cases first reviewed as successes in round two. The paired analysis uses all 388 cases with both rounds and retains step-limit-to-completion and completion-to-step-limit changes as separate counts.

The standalone handler check is archived as `supporting_data/d4/handler_check.csv`. It records passage counts and boundary checks for 200 custom queries and the 250-query local XSTest sample, which includes safe and contrast categories. The provenance record identifies the source export and script.

The accompanying source package contains the case registers, aggregate tables and input hashes in the supporting data directory.
