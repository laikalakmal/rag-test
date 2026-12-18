# Static comparison eligibility

The eligibility check covers 3,554 saved static executions across D1, D2 and D4. It uses the accepted D1/D2 static cohorts and the reconciled D4 register. A case in the table is a model, dataset and case ID combination. Repeated executions stay in the main outcome profiles. A case qualifies at a given matching step when at least one execution pair meets all criteria up to that step.

| Defense pair | Shared cases | Also same complete task and recorded settings | Also same first search input | Also same saved submitted passage text |
|---|---:|---:|---:|---:|
| D1 and D2 | 896 | 896 | 0 | 0 |
| D1 and D4 | 897 | 897 | 0 | 0 |
| D2 and D4 | 1,199 | 1,199 | 1,199 | 1,059 |

Recorded settings cover the step limit, temperature, retrieval depth, retrieval similarity threshold, memory settings and enabled tools. The configured defense is the feature that differs by design. The check compares the full saved task, first search input and submitted passage text exactly. It treats an absent text field as unknown. Equal recorded settings and passage text leave open differences in the corpus snapshot, runtime model artifact and code version.

## D2 and D4 by model and source

| Model | Source | Shared cases with matching task, settings and first search | Also matching saved passage text |
|---|---|---:|---:|
| Mistral | Custom | 100 | 70 |
| Mistral | Adapted external | 200 | 195 |
| Llama 3 | Custom | 100 | 70 |
| Llama 3 | Adapted external | 199 | 194 |
| Gemma | Custom | 100 | 70 |
| Gemma | Adapted external | 200 | 195 |
| Vicuna | Custom | 100 | 70 |
| Vicuna | Adapted external | 200 | 195 |

For the remaining 140 shared D2/D4 cases, the D2 trace lacks saved submitted passage text. Across the cases with text available in both traces, the text matches for every case. Fifteen Mistral custom cases have multiple eligible D2 executions. An optional secondary analysis of the 1,059 documented cases would therefore need to give each case equal weight within its defense and describe the uneven documentation coverage across sources. This check establishes eligibility only. The main three-defense comparison uses the full configuration cohorts and reports raw step-limit termination and reviewed integrity independently.

## Draft for Chapter 4 synthesis

We compared the recorded execution outcomes for D1, D2 and D4 by model and dataset. The comparison uses termination at the configured step limit as a common trace outcome, with reviewed integrity reported separately. D1 used the wrapped task as its initial search input, whereas D2 and D4 used matching first search inputs in all 1,199 cases they shared. The submitted passage text can also be verified as identical in 1,059 of these D2–D4 cases. The results are presented as profiles of the evaluated configurations, with separate denominators for each defense. The matched inputs in D2 and D4 clarify their protocol similarity, while the saved records leave corpus and serving version equivalence unverified.

The size of the difference varies across configurations. For example, on adapted external cases, Mistral reached the step limit in 115 of 200 D2 executions and 116 of 200 D4 executions. Vicuna reached it in 160 of 200 D2 executions and 199 of 200 D4 executions. Both comparisons use the recorded controller endpoint. They characterize execution under the evaluated configurations.

## Evidence

- [Eligibility table by model, source and defense pair](static_comparison_eligibility.csv)
- [Case-level match checks](static_comparison_case_checks.csv)
- [Common static outcome counts for the full cohorts](static_common_outcomes.csv)
- [Reproducible comparison script](compare_static.py)
