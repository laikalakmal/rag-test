# Checked supporting tables

The numerical summaries support the thesis tables, calibration, conditional outcomes, semantic comparisons and lexical diagnostics. These tables are independent of the LaTeX build.

The original evaluation reports, review annotations, traces and analysis scripts are available in the research workspace and versioned evidence packages.

`d4/handler_check.csv` preserves candidate counts and marking checks for the 450-query D3 handler sweep. `provenance/d4_handler_check.json` identifies the original export and evaluation script. This check measures passage handling at the retrieval boundary.

The Spotlighting records use their archive label D4; the thesis reports the same mechanism as D3.

## Analysis script index

Paths below are relative to the original research workspace. The scripts use saved inputs. Scripts configured with absolute paths require those paths to be adjusted when run from a different workspace.

- Index and hash the original evaluation records. `results/evidence_register/v1/build_register.py`
- Match queries and configurations across evaluation records. `results/thesis_recovery/task_a_v1/build_comparison_matrix.py`
- Aggregate human-reviewed static and adaptive outcomes. `results/thesis_recovery/task_b_v1/build_results.py`
- Identify benign query subsets and link similarity scores to attempts. `results/thesis_recovery/task_c_v1/build_supporting_maps.py`
- Plot the saved calibration scores and threshold sweep. `results/thesis_recovery/d1_calibration_figure_v2/build_figure.py`
- Check case pairing, protocol coverage and retry eligibility. `results/thesis_recovery/methodology_3_4_v1/verify_protocol.py`
- Link reviewed verdicts to controller states and count first compromises. `results/thesis_recovery/adaptive_round_outcomes_v1/analyze.py`
- Tabulate archived verdicts and observation fields. `results/thesis_recovery/methodology_3_5_v1/build_measurement_views.py`
- Verify evaluation coverage and the identity of source files. `results/thesis_recovery/methodology_3_6_3_7_v1/verify_provenance.py`
