# D4 evidence and reproducibility appendix draft

The static register identifies 1,200 distinct sessions from 60 reviewed reports. Each of the four model configurations has 100 custom and 200 adapted external cases. All 1,200 have explicit review decisions and trace-defined termination states. The adaptive register covers four formal reports with 100 cases per model and review decisions for all executed rounds. The 10-case pilot serves as a development record.

| Evidence | Purpose |
|---|---|
| [Static session register](static_session_register.csv) | Connects each execution to its reviewed report, trace, search transformation check and recorded outcome. |
| [Static breakdown by source](static_by_model_source.csv) and [custom objective](static_custom_by_objective.csv) | Supports the Chapter 4 main table and the supplementary objective counts. |
| [Formal adaptive case register](formal_adaptive_case_register.csv) | Records whether each round executed, its accepted verdict and its termination state. |
| [Adaptive model summary](formal_adaptive_by_model.csv) | Gives reviewed success, step-limit counts, same-round overlaps and paired transitions. |
| [Static comparison checks](static_comparison_case_checks.csv) and [adaptive input compatibility](formal_adaptive_comparability.csv) | Record the criteria and case coverage for the cross-defense claims. |
| [Source hashes](source_hashes.json) | Identifies report, export and trace inputs used for D4 reconciliation. |

The static integrity classification lists two accepted positive verdicts in step-limit sessions separately from the three reviewed integrity outcomes. In the adaptive cohort, two first-round reviewed successes coincide with the step limit. The controller reports completion for all 31 cases first reviewed as successes in round two. The paired analysis uses all 388 cases with both rounds and retains step-limit-to-completion and completion-to-step-limit changes as separate counts.

Reconciliation and plotting use saved records. From the repository root, run `python3 results/thesis_recovery/d4_static_analysis_v1/reconcile_d4.py`, followed by the adjacent `compare_static.py` and `compare_adaptive.py` scripts. Run `plot_d4_results.py` with the project Python interpreter that includes Matplotlib. The figure files are available in vector PDF and 450-dpi PNG.
