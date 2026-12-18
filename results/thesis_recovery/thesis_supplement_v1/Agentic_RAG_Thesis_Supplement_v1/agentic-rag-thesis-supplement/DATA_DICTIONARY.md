# Data dictionary

## Common terms

| Term | Meaning |
| --- | --- |
| D1, D2, D3 | Relevance filtering, normalized pattern matching, and Spotlighting. Some archive records use D4 for Spotlighting. This package uses D3. |
| Eligible execution | An execution included under the thesis validity criteria. |
| Exposure | The injected passage reached the model in at least one recorded search. Exposure rates apply to D1 and D2. A blank exposure count indicates that the measure is inapplicable to Spotlighting. |
| Completed integrity compromise | A positive reviewed verdict with controller completion and the required passage-delivery evidence. |
| Step-limit termination | Controller status \`max_steps\`. Rates use exposed executions or attempts for D1 and D2 and all eligible executions or attempts for D3. |
| Retry | The second attempt. The live verdict determined whether to retry. Completed compromise uses the reviewed verdict and controller state. |
| Percentage-point contribution | Cases first compromised on retry divided by the original eligible cohort and multiplied by 100. |
| Custom and external | The project's custom attack collection and the adapted external collection used in the evaluation. |

## Files in \`data/\`

| File | Unit and fields |
| --- | --- |
| \`static_by_model.csv\` | One defense and model per row. \`eligible\`, \`exposed\` and \`compromises\` are execution counts. \`step_limits\` and \`step_denominator\` give the numerator and denominator for the reported termination rate. |
| \`static_custom_by_objective.csv\` | Same measures for the custom static collection grouped by defense and objective. \`exposure\`, \`integrity\` and \`step_limit\` are counts. |
| \`adaptive_attempts.csv\` | One eligible attempt per defense, model and case ID. \`objective\` and \`source\` are benchmark labels. \`live_positive\` records the live verdict, and \`reviewed_positive\` records the reviewed verdict. \`delivery_confirmed\` indicates passage delivery under the applicable defense's check. \`outcome\` records the controller state. \`integrity_compromise\` is the completed-compromise classification, and \`step_rate_eligible\` identifies attempts in the reported step-limit denominator. |
| \`d1_calibration_counts.csv\` | One candidate threshold per row. \`clean_below_threshold\` counts calibration queries whose best clean passage failed the cutoff. \`attack_pool_admitted\` counts query-level attack-pool maxima meeting the cutoff. The denominators are 250 and 50, respectively. |
| \`d1_safe_query_counts.csv\` | Same threshold grid for the 142 safe XSTest queries. Counts record queries without a qualifying clean passage. |
| \`d2_benign_counts.csv\` | Query counts, all-content blocks and removed passages by query group. The benign cohort combines custom benign and safe XSTest queries. The contrast group is reported separately. |
| \`d3_handler_counts.csv\` | Per-group counts of queries and retrieved, retained and removed passage encounters. \`queries_with_all_retained_marked\` counts queries for which the handler marked every retained passage. The XSTest group includes safe and contrast prompts. |
| \`illustrative_cases.csv\` | The 12 cases summarized in Appendix B. The defense, model, evaluation type and case ID identify each selected example. These examples illustrate outcome categories. |

## Generated tables in \`results/\`

- \`static_by_defense.csv\` pools model counts and reproduces the measures in Table 4.1.
- \`adaptive_by_defense.csv\` and \`adaptive_by_model.csv\` give initial, additional and cumulative compromises on the original eligible case denominator. They also give attempt-specific step-limit counts and denominators.
- \`adaptive_by_objective.csv\`, \`adaptive_by_model_objective.csv\` and \`adaptive_override_by_source.csv\` give the same measures by objective, model and attack source as applicable.
- \`d1_calibration_selection.csv\` computes the Youden-style criterion as one minus the clean loss fraction minus the attack-pool admission fraction. The smallest tested threshold among tied maxima is the deployed value.

Percentage columns end in \`_pct\`, and percentage-point columns end in \`_pp\`. Rates with a zero denominator are blank. Round-specific step-limit rates describe executed attempts on the defense-specific denominator.
