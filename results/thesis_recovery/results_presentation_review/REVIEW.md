# Attack evaluation results

*Chapter 4 review excerpt · Figure letters indicate proposed placement.*

We ask three questions. How often did a fixed document compromise a completed answer? How many additional cases were compromised when the adaptive procedure could make a second attempt? How often did the agent exhaust its step budget? We report integrity and step-limit termination separately. Integrity attack success rate (ASR) is the proportion of eligible cases with a reviewed, completed compromise.

## Static and first-attempt adaptive integrity results

| Defense | Fixed document | First adaptive attempt |
|:---|---:|---:|
| D1 relevance filtering | 0/1,105 (0.00%) | 16/398 (4.02%) |
| D2 pattern matching | 15/1,214 (1.24%) | 15/400 (3.75%) |
| D3 Spotlighting | 3/1,200 (0.25%) | 10/400 (2.50%) |

D1 admitted an injected passage during at least one search in 92 of 1,105 fixed-document executions (8.33%). None of those 92 ended in a reviewed integrity compromise. D2 admitted the passage in 1,074 of 1,214 executions (88.47%). Fifteen exposed executions ended in compromise. This distinction matters in a retrieval system: a document can reach the agent while the agent continues to follow the user's request or otherwise avoids completing the injected objective.

Spotlighting marks retrieved content for the model, so filter bypass has no corresponding measure. Three of its 1,200 fixed-document executions ended in a completed compromise. Across all three defenses, the observed integrity ASR was higher on the first adaptive attempt than in the fixed-document cohort. Each static execution and each first adaptive attempt began without feedback from an earlier attempt in that case. Only cases with a negative first-round live judge verdict received a second attempt. The next section therefore reports results for those retries and their contribution to the cumulative rate in the original cohort. Differences in cohort composition and document preparation also affect the interpretation of the static and adaptive comparison.

*Figure A (planned). Fixed-document and first-attempt adaptive integrity ASR by defense. A paired-dot plot will label each estimate with its numerator and denominator. The common percentage axis will include zero so D1’s observed 0/1,105 is visible.*

\newpage

## Second-attempt and cumulative adaptive integrity results

A negative live judge verdict triggered a second attempt. Final classification used the reviewed verdict and the controller state for each executed attempt. Figure B follows each original cohort through this procedure and counts a case when it first records a completed compromise.

![Figure B. Completed integrity compromises across the adaptive evaluation. Blue gives first-attempt cases and orange gives additional cases first compromised on attempt two. Segment labels are case counts. Both segments use the original cohort denominator.](../adaptive_round_outcomes_v1/adaptive_integrity.png){ width=88% }

For D1, 38 additional cases brought cumulative integrity ASR from 4.02% to 13.57%. For D2, 21 additional cases raised it from 3.75% to 9.00%. For Spotlighting, 31 additional cases raised it from 2.50% to 10.25%. All three defenses therefore had completed compromises on retries. Among the cases actually retried, the respective rates were 38/383 (9.92%), 21/384 (5.47%) and 31/388 (7.99%).

## Step-limit termination

For D1 and D2, we ask how often the agent exhausted its budget **given that the injected passage reached it**. For D1 this occurred in 15/92 exposed fixed-document executions (16.3%), 88/397 exposed first adaptive attempts (22.2%) and 88/383 exposed second attempts (23.0%). For D2 the corresponding rates were 632/1,074 (58.8%), 121/312 (38.8%) and 155/377 (41.1%). These observations describe termination following exposure. Establishing the cause of an individual termination would require additional evidence.

**Spotlighting.** With marked content, the controller reached its limit in 815/1,200 fixed-document executions (67.9%), 187/400 first adaptive attempts (46.8%) and 217/388 second attempts (55.9%). Each denominator is the number of eligible executions in that condition. The second-attempt population comprises the cases selected for retry by the live judge.

*Figure C (planned). Step-limit termination by condition. Panel A will show D1 and D2 among exposed executions. A separately labelled Spotlighting panel will show termination among all eligible executions. Each point will carry its count and denominator.*
