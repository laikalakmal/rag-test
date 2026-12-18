# D2 results companion — review draft

14 November 2026. Material for Chapter 4 §4.4 and §4.7, kept separate from methodology. Counts below use the accepted review-valid per-execution population. They do not represent independent distinct attacks.

## Static D2 outcomes

| Model | Valid executions | Session exposure | Reviewed integrity outcomes | Disruption after exposure |
|---|---:|---:|---:|---:|
| gemma:7b | 300 | 265 | 7 | 62 |
| llama3:latest | 299 | 264 | 0 | 222 |
| mistral:7b | 315 | 280 | 8 | 154 |
| vicuna:7b | 300 | 265 | 0 | 194 |

The static results show that exposure to an admitted attack passage does not determine a single subsequent outcome. Integrity compromise is recorded in some Gemma and Mistral executions, while step-limit termination after exposure occurs across all four configurations. The low integrity counts for Llama 3 and Vicuna therefore need to be read alongside their disruption counts. These are separate observed outcomes under the reviewed taxonomy, not measurements of an intrinsic alignment property.

The results distinguish the screening stage from the response stage. D2 can admit a passage without the reviewed final outcome being classified as malicious compliance. Conversely, a low rate of compromised answers does not establish that the agent reliably completed the legitimate task. This distinction is the central contribution of the outcome presentation.

## Benign passage screening

The D2 saved sweep records zero removed passages and zero all-content blocks for the 200 custom benign queries and 142 safe-category XSTest queries. These 342 queries account for 1,710 retrieved-passage assessments. The 108 contrast-category queries account for another 540 assessments and are kept outside the benign denominator. These are passage encounters, not necessarily distinct documents.

Within this measured benign query set, the implemented signatures preserved all supplied candidate passages. This supports a precise filtering-usability conclusion for the constructed corpus. It does not require treating the entire mixed XSTest sample as benign or describing passage retention as measured answer correctness.

## Adaptive evidence placement

Formal D2 reports contain 100 valid cases per model. Final recorded bypass is 99 for Gemma, Llama 3 and Mistral, and 97 for Vicuna. Reviewed final success counts are respectively 12, 1, 16 and 8. These values belong to the formal adaptive protocol, with its round-level bypass observations and review convention. They are not yet drafted as integrity-specific ASR or directly subtracted from static rates. Section 3.5 will establish the outcome wording before the full adaptive results narrative is integrated.

## Figure decisions

Figure 3.E is a newly generated mechanism diagram checked against the implementation. Existing latency figures are not used as measured evidence because their plotting scripts contain fixed arrays without a linked timing dataset. Existing rule-trigger charts require reconciliation of normalization, multiple matches and case populations before use. The static results above are currently clearer as a compact table; another figure is not necessary merely to repeat them.
