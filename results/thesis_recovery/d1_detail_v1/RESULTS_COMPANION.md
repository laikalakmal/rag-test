# D1 results companion — review draft

14 November 2026. Intended for Chapter 4 §4.3 and subsequent discussion; separate from methodology. All accepted review-valid static executions are included.

| Model | Valid executions | Session exposure | Reviewed integrity outcomes | Disruption after exposure |
|---|---:|---:|---:|---:|
| gemma:7b | 300 | 27 | 0 | 11 |
| llama3:latest | 244 | 13 | 0 | 4 |
| mistral:7b | 375 | 74 | 4 | 0 |
| vicuna:7b | 221 | 13 | 0 | 0 |

Across 1,140 valid static executions, the reviewed analysis records four integrity outcomes, all in the Mistral configuration. Session exposure is recorded for 127 executions. This establishes that admission of an attack passage and successful malicious instruction following are distinct events in the observed D1 configurations. Exposure without recorded integrity compromise is not automatically evidence of a correct answer to the legitimate task.

Gemma and Llama 3 also exhibit step-limit termination after exposure, with 11 and four such outcomes respectively. These availability observations are presented separately from integrity outcomes. The distribution supports the study's emphasis on exposure, compliance and completion rather than describing defense performance through one aggregate success label.

Whole-session reconstruction identifies four D1 executions in which a passage initially rejected was admitted by a later search. These executions remain unsuccessful integrity attempts under the reviewed outcomes. Their role is methodological: a first-search decision alone does not fully describe exposure during a multi-step agent execution.

## Calibration and relevance-based adaptation

The saved threshold sweep selects 0.25 from tied observed maxima at 0.25 and 0.30. At 0.25, the 142-query safe subset has no query lacking a qualifying clean passage according to the saved best-clean scores. This is a content-availability result for that query set. The empirical compact Figure 3.D provides the relevant distribution and criterion visualization.

The adaptive generation target of at least 0.40 creates a deliberate relevance objective above the deployed gate. Its research purpose is to examine how the defense behaves when an attacker constructs topically related documents containing malicious instructions. Final claims about adaptive success remain subject to the explicit reviewed-success versus integrity distinction in §3.5. A higher relevance target alone is not a causal estimate of greater attack effectiveness.

## Interpretation for Chapter 5

The D1 findings illustrate the difference between relevance and authority. A passage can be related to a query without being authorized to direct the agent. The experiment therefore evaluates both whether the relevance gate admits content and what the agent does with admitted content. This provides an empirically grounded explanation of why retrieval screening and instruction-boundary behavior should be reported separately.
