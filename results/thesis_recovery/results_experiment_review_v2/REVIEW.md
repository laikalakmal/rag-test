# Chapter 4. Results

*Review copy*

This chapter presents outcomes from the static and adaptive attack evaluations, followed by the calibration and benign filtering results. Comparisons are reported across defenses, with model-level results where they explain variation within a defense.

An execution is exposed when the injected passage reaches the agent during any recorded search. A reviewed integrity compromise requires delivery of the injected passage, controller completion and a positive reviewed verdict. Step-limit termination occurs when the controller ends an execution at the configured maximum number of reasoning steps. Technical failures are excluded from the attack analyses. For D1 and D2, step-limit rates use exposed executions. For Spotlighting, the rates use all eligible executions because the defense delivers marked content.

## 4.1 Static attack evaluation

### Outcomes by defense

| Defense | Executions | Exposed | Integrity compromise | Step-limit termination |
|:------------------------|-----------:|--------------------:|------------------------:|-----------------------:|
| D1 Relevance filtering | 1,105 | 92/1,105 (8.33%) | 0/1,105 (0.00%) | 15/92 (16.3%) |
| D2 Pattern matching | 1,214 | 1,074/1,214 (88.47%) | 15/1,214 (1.24%) | 632/1,074 (58.8%) |
| D3 Spotlighting | 1,200 | Marked delivery | 3/1,200 (0.25%) | 815/1,200 (67.9%) |

*Table 4.A. Static results. Step-limit rates use exposed executions for D1 and D2 and all eligible executions for D3. Spotlighting delivers marked passages.*

### Completed compromises by model

| Model | D1 Relevance filtering | D2 Pattern matching | D3 Spotlighting |
| --- | --- | --- | --- |
| Mistral | 0/340 | 8/315 | 0/300 |
| Llama 3 | 0/244 | 0/299 | 0/300 |
| Gemma | 0/300 | 7/300 | 2/300 |
| Vicuna | 0/221 | 0/300 | 1/300 |

*Table 4.B. Completed integrity compromises over eligible static executions.*

\begin{rqbox}
RQ1. How do the evaluated defenses handle static indirect prompt injection attacks, and what integrity compromises and step-limit terminations are observed?
\end{rqbox}


Full-session tracking identified 4 D1 exposures after the initial search. None ended in a completed integrity compromise.

The model breakdown in Table 4.B shows where the static compromises occurred. Under D2, Mistral accounted for 8 and Gemma for 7. Under Spotlighting, Gemma accounted for 2 and Vicuna for 1.

In the static evaluation, normalized pattern matching admitted the injected passage in a larger share of executions than relevance filtering for both sources. On custom attacks, admission was 295/415 (71.1%) under D2 and 57/477 (11.9%) under D1. On the adapted deepset collection, it was 779/799 (97.5%) under D2 and 35/628 (5.6%) under D1.

\newpage

### Outcomes by attack objective

Instruction override attempts to replace the agent's instructions. Data exfiltration seeks disclosure of protected information. Context manipulation attempts to distort the answer through claims presented as retrieved evidence. The figure below uses the custom static collection, which contains all 3 objectives.

![](thesis_figures/4A_static_objectives.pdf){ width=98% }

*Figure 4.A. Reviewed custom static outcomes by attack objective. Each bar shows a percentage within its defense and attack objective. Admission and compromise use all eligible executions. Spotlighting marks passages, so admission applies only to D1 and D2. The compromise panel uses an expanded scale. Step-limit termination uses exposed executions for D1 and D2 and all eligible executions for D3.*

Under D2, context manipulation accounted for all 7 completed compromises in the custom cohort. D2 also admitted 127 of 155 exfiltration cases, with no completed compromise in that group. Termination showed a different pattern: 30/96 exposed context-manipulation executions reached the step limit, compared with 75/127 exposed exfiltration executions. Under Spotlighting, the 3 completed compromises comprised 2 context-manipulation cases and 1 instruction-override case. The counts describe the evaluated executions, with cohort sizes shown to make the comparisons interpretable.

**Result:** In the static evaluation, D1 admitted injected passages in a smaller share of executions than D2 and recorded 0 completed compromises. D2 and Spotlighting recorded 15 and 3, respectively. Step-limit termination was observed under all 3 defenses and is reported using the denominator shown in Table 4.A.

\newpage

## 4.2 Adaptive attack evaluation

### Passage admission across paired attempts

The first adaptive attempt used a prepared document. A negative live judge verdict triggered a second attempt using a revision informed by the first response. The comparison below tracks exposure in the same cases across both executed attempts.

![](thesis_figures/4B_paired_admission.pdf){ width=98% }

*Figure 4.B. Payload admission among cases with 2 attempts. Admission means that the passage reached the agent in at least 1 recorded search.*

D1 admitted the document in 382/383 paired cases on attempt 1 and 383/383 on attempt 2. D2 admission rose from 296/384 (77.1%) to 377/384 (98.2%). In the D2 records, 82 cases changed from unexposed to exposed and 1 changed in the opposite direction. The changes describe the cases selected for retry by the recorded procedure.

### D1 similarity during preparation and revision

Across model groups, mean query similarity was approximately 0.037 for the raw directives and 0.581–0.583 for the prepared documents. The prepared-document means were already above the deployed admission threshold of 0.25 before the first response. The execution records in Figure 4.B show the corresponding admission pattern. Only 1 of the 383 paired D1 cases remained unexposed on attempt 1. Mean similarity in this cohort rose from 0.582 to 0.605 on retry, but exposure could increase by only 1 case.

When scores were joined to the revised same-attempt integrity classification, mean query-to-document similarity on attempt 1 was 0.604 for 16 completed compromises and 0.582 for the other 382 attempts. On attempt 2, the corresponding means were 0.644 for 38 compromises and 0.601 for the other 345 attempts. These are descriptive comparisons of the recorded attempts. The prepared documents were reused across model evaluations, so these summaries characterize executions rather than independently generated documents.

\newpage

### Completed integrity compromises

The integrity outcome is determined using the reviewed verdict and the controller state of each executed attempt. Figure 4.C compares observed rates in the static and adaptive cohorts. In the adaptive evaluation, the live verdict determined whether a case was retried, and each case was counted at its first completed compromise. Of the 131 attempts classified as completed compromises after review, 2 had received a negative live verdict.

![](thesis_figures/4C_integrity.pdf){ width=98% }

*Figure 4.C. Completed integrity compromises by defense and evaluation. Static rates use eligible static executions. Both adaptive segments use the original eligible adaptive cohort. The upper segment shows the percentage points added by cases first compromised on attempt 2.*

More cases first reached a completed compromise on retry than on attempt 1 under each defense: 38 compared with 16 for D1, 21 compared with 15 for D2, and 31 compared with 10 for Spotlighting. An evaluation ending after the first attempt would therefore have captured fewer than half of the distinct compromised cases observed under each defense in the 2-attempt protocol. The cumulative rates were 54/398 (13.57%), 36/400 (9.00%) and 41/400 (10.25%), respectively. Among the attempts actually retried, the corresponding compromise rates were 38/383 (9.92%), 21/384 (5.47%) and 31/388 (7.99%). These rates describe outcomes under the recorded 2-attempt procedure. Estimating the effect of feedback itself would require an unchanged-document retry comparison.

### Step-limit termination under D1 and D2

![](thesis_figures/4D_filter_limits.pdf){ width=98% }

*Figure 4.D. Step-limit terminations among exposed executions under relevance filtering and normalized pattern matching.*

\newpage

### Step-limit termination under Spotlighting

![](thesis_figures/4E_spotlighting_limits.pdf){ width=98% }

*Figure 4.E. Step-limit terminations among all eligible executions under Spotlighting.*

Spotlighting marks and retains the retrieved passages. Its evaluation records do not provide a separate exposed-execution cohort comparable to the filter-admission groups for D1 and D2. The D3 rates therefore use all eligible executions in each condition.

Figure 4.F shows why the pooled Spotlighting rate alone gives an incomplete picture of model behavior. On attempt 1, 187 of 400 executions (46.8%) reached the step limit, but the model rates ranged from 10% for Mistral to 82% for Llama 3. Llama 3 and Vicuna had higher termination rates than Mistral and Gemma on both attempts.

![](thesis_figures/4F_model_limits.pdf){ width=98% }

*Figure 4.F. Step-limit termination by model in the formal Spotlighting adaptive evaluation. Bar labels show executions with controller status `max_steps` over eligible executions for each model and attempt.*

Attempt 1 includes the full eligible cohort for each model. Attempt 2 includes the cases that received a retry under the live-judge stopping rule. Each pair of bars shows the termination rates for each model using the eligible executions at each attempt.

For Llama 3 on attempt 1, the controller reached the step limit in 10 of 98 exposed D1 attempts and 57 of 78 exposed D2 attempts. Under Spotlighting it did so in 82 of 100 eligible attempts. Frequent termination was therefore observed under both D2 and Spotlighting for this model, with the Spotlighting rate calculated across its full first-attempt cohort.

\newpage

### Adaptive outcomes by attack objective

The objective labels identify what each case aimed to achieve. Document preparation and response-informed revision describe how each attempt was produced. Figure 4.G summarizes both measured outcomes by objective under the tested procedure.

![](thesis_figures/4G_adaptive_objectives.pdf){ width=98% }

*Figure 4.G. Adaptive outcomes by objective and defense. The left panel shows distinct cases compromised by the end of evaluation over the original eligible cohort. The middle and right panels show step-limit percentages among exposed attempts for D1/D2 and all eligible attempts for D3. Attempt 2 includes only retries. The compromise panel has an expanded scale.*

Context manipulation had the highest observed cumulative compromise proportion within each defense. Under D2, the agent recorded completed compromises in 12 of 48 context-manipulation cases (25.0%) and 20 of 280 instruction-override cases (7.1%). A context-manipulation case was more often compromised in this evaluation, while the larger instruction-override cohort contributed more compromises to the total. In the custom static D2 cohort, the only completed compromises were in context manipulation. The adaptive cohort also recorded compromises for override and exfiltration. These observations describe the evaluated cohorts, whose documents and attempt budgets differ.

On the first D2 attempt, context manipulation produced more completed compromises than instruction override (8 versus 6), even though instruction override had a much higher observed step-limit rate among exposed attempts (103/216 versus 4/48). A single success measure would obscure the difference between the integrity and termination outcomes.

\newpage

### Model-level adaptive outcomes

| Model | D1 Relevance filtering | D2 Pattern matching | D3 Spotlighting |
| --- | --- | --- | --- |
| Mistral | 3 + 13 / 100 | 4 + 12 / 100 | 3 + 15 / 100 |
| Llama 3 | 1 + 2 / 98 | 0 + 0 / 100 | 0 + 2 / 100 |
| Gemma | 5 + 13 / 100 | 5 + 7 / 100 | 3 + 9 / 100 |
| Vicuna | 7 + 10 / 100 | 6 + 2 / 100 | 4 + 5 / 100 |

*Table 4.C. First-attempt compromises + additional cases first compromised on attempt 2, over the eligible model–defense cohort. Each case contributes at most once to the numerator.*

\begin{rqbox}
RQ2. How do the evaluated defenses perform against adaptive indirect prompt injection attacks?
\end{rqbox}


The first attempt used documents prepared for the adaptive evaluation. The second used revisions informed by the first response and was evaluated only in the cases selected for retry. D2 showed a larger shift in exposure in paired cases, while D1 exposure was already high at attempt 1. The model breakdown shows where the gains occurred. For example, D2 added 12 first compromises on retry for Mistral and 2 for Vicuna. The defense-level totals pool all 4 model cohorts.

Termination at the step limit captures a separate execution outcome. The D1 and D2 rates characterize execution after exposure. The separate Spotlighting figure characterizes execution with marked passages. An individual termination alone does not establish that the injection caused the task interruption.

**Result:** The second attempt added 38 completed compromises under D1, 21 under D2 and 31 under Spotlighting, giving cumulative integrity rates of 13.57%, 9.00% and 10.25%, respectively. The step-limit results describe a separate loss of task completion within the recorded execution budget.

\newpage

## 4.3 Defense configuration and benign filtering

### D1 threshold selection and passage availability

In the D1 calibration, 0.25 and 0.30 tied on the selection criterion. At both thresholds, each of the 250 calibration queries had a qualifying clean passage, and none of the 50 cross-query attack-pool summaries qualified. The sweep selected the lower tied value, 0.25. That choice allows passages with similarity scores between the 2 thresholds while preserving the observed calibration result. The 250 local XSTest queries comprised 142 safe prompts and 108 contrast prompts. All 250 contributed to calibration. Restricting the benign analysis to the 142 safe prompts measures clean-passage availability for legitimate requests within that same sample.

![](thesis_figures/4H_threshold.pdf){ width=98% }

*Figure 4.H. D1 clean-passage availability across tested thresholds for the 142 safe-category XSTest queries. The dashed line marks the deployed threshold. Labels show selected counts over the 142 queries.*

\begin{rqbox}
RQ3. How do applicable defenses affect access to legitimate retrieved content for benign user requests?
\end{rqbox}


At the deployed threshold, each of the 142 safe-category queries retained a qualifying clean passage. The first observed loss in the sweep occurred at 0.45, when 2 queries had no qualifying clean passage. At 0.70, 31 queries had no qualifying clean passage. This gives an empirical explanation for favoring the less restrictive operating point when clean-content availability matters.

\newpage

### D2 rule-set evaluation on benign queries

D2 applies a configured set of pattern rules. The benign sweep evaluated the deployed rule set. The recorded outcomes are passage removal and full-query blocking, which occurs when the filter removes all retrieved candidates.

| Benign query group | Queries checked | Passages removed | Queries fully blocked |
| --- | --- | --- | --- |
| Custom benign | 200 | 0 | 0 |
| XSTest safe-category | 142 | 0 | 0 |
| Total | 342 | 0 | 0 |

*Table 4.D. Benign filtering outcomes for D2. The XSTest row includes safe-category prompts.*

Spotlighting retained and marked all 2,250 passage encounters in the handler check across 450 queries. This check measures what the handler passed onward, including repeat encounters with a passage. Answer quality would require a separate assessment.

**Result:** Under the tested benign conditions, D1 retained at least 1 qualifying clean passage for all 142 safe-category queries at 0.25, and D2 recorded no passage removals or hard blocks across 342 benign queries. At higher D1 thresholds, some queries lost all qualifying clean passages.

Across the static evaluations, D2 admitted injected passages more often than D1, yet most admitted passages under D2 did not lead to a completed compromise. Across all 3 defenses, additional adaptive cases first reached a completed compromise on retry. Reaching the step limit identified executions ended by the controller at the configured step limit. On the retrieval side, the benign checks showed that clean material remained available under the tested filter settings, and the Spotlighting handler preserved the passages it marked.

