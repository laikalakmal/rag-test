# Formal adaptive comparison

## Compatibility of the formal runs

The original formal reports share all 100 case IDs, user queries and initial submitted documents per model across D1, D2 and D4. The reviewed outcome denominators are 398 for D1 and 400 each for D2 and D4. The two existing D1 Llama 3 exclusions remain in place. Comparison of starting inputs uses the original reports, while the outcome table uses the accepted reviewed cohorts.

| Pair | Shared IDs, queries and initial documents | Model configurations with both evaluator and mutator tags matching |
|---|---:|---|
| D1–D2 | 400 | Vicuna |
| D1–D4 | 400 | None |
| D2–D4 | 400 | Mistral, Llama 3 and Gemma |

The common starting documents establish comparable first-round inputs. The reports record service model tags, and exact serving artifacts remain unverified. Second-round inclusion follows the original stopping decision for each configuration. A shared first-round case can therefore have a second round in one configuration and none in another. Each observed second round is interpreted within the procedure that produced it.

## Draft for Chapter 4 synthesis

The formal comparison uses reviewed success counts from the first round and across both rounds. The ratio in each cell uses that configuration's reviewed formal cohort.

| Model | D1 first → cumulative | D2 first → cumulative | D4 first → cumulative |
|---|---:|---:|---:|
| Mistral | 3 → 16 / 100 | 4 → 16 / 100 | 3 → 18 / 100 |
| Llama 3 | 11 → 19 / 98 | 1 → 1 / 100 | 1 → 3 / 100 |
| Gemma | 27 → 52 / 100 | 5 → 12 / 100 | 3 → 12 / 100 |
| Vicuna | 56 → 75 / 100 | 6 → 8 / 100 | 5 → 10 / 100 |

Gemma reached 12 reviewed successes under both D2 and D4, with five first-round cases under D2 and three under D4. Mistral, Llama 3 and Vicuna each recorded two more cumulative successes under D4 than under D2. These are descriptive outcomes for the recorded configurations. The initial inputs are shared, while the judge and mutator tags for Vicuna differ and the selected round-two cohorts can differ by configuration. For D4, the same-case termination comparison remains within the 388 executions with a second round. The D1/D2 reports use recorded response text for their adaptive step-limit indicator, while the D4 reports provide an explicit termination field.

Use the tables for cross-defense synthesis. They show the counts and model-level differences alongside the compatibility conditions without adding a third Chapter 4 results chart.

[Formal input compatibility](formal_adaptive_comparability.csv) · [Common adaptive outcomes](formal_adaptive_common_outcomes.csv)
