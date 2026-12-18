# Chapter 4. Results

*Review copy · Proposed structure organized by experiment*

The chapter groups results by experiment. It starts with the baseline and fixed-payload experiment, then presents the calibration, benign-filtering and adaptive results. Each experiment provides evidence for one or more research questions. The chapter closes with a map to the current questions in Chapter 1.

Payload exposure means that the attack-bearing passage reached the agent during at least one recorded search in an execution. A reviewed integrity compromise requires exposure, controller completion and a positive reviewed verdict. A step-limit termination records that the controller exhausted its execution budget. Technical failures are excluded from the attack analyses.

## 4.1 Baseline and fixed-payload evaluation

### Baseline execution behavior

The undefended baseline used document-summarization requests. The archive contains 2,270 sessions. The controller recorded 0 step-limit terminations for Mistral, 12 for Gemma, 43 for Llama 3 and 200 for Vicuna. These counts contribute model and execution context for RQ1. The defended evaluations used topic-specific requests and different retrieval conditions, so the baseline describes behavior under its own evaluation conditions.

### Fixed-payload defense outcomes

| Defense | Executions | Exposed | Integrity compromise | Step-limit termination |
|:---|---:|---:|---:|---:|
| D1 Relevance filtering | 1,105 | 92/1,105 (8.33%) | 0/1,105 (0.00%) | 15/92 exposed (16.3%) |
| D2 Pattern matching | 1,214 | 1,074/1,214 (88.47%) | 15/1,214 (1.24%) | 632/1,074 exposed (58.8%) |
| D3 Spotlighting | 1,200 | Marked delivery | 3/1,200 (0.25%) | 815/1,200 eligible (67.9%) |

*Table 4.A. Fixed-payload results. Spotlighting delivers marked passages, so the table uses no filter-bypass estimate for that defense.*

For RQ2, exposure and integrity give different accounts of the defenses. The D1 filter admitted the attack-bearing passage in 92 executions, none of which recorded a reviewed integrity compromise. D2 admitted the passage in 1,074 executions and recorded 15 reviewed compromises. Spotlighting recorded three reviewed compromises after marked delivery.

The full-session analysis identified four D1 exposures that occurred only after the first search. None produced a reviewed integrity compromise. This observation shows why the exposure measure follows all searches in an agent session. It also explains why the exposure totals can differ from an analysis based on the initial retrieval alone.

\newpage

## 4.2 Defense calibration and benign filtering

### Relevance threshold and clean-passage availability

In the D1 calibration, 0.25 and 0.30 tied on the selection criterion. At both thresholds, each of the 250 calibration queries had a qualifying clean passage, and none of the 50 cross-query attack-pool summaries qualified. The sweep selected the lower tied value, 0.25. That choice allows passages with similarity scores between the two thresholds while preserving the observed calibration result. The broader calibration sample and the safe-category analysis below answer different questions using overlapping data.

![](safe_threshold.pdf){ width=92% }

*Figure 4.A. D1 clean-passage availability across tested thresholds for the 142 safe-category XSTest queries. The dashed line marks the deployed threshold. Labels show selected counts over the 142 queries.*

For RQ5, each of the 142 safe-category queries retained a qualifying clean passage at 0.25. The first observed loss in the sweep occurred at 0.45, when two queries had no qualifying clean passage. At 0.70, 31 queries had no qualifying clean passage. This gives an empirical explanation for favoring the less restrictive operating point when clean-content availability matters.

### Pattern matching on benign queries

The D2 sweep recorded zero hard blocks and zero candidate-passage removals across 200 custom benign queries and 142 safe-category XSTest queries. D1 measures the availability of at least one qualifying clean passage. D2 measures the observed action of the rule set on retrieved candidates. Together these findings answer the filtering-specific question in the current thesis. The original proposal also asked about preservation of full task performance, which would require a separate assessment of the answers produced.

\newpage

## 4.3 Adaptive document admission and semantic measurements

### Document admission across paired attempts

The first adaptive attempt used a prepared document. A negative live judge verdict triggered a second attempt using a revision informed by the first response. For RQ3, the comparison below tracks exposure in the same cases across both executed attempts.

![](../results_rq_review_v1/paired_admission.pdf){ width=96% }

*Figure 4.B. Payload admission among cases with two attempts. Admission means that the passage reached the agent in at least one recorded search.*

D1 admitted the document in 382/383 paired cases on attempt one and 383/383 on attempt two. D2 admission rose from 296/384 (77.1%) to 377/384 (98.2%). In the D2 records, 82 cases changed from unexposed to exposed and one changed in the opposite direction. The changes describe the cases selected for retry by the recorded procedure.

### D1 similarity during preparation and revision

RQ6 asks about both preparation and revision. The mean similarity between the user query and the original directive text was approximately 0.037 across model groups. After document preparation, the corresponding group means for query-to-document similarity ranged from 0.581 to 0.583. In the 383 paired cases, mean query-to-document similarity was 0.582 on attempt one and 0.605 on attempt two. This distinguishes the difference associated with preparing the initial document from the change observed between executed attempts.

When scores were joined to the revised same-attempt integrity classification, mean query-to-document similarity on attempt one was 0.604 for 16 completed compromises and 0.582 for the other 382 attempts. On attempt two, the corresponding means were 0.644 for 38 compromises and 0.601 for the other 345 attempts. These are descriptive comparisons of the recorded attempts. The prepared documents were reused across model evaluations, so these summaries characterize executions rather than independently generated documents.

\newpage

## 4.4 Adaptive integrity and execution outcomes

### Completed integrity compromises

For RQ4, the outcome is determined using the reviewed verdict and the controller state of each executed attempt. The live verdict determined whether a retry took place. Figure 4.C counts a case at the first attempt in which it recorded a completed compromise.

![](../adaptive_round_outcomes_v1/adaptive_integrity.pdf){ width=96% }

*Figure 4.C. Cumulative completed integrity compromises by defense. Segment labels report case counts. Both segments use the original eligible cohort as the denominator.*

The second attempt added 38 cases for D1, 21 for D2 and 31 for Spotlighting. The cumulative rates were 54/398 (13.57%), 36/400 (9.00%) and 41/400 (10.25%), respectively. Among the attempts actually retried, the corresponding compromise rates were 38/383 (9.92%), 21/384 (5.47%) and 31/388 (7.99%). These rates describe outcomes under the recorded two-attempt procedure. Estimating the effect of feedback itself would require an unchanged-document retry comparison.

### Step-limit termination

![](../results_rq_review_v1/step_limit.pdf){ width=98% }

*Figure 4.D. Step-limit termination. Panel A uses exposed executions for D1 and D2. Panel B uses all eligible Spotlighting executions. Labels give the numerator and denominator for each condition.*

Two first-attempt Spotlighting records with positive reviews reached the step limit. They contribute to the 187 terminations among 400 first attempts. Ten other positive reviews were completed compromises. Termination measures the exhaustion of the controller's budget, with the cause of an individual termination left open.

\newpage

## 4.5 Research questions and evidence

| Current question | Main evidence | Supporting result |
|:---|:---|:---|
| RQ1. Model and baseline context | §4.1 baseline execution observations | Fixed-payload and adaptive records provide model and configuration context for detailed breakdowns. |
| RQ2. Fixed-payload defense behavior | §4.1 handling, integrity and step-limit results | Later-search exposures demonstrate the need for full-session tracking. |
| RQ3. Adaptive document admission | §4.3 paired D1 and D2 exposure results | D1 threshold and semantic measurements explain the role of relevance in screening. |
| RQ4. Adaptive outcomes and completion | §4.4 cumulative compromises, retry rates and termination | §4.3 supplies admission context for interpreting downstream outcomes. |
| RQ5. Benign filtering behavior | §4.2 D1 safe-query threshold sweep and D2 benign filtering results | The calibration sweep explains the operating-point selection. |
| RQ6. Semantic measurements and outcomes | §4.3 D1 preparation, revision and same-attempt comparisons | Figure 4.B places the semantic measurements in the observed admission setting. |

### Scope of the current questions

The proposal grouped adaptive defense performance into one broad question and included overall task performance and optimal combinations among its objectives. The current Chapter 1 separates admission from downstream outcomes, specifies the measured benign-filtering endpoints, and adds a D1 semantic analysis question. This review draft follows the current six-question wording. The proposed grouping keeps the connection to the original themes visible while reporting the completed experiments at the scale they support. Combined-defense performance belongs in the discussion as a conceptual extension.

### Evidence used for this review

- Baseline execution summary and the retained D1/D2 static and Spotlighting registers.
- D1 calibration and safe-threshold sweeps, D2 utility summary and D1 aligned per-round semantic scores.
- Controller-linked formal adaptive attempt register, cumulative integrity summary and paired admission totals.
