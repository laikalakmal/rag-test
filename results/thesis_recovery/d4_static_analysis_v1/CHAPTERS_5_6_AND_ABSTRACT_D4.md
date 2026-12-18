# Chapters 5–6 and abstract draft inserts

## Chapter 5 discussion

### Sections 5.1 and 5.3: Handling and agent behavior

Spotlighting broadens the staged interpretation developed for the filtering defenses. Under D1 and D2, screening can remove a passage before the model receives it. Under D4, the controller signals the passage's external provenance and forwards it in a marked representation. Transformation coverage establishes that the handling step was applied. The next observation is how the agent behaves after receiving the search result.

That distinction explains why the D4 results need two main outcomes. Reviewed integrity successes were rare in the static cohort, at 3/1,200, while 815/1,200 executions reached the step limit. Spotlighting therefore provides a case in which the observed integrity and execution profiles differ sharply. The 385 recorded completions establish the controller state. Judging whether the legitimate task was fulfilled would require its own assessment.

### Sections 5.2 and 5.8: Comparison scope

The static records show model- and source-specific differences. D2 and D4 shared the same first search inputs in 1,199 cases and identical submitted passage text where that text could be verified on both sides. D1 used a different first search input. These protocol observations help interpret why the same endpoint can be compared across configurations while each estimate still belongs to its own cohort. The baseline supplies context for the original summarization task. A study designed to estimate the cause of step-limit termination would need a matched control under the same evaluation conditions.

### Section 5.4: Adaptive outcomes and termination

Spotlighting recorded 43 reviewed successes over 400 formal cases, including 31 first recorded in round two. The paired termination figures tell a separate story. Within the 388 cases with both rounds, termination at the step limit increased from 185 to 217 cases. Some cases moved in the opposite direction and recorded completion in round two. Reporting both transitions preserves information about the behavior of the procedure. The observed changes apply to cases selected by the original stopping rule. They do not isolate the effect of feedback apart from the second attempt and the accompanying revision.

### Section 5.9: Extending the architecture

The evaluated Spotlighting configuration shows how the same testbed can accommodate a representation defense and compare its downstream outcomes with filtering defenses. Future layered configurations can combine passage selection with provenance cues or other controls. Their interactions require an evaluation of the actual combined system, using handling measures suited to each component and shared response and completion measures.

## Chapter 6 conclusion and future work

### Sections 6.1–6.2: Findings and contribution

The study evaluates relevance filtering, normalized pattern matching and Spotlighting using a common agentic retrieval testbed. The three mechanisms illustrate why document handling, reviewed outcomes and execution termination should be reported separately. The D4 records confirm that all observed static searches applied the transformation. The fixed-payload cohort produced three reviewed integrity successes and 815 step-limit terminations in 1,200 executions. The adaptive cohort produced 43 cumulative reviewed successes in 400 cases, with 31 additional successes recorded in the second round. These findings add evidence about how agents respond when retrieved content remains available in a marked representation.

The methodological contribution includes common trace outcomes for cross-defense comparison alongside measures that reflect each mechanism's operation. The comparison preserves differences in case coverage, inputs and recorded settings. This makes the resulting profiles inspectable and provides an evaluation structure that can accommodate future defenses.

### Section 6.3: Future work

A follow-up study could use matched clean and attack-bearing passages under the same task, initial search conditions, model artifacts and step budget. That design would help distinguish the causes of session noncompletion. It could also assess answer correctness for legitimate tasks under Spotlighting and compare additional defense mechanisms and combinations using the same review and termination definitions.

## Revised abstract

Agentic retrieval-augmented generation systems use external documents during execution, creating a boundary at which indirect prompt injection can occur. This study evaluates relevance filtering, normalized pattern matching and Spotlighting in a ReAct-style testbed with four local model configurations. The defended evaluation covers 3,554 fixed-payload executions and 1,198 formal adaptive cases under a bounded two-round procedure. The analysis distinguishes passage handling, reviewed outcomes and execution completion. Relevance filtering retained qualifying content for all 142 safe calibration queries at the selected threshold. Pattern matching removed none of 1,710 passage encounters in its benign evaluation. Spotlighting marked retrieved content while retaining it for the agent. Its static cohort recorded 3 reviewed integrity successes and 815 step-limit terminations in 1,200 executions. Its adaptive cohort recorded 43 cumulative reviewed successes in 400 cases, including 31 first recorded in round two. The findings show the value of measuring agent behavior alongside defense-specific handling. The study provides a traceable evaluation approach for comparing filtering and representation-based defenses within recorded configurations.
