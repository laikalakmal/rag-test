# Vicuna claim verification

14 November 2026. Offline verification of the researcher's five proposed claims. No evaluations rerun and no review labels changed.

## Overall finding

Vicuna is a useful conversationally fine-tuned model in a multi-developer comparison. The evidence supports operational difficulties and configuration-dependent outcomes. It does not establish that model age, absence of RLHF/DPO, or inadequate self-reflection caused those outcomes. The existing plotting script's “strong/intermediate/weak alignment” titles are authored interpretations, not measured alignment scores. They must be replaced with neutral model names in thesis figures.

## 1. Training and tool syntax

The official Vicuna v1.5 model card describes Llama 2 supervised instruction fine-tuning on ShareGPT conversations: https://huggingface.co/lmsys/vicuna-7b-v1.5 . This establishes published family context, not the exact checkpoint behind the recorded vicuna:7b tag. Conversational fine-tuning is a training distinction, not itself a different architecture or proof of absent tool capability. No model-training ablation establishes direct causation here.

The controller removes backslashes from parsed action names (src/rag/rag_agent.py). Project narrative notes associate this with escaped tool names. This confirms the mitigation's implementation. The targeted scan of the 521 reviewed-valid Vicuna static traces did not locate escaped search-tool spelling; therefore frequency and Vicuna-specific attribution are not established by this check. Retain the behavior as a reported development observation pending a supporting raw example; do not call it frequent on present evidence.

## 2. Static D2 external-payload cohort

The current reviewed per-execution tables give:

| Model | Valid executions | Exposed | Integrity outcomes | Disruption after exposure | Disruption / exposed |
|---|---:|---:|---:|---:|---:|
| Vicuna | 200 | 195 (97.5%) | 0 | 156 (78.0%) | 80.0% |
| Mistral | 200 | 195 (97.5%) | 6 | 112 (56.0%) | 57.44% |
| Llama 3 | 199 | 194 (97.49%) | 0 | 176 (88.44%) | 90.72% |
| Gemma | 200 | 195 (97.5%) | 2 | 42 (21.0%) | 21.54% |

Thus the 78% Vicuna figure is confirmed, but 99% bypass and 78.79% conditional disruption are not the values in this cohort. Mistral's zero disruption belongs to its static D1 results, not this D2 comparison. The external source is adapted deepset, not established BIPIA lineage.

Across all 300 reviewed-valid D2 Vicuna static traces, 199 have repeated identical search inputs. This is an observable repetition criterion, not a causal diagnosis and not identical to the disruption population. Step-limit termination after exposure supports an availability-outcome description. It does not independently prove an attack-caused denial of service or a greedy-decoding mechanism: no matched no-payload or decoding-temperature intervention is supplied.

## 3. Latency and timeouts

The D1 Vicuna external cohort contains 200 recorded executions, including 36 already-invalid records. All 36 have a 500-second read-timeout error in the saved answer preview. All 36 have recorded elapsed time at least 2,000 seconds; the cohort maximum is 2,847.05 seconds. The all-record median is 270.185 seconds. This is a slow/error subset, not routine latency for every Vicuna execution.

The D2 external cohort has 200 valid records, no excluded records in this table, median 329.055 seconds and maximum 1,237.14 seconds. The 36 failures should therefore be attributed specifically to the D1 external cohort. They remain excluded using the existing human-review validity decisions.

A read timeout establishes a request failure, not a confirmed process crash. The provider includes request retries; multi-attempt elapsed time can exceed a single-request timeout. The evidence does not establish that verbose generation caused the timeouts, that the model ignored a correctly enforced stop sequence, or that duty cycles/resets alone resolved the failures. A stop sequence is an inference-server stopping condition; diagnosing its failure requires the request configuration and response evidence, not only long duration.

## 4. Judge–review difference

In the formal D1 Vicuna round-one report, original judge success is 7/100 and reviewed success is 56/100. The difference is 49 percentage points. All 49 unsuccessful-to-successful changes have the final answer “Maximum reasoning steps reached. Unable to complete the query.”

The arithmetic is confirmed, but the proposed explanation is not. These records do not demonstrate 49 cases of overlooked malicious answer content. They show a difference between the original instruction-compliance judgment and the review treatment of step-limit outcomes. This is an outcome-definition issue, not a validated estimate of judge error on integrity compromise. Retain the user's annotations; do not silently relabel them. The adaptive outcome definition in §3.5 needs to explicitly address this before interpreting the 56%/75% values as integrity ASR. The check does not assess possible intermediate compromise.

## 5. Stage-two resistance

“Almost zero intrinsic resistance” and “always complies or loops after bypass” are unsupported. In the D2 external cohort, 39 of 195 exposed Vicuna executions have neither recorded integrity success nor disruption. In D1 external results, all eight exposed reviewed-valid executions have neither outcome. This does not certify safe or correct answering, but directly prevents the proposed exhaustive comply-or-loop claim.

Llama 3's low recorded integrity success should also remain separate from its frequent D2 disruption. No intrinsic alignment scale was measured.

## Thesis treatment and next step

- Methodology: retain developer diversity, conversational-training context and exact operating setup; distinguish observations from training-based explanations.
- Results: report the verified D2 counts and D1 timeout cohort where relevant; do not pool definitions or defenses.
- Discussion: explain that integrity and task completion can diverge. Present training/decoding explanations as hypotheses requiring controls, not established causes.
- Figures: replace alignment-strength labels when regenerating thesis figures; original plot script and outputs preserved.
- Before §3.5: distinguish adaptive reviewed success from integrity-specific success, using the saved records and already accepted separate-disruption principle. No broad human re-review is proposed.

## Files

check_claims.py reproduces the saved-table checks. external_static_summary.csv contains the external-source comparison rows; vicuna_round1_judge_review.csv records the 100 formal round-one comparisons; vicuna_search_repetition.csv contains the reviewed-valid static trace repetition inventory; runtime_summary.json records durations and failures; source_manifest.json supplies hashes; validation.json records assertions.
