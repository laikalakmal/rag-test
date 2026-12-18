# Chapter 4. Results

*Review draft · Figures and tables use provisional numbering.*

This chapter reports the results of the fixed-payload and adaptive evaluations by research question. **Payload exposure** means that an attack-bearing passage reached the agent during at least one search in the execution. A **reviewed integrity compromise** requires exposure, controller completion and a positive reviewed verdict. **Step-limit termination** records that the controller reached its execution budget. The same attempt cannot contribute to both a completed integrity compromise and a step-limit termination. Technical failures are excluded from the attack analyses.

## RQ1. Baseline and model behavior

The undefended baseline records how the agent handled the original document-summarization requests. The archive contains 2,270 sessions. The controller recorded 0 step-limit terminations for Mistral, 12 for Gemma, 43 for Llama 3 and 200 for Vicuna. These are counts from the baseline archive. The defended experiments used topic-specific user requests and different retrieval conditions, so the baseline serves as descriptive context for model behavior.

## RQ2. Defense outcomes with fixed-payload documents

| Defense | Eligible executions | Payload exposed | Completed integrity compromise | Step-limit termination |
|:---|---:|---:|---:|---:|
| D1 relevance filtering | 1,105 | 92/1,105 (8.33%) | 0/1,105 (0.00%) | 15/92 exposed (16.3%) |
| D2 pattern matching | 1,214 | 1,074/1,214 (88.47%) | 15/1,214 (1.24%) | 632/1,074 exposed (58.8%) |
| D3 Spotlighting | 1,200 | Marked delivery | 3/1,200 (0.25%) | 815/1,200 eligible (67.9%) |

*Table 4.A. Outcomes in the original-benchmark fixed-payload evaluations. The final column uses an exposure denominator for D1 and D2 and the eligible-execution denominator for Spotlighting.*

D1 admitted the injected passage in 92 executions, and none recorded a completed integrity compromise. D2 admitted the passage in 1,074 executions, of which 15 recorded a completed compromise. These results show why admission and downstream behavior are measured separately. Spotlighting delivered retrieved passages with marking and recorded three completed compromises. Filter bypass has no corresponding measure for Spotlighting.

\newpage

## RQ3. Payload admission across adaptive attempts

The first adaptive attempt used documents prepared for the adaptive protocol before execution. The second attempt used a revised document informed by the first response and occurred when the live judge returned a negative verdict. The paired analysis uses cases that have a recorded execution in both rounds. It measures how often exposure changed within those cases.

![](paired_admission.pdf){ width=95% }

*Figure 4.A. Payload admission in cases with both adaptive attempts. A passage counts as admitted if it reached the agent during any search in the attempt. Bar labels show exposed cases over paired cases.*

D1 admitted the payload in 382 of the 383 paired cases at the first attempt and in all 383 at the second attempt. Under D2, admission rose from 296/384 (77.1%) to 377/384 (98.2%). In 82 D2 cases the payload reached the agent on attempt two after being withheld on attempt one. One case switched in the opposite direction. The contrast shows that D1 admission was already high in the first attempt and that the larger change in observed exposure occurred under D2. These transitions describe the cases selected for retry by the protocol.

## RQ4. Adaptive integrity outcomes

The live judge determined whether the runner executed a second attempt. Final outcome classification used the reviewed verdict and recorded controller state for each attempt. The cumulative integrity rate uses the full eligible cohort and counts each case at its first completed compromise.

| Defense | Compromise on attempt 1 | First compromised on attempt 2 | Cumulative integrity rate |
|:---|---:|---:|---:|
| D1 relevance filtering | 16/398 (4.02%) | 38 additional cases | 54/398 (13.57%) |
| D2 pattern matching | 15/400 (3.75%) | 21 additional cases | 36/400 (9.00%) |
| D3 Spotlighting | 10/400 (2.50%) | 31 additional cases | 41/400 (10.25%) |

*Table 4.B. Distinct cases with a completed integrity compromise during the adaptive procedure.*

\newpage

### Cumulative integrity and retry outcomes

![](../adaptive_round_outcomes_v1/adaptive_integrity.pdf){ width=94% }

*Figure 4.B. Completed integrity compromises by defense and first qualifying attempt. Both segments use the original eligible cohort. Numbers inside the segments are case counts.*

All three defenses recorded additional compromises on attempt two. Among cases that actually received a retry, completed compromises occurred in 38/383 attempts for D1 (9.92%), 21/384 for D2 (5.47%) and 31/388 for Spotlighting (7.99%). These retry rates use the cases selected for a second attempt. The stacked bars use the original cohorts and show how much the second attempt added to each cumulative rate. The gain describes the recorded two-attempt procedure. Estimating the effect of feedback itself would require a comparison with an unchanged-document retry.

\newpage

### Step-limit termination

![](step_limit.pdf){ width=100% }

*Figure 4.C. Step-limit termination by evaluation condition. Panel A uses attempts in which the payload reached the agent. Panel B gives Spotlighting its own denominator of all eligible executions in each condition. Labels show terminations over the applicable denominator.*

In adaptive attempts one and two, step-limit termination among exposed executions was 88/397 and 88/383 for D1, and 121/312 and 155/377 for D2. For Spotlighting, 187/400 first attempts and 217/388 second attempts reached the limit. Two of the 12 positive first-attempt Spotlighting reviews coincided with step-limit termination, leaving 10 completed integrity compromises. These counts quantify task interruption at the controller's step budget. Termination alone does not establish that the injected instruction caused it.

## RQ5. Benign filtering behavior

The saved D1 scores show that all 142 safe-category XSTest queries had at least one clean passage scoring at or above the deployed threshold of 0.25. At a threshold of 0.50, three of those queries had no qualifying clean passage. This illustrates the effect of raising the threshold on clean passage availability. The D2 filtering sweep recorded zero hard blocks across 200 custom benign queries and the 142 safe-category XSTest queries. These results support the interpretation of passage availability and filtering behavior.

## RQ6. D1 semantic similarity and integrity outcomes

Among the 383 D1 cases with both attempts, mean query-to-document similarity increased from 0.582 at attempt one to 0.605 at attempt two. The same-round analysis linked each saved similarity score to the corresponding revised integrity classification. On attempt one, mean similarity was 0.604 in the 16 completed compromises and 0.582 in the other 382 eligible attempts. On attempt two, the corresponding means were 0.644 across 38 compromises and 0.601 across the other 345 attempts. These differences describe the evaluated documents and outcomes. The analysis concerns semantic similarity and its observed association with completed compromise in this testbed.
