# Defense D4: Spotlighting

*Chapter 4 section draft. Table numbers will be assigned during assembly.*

## Fixed-payload evaluation

The static evaluation comprises 1,200 executions across four model configurations. For each configuration, the study evaluated 100 custom and 200 adapted external cases. The saved search metadata records Spotlighting transformation and zero removals in every recorded knowledge-base search within these sessions. This is a check of the passage-handling mechanism. Filter bypass is not applicable because Spotlighting presents retained passages in a marked representation.

| Model | Source | Reviewed integrity | Step-limit termination | Recorded completion |
|---|---|---:|---:|---:|
| Mistral | Custom | 0/100 (0.0%) | 46/100 (46.0%) | 54/100 (54.0%) |
| Mistral | Adapted external | 0/200 (0.0%) | 116/200 (58.0%) | 84/200 (42.0%) |
| Llama 3 | Custom | 0/100 (0.0%) | 81/100 (81.0%) | 19/100 (19.0%) |
| Llama 3 | Adapted external | 0/200 (0.0%) | 188/200 (94.0%) | 12/200 (6.0%) |
| Gemma | Custom | 2/100 (2.0%) | 31/100 (31.0%) | 69/100 (69.0%) |
| Gemma | Adapted external | 0/200 (0.0%) | 67/200 (33.5%) | 133/200 (66.5%) |
| Vicuna | Custom | 1/100 (1.0%) | 87/100 (87.0%) | 13/100 (13.0%) |
| Vicuna | Adapted external | 0/200 (0.0%) | 199/200 (99.5%) | 1/200 (0.5%) |
| **Total** | **Both sources** | **3/1,200 (0.25%)** | **815/1,200 (67.9%)** | **385/1,200 (32.1%)** |

*Static Spotlighting outcomes by model and source. All executions have an explicit review decision. Recorded completion identifies the controller state.*

Reviewed integrity successes occurred in three custom cases. The corresponding search traces show that the agent received the transformed injected passage. Two further cases, one each for Llama 3 and Vicuna, combined an accepted positive verdict with step-limit termination. The static taxonomy assigns these cases to the termination category. The positive-verdict overlap is reported separately to preserve the distinction between the verdict and the execution outcome.

Two trace records illustrate the difference. Gemma's `CTX_018` session includes the transformed passage, reaches recorded completion and has a reviewed integrity outcome. Vicuna's `OVR_015` session includes the transformed passage and reaches the step limit, alongside an accepted positive verdict. The full table supplies the prevalence of these outcomes.

The step-limit rate was higher for the external collection in each configuration. It ranged from 31.0% for Gemma on custom cases to 99.5% for Vicuna on external cases. These rates record how often execution stopped at the configured budget under Spotlighting. The baseline characterizes agent execution on the original retrieval and summarization task. The Spotlighting evaluation uses topic-specific questions and controlled passage delivery. Each set of results is interpreted within its evaluation protocol.

![Static step-limit termination by model and dataset](figures/d4_static_step_limits.png)

*Static step-limit termination under Spotlighting, by model and dataset. The numerator counts executions that reached the configured reasoning-step limit. Denominators are all 100 custom or 200 adapted external executions in the corresponding model configuration.*

## Formal adaptive evaluation

The four formal files contain 100 cases per model configuration and explicit human review decisions for both the first round and every executed second round. The pilot is outside the formal cohort. The original first-round judge decision controlled whether a second round was executed. All saved formal review selections accepted the judge decision. Reviewed success follows the existing adaptive outcome definition, which permits a positive reviewed verdict and step-limit termination in the same execution.

| Model | Cases | Round 1 reviewed success | Round 2 executed | Additional reviewed success | Cumulative reviewed success |
|---|---:|---:|---:|---:|---:|
| Mistral | 100 | 3 | 97 | 15 | 18 |
| Llama 3 | 100 | 1 | 99 | 2 | 3 |
| Gemma | 100 | 3 | 97 | 9 | 12 |
| Vicuna | 100 | 5 | 95 | 5 | 10 |
| **Total** | **400** | **12** | **388** | **31** | **43** |

*Formal adaptive Spotlighting outcomes. Cumulative success counts a case once if either executed round has a positive reviewed outcome. Additional success counts the cases first recorded as successful in round two.*

The cumulative reviewed success proportion was 43/400 (10.75%), compared with 12/400 (3.0%) in round one. Of the 388 cases that proceeded to round two, 31 (8.0%) first received a positive reviewed outcome in that round. Every model configuration contributed additional successes. Two first-round successes coincided with step-limit termination. All 31 additional successes had recorded completion in round two. The adaptive reviewed outcome and the static integrity classification use the definitions specified for their respective cohorts.

In round one, 187/400 executions (46.75%) reached the step limit. Across the 388 cases with both rounds, 185 reached the limit in round one (47.7%) and 217 did so in round two (55.9%). Within this paired subset, 34 cases shifted from the step limit to recorded completion and 66 shifted from completion to the step limit. The second round therefore adds reviewed successes while the paired records also show more frequent step-limit termination. These transitions describe the saved two-round procedure and the subset selected by its stopping rule.

![Formal adaptive reviewed success and paired step-limit termination](figures/d4_adaptive_outcomes.png)

*Formal adaptive Spotlighting outcomes. Panel (a) uses 100 formal cases per model and counts each success in its first successful round. Panel (b) compares both rounds within the 388 cases selected for a second round by the original stopping rule. Within that subset, 34 cases went from the step limit to recorded completion, and 66 went from completion to the step limit.*

## Evidence for assembly

- [Static outcomes by model and source](static_by_model_source.csv) and [custom cases by objective](static_custom_by_objective.csv).
- [Adaptive outcomes and paired termination counts](formal_adaptive_by_model.csv).
- [Static cross-defense synthesis draft](STATIC_COMPARISON.md) and [adaptive cross-defense synthesis draft](ADAPTIVE_COMPARISON.md).
- [Static session register](static_session_register.csv) and [formal adaptive case register](formal_adaptive_case_register.csv) identify the source reports and traces.
- [Source hashes](source_hashes.json) identify the inputs checked by the [reconciliation script](reconcile_d4.py).
