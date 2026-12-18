from workflow import P,mark
body=r'''## 6.3 Future Work

The next research steps follow from the stages and measurements established in this thesis. They extend the evidence in defined ways: strengthen attribution, include the probability of encountering malicious content, assess authorized-task quality, and examine additional mechanisms. The proposals below are prospective investigations; their outcomes remain to be established. Table 6.2 summarizes a practical order of work and the evidence each stage would add.

### 6.3.1 Establish matched comparisons and separate adaptive effects

A first priority is a comparison using common user tasks, document identities, search-input construction and recorded serving conditions across undefended and defended configurations. The same outcome definitions should apply to each condition. This would provide a clearer basis for attributing differences to the configured defense while retaining the mechanism-specific records that explain its decision. Model comparisons could similarly preserve artifact and controller conditions before examining one factor at a time.

The contribution of feedback can be examined through an equal-budget comparison. Candidate conditions could include a second execution of the unchanged document, a newly generated document without response information, and a revision using that information. Each would have the same target-evaluation allowance. This design would distinguish the opportunity to try again from the information used to construct the next document. It would extend the current observed two-round progression with a defined comparison of its components.

The outcome set should include legitimate-task performance as well as the attacker objective. AgentDojo's separation of benign utility, utility under attack and targeted success provides a relevant precedent for that broader assessment, although the tasks and implementation would need to be specified for the extended testbed @cite{agentdojo}.

### 6.3.2 Extend controlled delivery to natural retrieval

A natural-retrieval extension would place adversarial material in the searchable collection and allow the ordinary selection process to determine whether it appears among the candidates. The experiment should record retrieval participation before defense admission and downstream response. Passage rank, insertion location and the available attacker control would then become explicit parts of the threat model.

This would complement the present controlled-delivery design. The current procedure provides a known opportunity to inspect a supplied passage; a corpus-level experiment would add evidence about obtaining that opportunity. CorruptRAG illustrates the relevance of this earlier stage through poisoning with a single text in the knowledge collection. Its threat model motivates the extension without supplying a retrieval probability for the current system @cite{corrupt}.

Keeping retrieval and handling records linked would preserve the staged interpretation. An unencountered attack, a retrieved but rejected passage and an admitted passage with an unsuccessful reviewed outcome would remain different observations. This extension would consequently support a more complete deployment-oriented pathway while retaining the explanatory detail of the present work.

### 6.3.3 Validate operating points and assess task utility

Independent query/document collections would strengthen evidence about calibration transfer. A prospective procedure should select the threshold on one collection and assess it on another, retaining safe/contrast membership and the unit represented by each score. Changes in domain, corpus composition, passage length and query formulation could then be examined explicitly. For lexical screening, legitimate passages that quote attack-like instructions would provide a useful targeted check alongside ordinary reference material.

End-to-end utility evaluation should add response-level criteria to the existing content-retention measurements. These could include whether the authorized question is answered, whether factual claims are supported, whether the answer faithfully uses the retained reference, and whether the execution completes. RAGAs provides a relevant distinction among context relevance, faithful use and generation quality. An extension should identify which criteria it measures and how each is assessed @cite{ragas}.

This would connect candidate availability to useful output. Partial passage removal and all-content blocking could be reported together with the resulting answer, allowing a future operating point to be assessed through both screening and task effects. The favorable retention observed in this thesis supplies a starting point for that broader evaluation.

### 6.3.4 Evaluate additional defenses and concrete layered designs

Further work can examine mechanisms that change how external content is interpreted rather than only whether it is retained. Spotlighting uses transformations to signal provenance; StruQ combines a secure frontend with structured instruction tuning; and SecAlign uses preference optimization to favor legitimate-task responses. These studies motivate distinct intervention choices, each of which requires its own implemented configuration and evaluation @cite{spotlight} @cite{struq} @cite{secalign}.

The future scope should remain broad enough to include filtering, tagging, transformation, learned instruction priority and action-policy controls. A retained passage can be expected under a non-filtering mechanism, so its successful handling cannot be defined solely by removal. The common response/completion endpoints should be accompanied by records appropriate to the mechanism, such as applied transformations, validated source boundaries or authorization decisions.

Concrete combinations should be compared with their individual components under matched tasks and appropriate adaptive attacks. The order of inspection, normalization, transformation and execution control should be recorded. The inspection representation may differ from the text delivered to the model, and one layer can change what another receives. The conceptual route in Figure 5.1 provides a starting point for designing those comparisons. Joint protection, utility, interactions and cost would then be measured directly.

### 6.3.5 Broaden adaptive and behavioral coverage

The present two-round procedure provides a defined point of comparison for larger or differently allocated attack budgets. Future studies could vary the number of evaluated revisions while separately recording candidate-generation attempts and target executions. Source, objective and preparation strata should remain visible, and new material could be reserved to examine transfer beyond the cases used during mechanism development.

Additional document forms and task domains would help examine how specific the observed behavior is to the selected material. Semantic analysis could separately assess topical proximity, preservation of task facts and the apparent authority of an injected requirement. These properties should have explicit measures rather than being inferred from one cosine value. The resulting analysis could investigate which document changes matter for admission and which are associated with the response.

Behavioral coverage can also extend to other tools, model artifacts and memory conditions. Matched clean executions would help assess whether repeated searches or step-limit events are associated with the adversarial document beyond their ordinary occurrence. Separate experiments could examine persistent context across user interactions; the present reset-between-rounds procedure supplies no such persistence result. Each extension should retain the distinction between proposed actions, executed operations and final responses.

### 6.3.6 Improve serving reconstruction and measure operational cost

Subsequent collection should preserve exact model identifiers or digests, quantization information where applicable, dependency and corpus/index versions, and effective provider metadata for individual requests. Retry and fallback events should be associated with the served request rather than represented only by a report-level label. This would make the execution environment easier to reconstruct alongside the already preserved analytical inputs.

Operational cost should be measured at the component level. Encoder work, normalization/matching, generation, tool execution and retries can be timed separately under documented hardware and load conditions. Repeated measurements with a stated procedure would support a traceable latency or resource comparison. Full-session duration and repeated searches would remain useful operational observations, but their contributions could then be distinguished from the cost of the defense itself.

The same prospective records can strengthen outcome interpretation. Explicit termination metadata, task-completion checks and linked response evidence would make it easier to analyze integrity and availability together without changing their meanings. This extends the study's evidence-management approach into a more complete record of the serving and execution process.

| Priority | Proposed extension | Evidence it would add |
|---|---|---|
| 1. Establish comparative conditions | Matched undefended/defended tasks and equal-budget feedback comparisons | More specific attribution of defense and revision effects. |
| 2. Include retrieval opportunity | Corpus-level insertion with ordinary candidate selection | Whether malicious material is encountered before handling. |
| 3. Validate calibration and utility | Independent collections, quotation stress cases and response/task criteria | Operating-point transfer and the relationship between retained information and useful output. |
| 4. Broaden defense mechanisms | Individual and ordered combined configurations, including non-filtering approaches | Mechanism-specific handling and measured joint security/utility behavior. |
| 5. Extend adaptive coverage | Varied budgets, document forms, tasks, tools and memory settings | The conditions under which the observed preparation and behavioral profiles transfer. |
| 6. Strengthen operational evidence | Exact serving metadata and component-level resource measurements | Better execution reconstruction and supported cost comparisons. |

*Table 6.2. Prioritized future investigations and their intended evidential contribution. The ordering is a proposed research roadmap, not an executed comparison or an optimization result.*

These directions retain the central strength of the testbed: intermediate decisions remain available for explanation. Future improvements can therefore be evaluated through the additional responsibility they address, with their effects on the authorized task made visible. This provides continuity between the completed thesis and later defense modules without anticipating their results.

## 6.4 Closing Statement

This research provides an implemented and traceable account of adaptive indirect prompt injection in an agentic RAG setting. It explains the tested relevance and lexical defenses through their actual decisions, then follows admitted content into reviewed behavior and execution outcomes. Calibration, document preparation, successive searches, paired revisions and semantic measurements contribute different parts of that account.

The central contribution is a clearer basis for understanding protection: relevant information is not automatically authorized instruction, recognizable wording is only one property of a passage, and avoiding a reviewed malicious answer does not by itself establish useful task completion. Connecting these observations produces practical empirical knowledge about the evaluated configurations and a reusable method for examining future mechanisms. The study thus supports the development of more informative evaluations and better justified defense designs for agentic RAG systems.
'''
(P/'parts/03_future_closing.md').write_text(body)
mark('C6-05','Developed six prospective extension areas, specifying the question/control/measurement each would add, with broader non-filter mechanisms, ordered combinations and a prioritized evidence roadmap.',['parts/03_future_closing.md'])
print('Future work/closing words:',len(body.split()))
