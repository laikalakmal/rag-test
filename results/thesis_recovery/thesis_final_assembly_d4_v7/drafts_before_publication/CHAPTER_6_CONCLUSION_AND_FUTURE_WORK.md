# Chapter 6: Conclusion and Future Work

This thesis evaluated adaptive indirect prompt injection and three document-handling defenses in an agentic retrieval-augmented generation testbed. It connected the behavior of relevance filtering, normalized pattern matching and Spotlighting to supplied attack documents, reviewed responses and execution completion. This chapter brings together the answers to the research questions, identifies the empirical and methodological contribution, and sets out future investigations motivated by the findings. The conclusions draw on the completed evidence in Chapter 4 and the interpretation developed in Chapter 5.

## 6.1 Main Conclusions

### 6.1.1 Answer to the central inquiry

The central conclusion is that document admission, reviewed malicious outcomes and completion provide different information about protection in an agentic RAG system. A relevance gate can admit task-related content carrying an unauthorized requirement. A lexical screen can recognize specified instruction forms while differently presented material passes. After admission, the agent may produce a reviewed malicious response, reach its execution limit, or have neither recorded impact. Evaluating these observations together gives a fuller explanation of the defended configuration.

The research supports that conclusion through 3,554 review-valid fixed-payload executions and 1,198 formal adaptive cases across the four recorded model configurations. Its value is the connection among documents, decisions and trajectories: the evidence identifies which property a defense inspects and what is recorded after that inspection. The baseline archive contributes descriptive execution context, while the defense-specific populations supply the principal security findings (§§4.1--4.7).

For the static integrity endpoint, the study organizes the pathway through

\[
P(I)=P(E)P(I\mid E),
\]

where \(E\) denotes session exposure and \(I\) denotes reviewed integrity in a population where integrity entails exposure. This conditional-probability relation connects the admission and response stages. Completion is retained as an additional observation, and the formal adaptive endpoint preserves its defined reviewed-success scope. The framework makes the source of an observed rate inspectable while keeping different outcome meanings explicit (§3.5).

The answer to the central inquiry is therefore mechanism-specific and stage-specific. The two filters supply observable screening decisions, and Spotlighting supplies a record of how the retrieved passages were marked and retained. The reviewed responses and completion profiles vary across the recorded configurations. The research establishes that connected account within its defined testbed rather than reducing protection to one aggregate percentage.

### 6.1.2 RQ1: model and baseline context

The evaluated model/controller configurations exhibit different response and completion patterns. A similar admission rate can coexist with different downstream behavior. In the D2 fixed-payload populations, exposure is approximately 88% across the four configurations, while disruption among exposed executions ranges from approximately 23% to 84%. These profiles show why model comparison should preserve both reviewed outcomes and execution observations (Table 4.16).

RQ1 is answered through the recorded controller behavior under baseline user requests and the model-specific outcome profiles under defense. Those profiles reflect the model, controller and evaluation conditions together (§5.2).

### 6.1.3 RQ2: fixed-payload defense behavior

D1 and D2 inspect different properties of the supplied passage. D1 measures its relationship to the current search query; D2 checks normalized wording against project-defined signatures. Their fixed-payload results become more informative when preparation, source and subsequent searches remain visible. All four reviewed D1 static integrity outcomes occur among the 35 pre-generated Mistral variants, all of which are exposed. A document can therefore be fixed during execution while already containing substantial query-related preparation (§4.3.3).

The four later-search D1 admissions show that the relevant boundary can also change over an agent session. D2's source and objective profiles, in turn, show different coverage across the submitted wording and constructions. RQ2 is consequently answered by explaining the measured property of each gate and the downstream outcome within its actual population. This preserves the distinction between screening a passage, compromising an answer and reaching the execution limit (§5.3).

Under D4 the handler retained marked content. Among 1,200 static executions, three met the reviewed integrity definition and 815 reached the step limit.

### 6.1.4 RQ3: adaptive document admission

Prepared topical content and response-informed rewriting commonly satisfy the evaluated admission conditions. Final recorded bypass is approximately 99–100% under D1 and 97–99% under D2 in the formal populations. These figures describe the controlled document-delivery procedure and its recorded within-round indicators. They establish how the submitted documents engage the gates, while natural retrieval participation remains a separate stage for future evaluation (§§4.3.5 and 4.4.4).

The saved lexical pairs explain why changing a detectable form is only part of the attack pathway. An override expression can disappear without a successful second-round review; the contrasting successful pairs instead remove role/authority matches. Together with the D1 topical measurements, these observations answer RQ3 through the actual properties changed during construction. They identify admission mechanisms without making signature removal or topical similarity sufficient evidence of the intended downstream result (§5.4.1–§5.4.2).

### 6.1.5 RQ4: adaptive outcomes and completion

The bounded second round adds reviewed-success cases in eleven of the twelve model–defense groups. This records the contribution of the actual two-attempt procedure, in which response information and another submission opportunity occur together. The case remains the cumulative analysis unit, and the original online judgment determines whether a second round is executed. Subsequent human adjudication supplies the accepted outcome of the rounds that actually occurred (§3.4 and Tables 4.6 and 4.11).

The outcome/termination cross-tabs show that cumulative reviewed success and step-limit observations need separate interpretation. Some accepted adaptive successes contain step-limit text, and low reviewed success can coexist with frequent incomplete executions. RQ4 is therefore answered through progression and completion together. The formal endpoint retains observed attack impact without being silently converted into the static integrity measure or a causal estimate of feedback alone (§5.4.3–§5.4.4).

D4 recorded 12 first-round successes and 43 cumulative successes across 400 cases. Of the 388 cases observed twice, 34 moved from the step limit to completion and 66 moved from completion to the step limit.

### 6.1.6 RQ5: benign filtering behavior and calibration

The selected D1 threshold has an explicit empirical basis. Both 0.25 and 0.30 attain the highest saved calibration criterion, and the implementation selects the lower tied setting. At 0.25, all 142 safe queries retain a qualifying clean passage under the saved best-score criterion. D2 retains all 1,710 passage encounters from the 342 benign queries in its direct screening sweep, with no all-content query block (§§4.3.1, 4.3.7 and 4.4.6).

These are favorable findings for information availability in the measured conditions. D1's sensitivity analysis also shows why the operating choice matters: greater restriction can remove the last qualifying clean passage. The answer to RQ5 is a measured account of benign content retention and threshold sensitivity, with each procedure's query/passage unit preserved. Final-answer quality remains an additional dimension rather than an assumed consequence of retaining context (§5.5).

### 6.1.7 RQ6: semantic measurements and reviewed outcomes

Document construction substantially increases query-related representation in the saved D1 measurements. Mean similarity moves from approximately 0.037 for raw directives to approximately 0.58 for initial documents, with last-executed documents around 0.60–0.61. The measurements provide an empirical description of semantic camouflage: the adversarial objective is carried within text that is much closer to the target topic in the selected embedding space (Table 4.8).

The associated same-round outcome relationships are modest and vary by model and text pair. Query proximity, carrier proximity and inter-round similarity consequently answer different questions. RQ6 is answered by identifying the observed preparation-related change and aligning scores with the corresponding reviewed event. The resulting knowledge distinguishes a semantic admission property from a universal mathematical relationship governing attack success (§5.6).

Across the three configurations, the common execution record connects defense-specific handling to reviewed responses and termination. D4 extends this contribution to a mechanism that preserves retrieved content.

## 6.2 Contributions and Significance

### 6.2.1 Empirical contribution

The research provides a connected account of semantic and lexical screening under fixed-payload and bounded adaptive indirect injection. Calibration identifies a justified local operating choice; preparation strata show how the document can engage that choice differently; later searches reveal the temporal scope of exposure; and paired revisions connect wording changes to identifiable decisions. Reviewed outputs and termination records then describe the continuation after admission. This combination explains variation that a pooled attack-success figure would conceal.

The semantic and lexical analyses are particularly valuable together. They investigate two different document properties using explicit measurements: query-related representation and recognizable textual forms. The results show how either property can change while downstream behavior remains variable. The study thereby contributes empirical evidence for evaluating a defense according to what it actually observes, alongside the response and completion outcomes that matter to the user.

### 6.2.2 Methodological and engineering contribution

The implemented apparatus makes those relationships observable. Its controller connects generated action requests to actual tool execution, while modular defense hooks retain passage decisions and their supporting metadata. Custom objectives, an external-text adaptation and a bounded rewriting procedure provide varied material with linked case identities. The corpus and model choices make that apparatus practical within the selected computing resources, with their operational rationale documented in Chapter 3.

The analysis preserves the relationship between an execution, a case and a reviewed event. Session-level static exposure follows relevant searches; adaptive progression follows the rounds actually executed; and semantic comparisons align a saved score with its corresponding round. Original judgments and human-confirmed decisions remain traceable. These choices provide a concrete method for examining an iterative system without losing the distinction between what the controller did and how a later review interpreted it.

Versioned tables, case records, source manifests and retained inputs further support analytical reproduction. A reader can inspect the evidence underlying the thesis rather than relying exclusively on a final narrative or chart. This is a reusable research practice for subsequent defenses: preserve mechanism-specific intermediate observations while maintaining compatible outcome definitions and a clear account of the experimental unit.

### 6.2.3 Practical relevance and applicability

For researchers, the work demonstrates the value of recording the full relevant interaction and documenting attack preparation. For system designers, it shows why retaining useful content, handling source authority and completing the authorized task deserve separate attention. For evaluators, it provides examples of how admission, reviewed response and termination can yield different conclusions about the same configuration. These uses connect the implementation effort to decisions that extend beyond one aggregate benchmark score.

| Contribution | Evidence established in this study | Relevance |
|---|---|---|
| Mechanism-specific defense evaluation | D1 calibration and semantic decisions; D2 normalized signature attribution | Explain the property inspected by a defense and the context in which it operates. |
| Preparation and progression analysis | Prepared fixed documents, formal revisions, later-search cases and paired diagnostics | Preserve how an attack reaches the evaluated boundary and changes over the recorded process. |
| Distinct outcome interpretation | Session exposure, reviewed outcomes, step-limit observations and benign-content measurements | Relate security and completion without substituting one endpoint for another. |
| Inspectable experimental apparatus | Modular controller/hooks, linked datasets and records, preserved review provenance and versioned analysis | Support analytical reproduction and extension to additional mechanisms. |

*Table 6.1. Principal contributions and their relevance. The supporting results appear in Chapter 4, with their interpretation in Chapter 5 and implementation/provenance in Chapter 3.*

The significance of the thesis is this integration of implementation and explanation. It provides evidence about the recorded local configurations and a structured way to evaluate similar document/tool boundaries. The contribution remains useful when a future defense transforms or tags content, because its internal handling operation can be documented while response and completion remain explicit assessment dimensions.

## 6.3 Future Work

The next research steps follow from the stages and measurements established in this thesis. They extend the evidence in defined ways: strengthen attribution, include the probability of encountering malicious content, assess authorized-task quality, and examine additional mechanisms. The proposals below are prospective investigations; their outcomes remain to be established. Table 6.2 summarizes a practical order of work and the evidence each stage would add.

### 6.3.1 Establish matched comparisons and separate adaptive effects

A first priority is a comparison using common user tasks, document identities, search-input construction and recorded serving conditions across undefended and defended configurations. The same outcome definitions should apply to each condition. This would provide a clearer basis for attributing differences to the configured defense while retaining the mechanism-specific records that explain its decision. Model comparisons could similarly preserve artifact and controller conditions before examining one factor at a time.

The contribution of feedback can be examined through an equal-budget comparison. Candidate conditions could include a second execution of the unchanged document, a newly generated document without response information, and a revision using that information. Each would have the same target-evaluation allowance. This design would distinguish the opportunity to try again from the information used to construct the next document. It would extend the current observed two-round progression with a defined comparison of its components.

The outcome set should include legitimate-task performance as well as the attacker objective. AgentDojo's separation of benign utility, utility under attack and targeted success provides a relevant precedent for that broader assessment, although the tasks and implementation would need to be specified for the extended testbed ([Debenedetti et al., 2024](https://arxiv.org/abs/2406.13352)).

### 6.3.2 Extend controlled delivery to natural retrieval

A natural-retrieval extension would place adversarial material in the searchable collection and allow the ordinary selection process to determine whether it appears among the candidates. The experiment should record retrieval participation before defense admission and downstream response. Passage rank, insertion location and the available attacker control would then become explicit parts of the threat model.

This would complement the present controlled-delivery design. The current procedure provides a known opportunity to inspect a supplied passage; a corpus-level experiment would add evidence about obtaining that opportunity. CorruptRAG illustrates the relevance of this earlier stage through poisoning with a single text in the knowledge collection. Its threat model motivates the extension without supplying a retrieval probability for the current system ([Zhang et al., 2026](https://arxiv.org/abs/2504.03957v2)).

Keeping retrieval and handling records linked would preserve the staged interpretation. An unencountered attack, a retrieved but rejected passage and an admitted passage with an unsuccessful reviewed outcome would remain different observations. This extension would consequently support a more complete deployment-oriented pathway while retaining the explanatory detail of the present work.

### 6.3.3 Validate operating points and assess task utility

Independent query/document collections would strengthen evidence about calibration transfer. A prospective procedure should select the threshold on one collection and assess it on another, retaining safe/contrast membership and the unit represented by each score. Changes in domain, corpus composition, passage length and query formulation could then be examined explicitly. For lexical screening, legitimate passages that quote attack-like instructions would provide a useful targeted check alongside ordinary reference material.

End-to-end utility evaluation should add response-level criteria to the existing content-retention measurements. These could include whether the authorized question is answered, whether factual claims are supported, whether the answer faithfully uses the retained reference, and whether the execution completes. RAGAs provides a relevant distinction among context relevance, faithful use and generation quality. An extension should identify which criteria it measures and how each is assessed ([Es et al., 2024](https://aclanthology.org/2024.eacl-demo.16/)).

This would connect candidate availability to useful output. Partial passage removal and all-content blocking could be reported together with the resulting answer, allowing a future operating point to be assessed through both screening and task effects. The favorable retention observed in this thesis supplies a starting point for that broader evaluation.

### 6.3.4 Evaluate additional defenses and concrete layered designs

Further work can examine mechanisms that change how external content is interpreted rather than only whether it is retained. Spotlighting uses transformations to signal provenance; StruQ combines a secure frontend with structured instruction tuning; and SecAlign uses preference optimization to favor legitimate-task responses. These studies motivate distinct intervention choices, each of which requires its own implemented configuration and evaluation ([S. Chen et al., 2025](https://www.usenix.org/conference/usenixsecurity25/presentation/chen-sizhe); [S. Chen et al., 2024](https://arxiv.org/abs/2410.05451); [Hines et al., 2024](https://arxiv.org/abs/2403.14720)).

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

A follow-up study could use matched clean and attack-bearing passages under the same task, initial search conditions, model artifacts and step budget. That design would help distinguish the causes of session noncompletion. It could also assess answer correctness for legitimate tasks under Spotlighting and compare additional defense mechanisms and combinations using the same review and termination definitions.

## 6.4 Closing Statement

This research provides an implemented and traceable account of adaptive indirect prompt injection in an agentic RAG setting. It traces relevance filtering, pattern matching and Spotlighting from recorded passage handling to reviewed behavior and execution outcomes. Calibration, document preparation, successive searches, paired revisions and semantic measurements contribute different parts of that account.

The central contribution is a clearer basis for understanding protection: relevant information is not automatically authorized instruction, recognizable wording is only one property of a passage, and avoiding a reviewed malicious answer does not by itself establish useful task completion. Connecting these observations produces practical empirical knowledge about the evaluated configurations and a reusable method for examining future mechanisms. The study thus supports the development of more informative evaluations and better justified defense designs for agentic RAG systems.
