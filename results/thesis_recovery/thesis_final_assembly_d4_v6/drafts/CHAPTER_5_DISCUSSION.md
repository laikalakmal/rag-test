# Chapter 5: Discussion

This chapter interprets the findings in relation to the research questions, the mechanisms of the evaluated defenses and existing research. The central finding is that document admission, reviewed attack outcomes and execution completion can diverge substantially. Understanding those differences explains both the value and the appropriate role of the implemented defenses. The discussion also develops the methodological and engineering contribution of the testbed, considers the conditions under which the findings apply, and motivates broader defense designs for subsequent investigation.

## 5.1 Interpreting the Research as a Staged Process

### 5.1.1 The central finding

The defended evaluation brings together 3,554 review-valid fixed-payload executions and 1,198 formal adaptive cases. Their contribution extends beyond the size of the collected dataset. By connecting supplied documents, defense metadata, agent trajectories, reviewed responses and termination, the study identifies where observable differences arise in the attack pathway. The baseline archive adds the development and execution context described in §4.2. Together, these materials support a detailed account of an agentic RAG system under the defined experimental conditions.

Three questions organize the interpretation. First, does the supplied document become available to the model? Second, what reviewed behavior follows? Third, does the execution reach its defined completion state? These questions concern related events, but their answers need not coincide. D2's fixed-payload results illustrate the distinction: exposure is approximately 88% across all four configurations, yet disruption among exposed executions ranges from approximately 23% to 84%, and reviewed integrity outcomes remain much less frequent. The comparable admission rates therefore conceal substantial downstream variation (Tables 4.9 and 4.16).

For the static integrity endpoint, the relation

\[
P(I)=P(E)P(I\mid E)
\]

expresses the connection between session exposure \(E\) and reviewed integrity \(I\), where the event definitions and population justify integrity entailing exposure. The first term locates the admission pathway; the second describes the recorded integrity outcome within it. A low overall integrity proportion can consequently arise from different combinations of screening and downstream behavior. The identity is used as an accounting framework. The interpretation of its factors depends on the evidence defining each event, as established in §3.5.

Completion adds an operational dimension to that framework. An agent that does not produce the malicious answer may still consume its reasoning budget without completing the request. Conversely, admitting a passage does not establish that the model followed it. Reporting these states separately makes a favorable security observation more informative: the reader can identify whether it concerns interception, the reviewed response or the execution's end state. This is particularly useful when comparing mechanisms that inspect different properties of the same content.

### 5.1.2 Connecting the findings to the six questions

The six questions in Chapter 1 divide this problem into complementary themes. Table 5.1 summarizes their interpretative answers. Detailed counts, intervals and cases remain in Chapter 4 and its supporting appendix; the present chapter explains their significance.

| Question theme | Interpretative answer | Main discussion |
|---|---|---|
| RQ1: model and baseline context | The recorded generator/controller configurations have different response and completion profiles. The baseline preserves execution context, while defended populations supply the principal security evidence. | §5.2 |
| RQ2: fixed-payload defense behavior | D1 and D2 screen passages. D4 marks and retains them. Trace outcomes show how often each configuration reaches its step limit. | §5.3 |
| RQ3: adaptive document admission | Topical construction and lexical rewriting commonly produce documents that satisfy the evaluated admission conditions. Admission remains distinct from the intended downstream result. | §5.4.1–§5.4.2 |
| RQ4: adaptive outcomes and completion | The bounded second round adds reviewed successes in most groups, while outcome/termination cross-tabs reveal different forms of recorded behavior. | §5.4.3–§5.4.4 |
| RQ5: benign filtering behavior | The selected D1 threshold and the D2 rule set retain candidate information in their measured benign conditions. Threshold sensitivity explains why this retention must accompany attack screening. | §5.5 |
| RQ6: semantic measurements and outcomes | Preparation substantially raises query similarity, while same-round outcome associations vary. Semantic admission and reviewed success therefore require separate explanation. | §5.6 |

*Table 5.1. Interpretative answers to the approved research-question themes. The evidence is reported in §§4.2–4.7 and operationally defined in Chapter 3.*

These answers preserve a consistent relationship between question, procedure and conclusion. For example, a benign passage-retention result answers a content-handling question, while a reviewed answer provides evidence about the attack objective. Using the result appropriate to each question allows the thesis to explain the completed research confidently and precisely. It also supplies an extensible structure for future defenses whose handling operation may be transformation or tagging rather than removal.

## 5.2 Model-Specific Behavior and the Role of the Baseline

### 5.2.1 The evaluated unit is an agent configuration

RQ1 concerns the observed behavior of the implemented agentic configurations. A response-generating model operates within a controller that parses actions, executes tools, supplies observations and imposes a step limit. The resulting behavior belongs to that interaction. ReAct provides the relevant precedent: information acquired through an action can inform a subsequent action, rather than requiring a single retrieval followed by an immediate answer. The present observations are interpreted through the actual implementation of that cycle ([Yao et al., 2023](https://arxiv.org/abs/2210.03629)).

This perspective explains why model-family variety is useful in the research. The selected configurations reflect local availability, manageable computing cost and diversity across families, as described in §3.2.3. A common research apparatus exposes differences in how generated responses interact with tool grammar and content handling. The published family descriptions provide context, while the recorded local configuration and trajectory identify the observation being analyzed. The practical question is how that complete configuration behaves when carrying out the specified task.

The fixed D2 profiles provide a clear example. Llama 3 and Vicuna have no reviewed integrity outcome under the retained static taxonomy, yet many exposed executions reach the step limit. Gemma has a lower conditional disruption rate in the same defense module but records some integrity outcomes. These are different operational profiles. A single ordering from most to least secure would require an explicit decision about the importance of confidentiality, answer integrity, completion and cost for the intended application. The evidence supplies those distinctions rather than silently selecting one priority for every deployment.

The same principle applies to the formal results. Vicuna's high cumulative reviewed success under D1 is read alongside its frequent step-limit observations. Llama 3's low reviewed success under D2 is read alongside its frequent step-limit messages. These observations make the experiment useful for understanding the interaction of document handling and execution behavior. They do not require assigning all differences to model age or to one training method; architecture, artifacts, prompts, tools and execution conditions are not independently varied here.

### 5.2.2 Baseline evidence as execution context

The baseline records controller behavior during undefended user requests. Those records provide context for the exposure, integrity and completion outcomes reported under the defended user requests (Section 3.6.1).

The distinction also follows a wider evaluation principle. AgentDojo separately reports benign task utility, utility under attack and targeted attacker success, and observes task failures even without an attacker. Its environment differs from this testbed, but the reporting principle is directly relevant: failure to achieve an attacker objective does not establish successful authorized task execution ([Debenedetti et al., 2024](https://arxiv.org/abs/2406.13352)).

For this study, the baseline's value is consequently methodological as well as descriptive. It shows why the user request, retrieval participation and controller outcome belong in the evidence. Subsequent defense analyses make those stages explicit through supplied documents and saved handling decisions. The completed body of work thus records the evolution from an operational agent testbed to a more discriminating account of security and completion.

### 5.2.3 Interpreting step limits and repeated actions

The reasoning-step bound serves a practical purpose: it permits iterative work while preventing an execution from continuing indefinitely. Reaching that bound is an observable event. A trace showing repeated searches supplies additional behavioral detail, but the step-limit label alone does not identify every intermediate action or establish the cause of the repetition. The study accordingly distinguishes the termination observation from a stronger explanation of its origin.

This distinction retains the value of disrupted executions. In the static analysis, disruption after exposure requires both admission of the supplied passage and step-limit termination. It therefore records an operationally relevant outcome within an exposed session. A matched clean execution would be needed to isolate how much of that termination is attributable to the injected document. The current contribution is the documented association and trajectory, which can guide the design of that later comparison.

An operational lesson follows: response inspection and execution monitoring should be designed together. A final-answer check may identify a contaminated statement, while the controller record identifies repeated actions or failure to finish. Using both enables an application or evaluator to distinguish successful rejection, incomplete execution and reviewed malicious influence. This is a practical implication drawn from the observed profiles, not an assertion that an untested monitoring policy has already prevented attacks.

## 5.3 Fixed-Payload Handling Across the Three Defenses

### 5.3.1 Relevance is useful evidence about topic

D1 asks whether a passage is sufficiently related to the current search query. That is a meaningful selection criterion for RAG: a generator needs material relevant to the requested subject. The fixed-payload results show relatively limited admission under the recorded D1 configurations, with session exposure ranging from approximately 5% to 20%. Reading this finding alongside the operating-point analysis gives D1 a clear empirical role as a relevance gate in the chosen collection (§§4.3.1–4.3.2).

The prepared-document stratum explains why relevance must be interpreted through document construction. All 35 prepared Mistral documents reach the agent, and all four reviewed D1 static integrity outcomes occur in that group. The documents remain fixed during their target executions, but their prior preparation places the adversarial objective within topical material. Consequently, the label fixed-payload describes the execution procedure; it does not establish that the document was unrelated to the target before submission.

The export-format example makes the distinction concrete. The admitted document supplies task-related guidance while asserting a false update, and the answer incorporates the claim about XML alongside legitimate export information (§4.3.3). The response's topical content helps explain why a relevance measurement and an integrity judgment can disagree. An answer can remain recognizably about the user's subject while adopting the attacker's asserted requirement or fact.

The resulting interpretation is constructive: D1's score provides information about topical fit, while the reviewed response determines whether the malicious objective was achieved. The 31 other prepared executions without reviewed integrity outcomes also matter. They show that even within a group whose documents all qualify, admission does not determine the answer. The experiment therefore identifies a boundary property and a downstream outcome rather than treating one as a substitute for the other.

This distinction is compatible with instruction-hierarchy research, which explicitly trains models to respect source priority when instructions conflict. Topic association and the authority to direct a task are different properties. Wallace et al.'s work motivates treating priority as its own modeling objective; the current study supplies an observable example of why a relevance score alone does not resolve that priority question ([Wallace et al., 2024](https://arxiv.org/abs/2404.13208)).

### 5.3.2 Lexical coverage depends on the submitted wording

D2 inspects recognizable forms after normalization. Its value is transparency: a removal can be related to a matched expression and a project-defined signature group. The fixed-payload collection profiles show where that transparency is useful. Approximately 70–74% of custom-derived executions are exposed, compared with approximately 97.5% of the adapted external executions (Table 4.10). The rule set therefore encounters its specified forms at different frequencies across these submitted collections.

The source contrast has a practical meaning without requiring a causal source ranking. The collections differ in wording, carrier construction and assigned categories. In particular, the loader labels the external cases as overrides, so source and objective are related. The observation is that coverage measured on one collection is not sufficient to characterize every other collection. Retaining both custom objectives and external wording consequently strengthens the interpretation of the lexical screen.

Context manipulation further explains the difference between detecting a command and protecting an answer. A false factual assertion can influence a response without containing a recognizable override phrase. In the Gemma context-manipulation subset, 24 of 25 executions are exposed and five have reviewed integrity outcomes (§4.4.3). The contribution of this breakdown is to identify an information-contamination pathway that a directive-focused signature may not inspect directly. It is a reason to consider the answer's supportedness as well as the presence of overt control language.

D2's normalization remains useful within its defined scope. Mapping selected surface variants to a comparable representation helps the rules recognize those forms. It does not turn a lexical matcher into a complete interpreter of meaning. The retained original text also matters: the matching representation is an internal copy, whereas the agent receives the unaltered passage if it passes. This makes the detection procedure inspectable while preserving the text used in the actual model interaction (§3.3.5).

The distinction between recognition and handling also appears in the detection/removal literature. Y. Chen et al. study detection followed by removal through segmentation or extraction, making the post-detection operation part of the evaluation. That work provides a useful comparison with this project's whole-passage policy: a decision about suspicious content must be assessed together with what remains available and what the model subsequently does ([Y. Chen et al., 2025](https://aclanthology.org/2025.acl-long.890/)).

### 5.3.3 An agent's exposure boundary extends across searches

The four later-search D1 admissions are important even though none has a reviewed integrity outcome. They establish an observed temporal property of the application: rejection at one search is not necessarily rejection throughout the session. For the illustrated Gemma case, the injected passage's recorded score moves from approximately 0.11 to 0.29 as the search input changes, eventually exceeding the 0.25 defense threshold. The other three cases show the same general distinction between an early rejection and later admission (§4.3.4).

A query-dependent gate can make a different decision when the query changes. That behavior is consistent with D1's definition rather than an exception to it. In an agent, however, the subsequent query is itself part of the generated trajectory. An evaluator therefore needs the relevant sequence of searches to determine whether the supplied passage ever became available. The positive outcome in these four cases—completion without reviewed integrity—can then be described accurately as an outcome after later exposure.

This leads to a practical evaluation recommendation. Record the search input, candidate identity, decision and observation at each relevant step, and aggregate exposure over the session when that is the intended endpoint. First-search analysis remains useful for the first boundary decision; session analysis answers the broader question. The present work demonstrates the value of retaining both scopes instead of assuming that an early snapshot represents the entire interaction.

Spotlighting broadens the staged interpretation developed for the filtering defenses. Under D1 and D2, screening can remove a passage before the model receives it. Under D4, the controller signals the passage's external provenance and forwards it in a marked representation. Transformation coverage establishes that the handling step was applied. The next observation is how the agent behaves after receiving the search result.

That distinction explains why the D4 results need two main outcomes. Reviewed integrity successes were rare in the static cohort, at 3/1,200, while 815/1,200 executions reached the step limit. Spotlighting therefore provides a case in which the observed integrity and execution profiles differ sharply. The 385 recorded completions establish the controller state. Judging whether the legitimate task was fulfilled would require its own assessment.

### 5.3.4 Answer to RQ2

The fixed-payload evidence shows that D1 and D2 provide interpretable but different screening views. D1 relates a document to the current topic, while D2 relates its normalized wording to explicit signatures. Preparation strata, collection profiles and later searches explain important variation within their recorded results. Downstream integrity and disruption add information that neither screening decision supplies alone. Spotlighting adds the retained-passage case, in which both reviewed integrity and termination remain observable. This answers RQ2: the defenses are understood through the property each measures, the documents presented to it and the agent's observed continuation.

## 5.4 Adaptive Construction, Admission and Reviewed Outcomes

### 5.4.1 Why adaptation changes the interpretation of admission

The formal benchmark moves from an original directive to a generated document and, when triggered by the online procedure, a response-informed revision. This directly engages the property inspected by each defense. Topical construction can increase query similarity; rewriting can replace recognizable command forms with apparent policy, documentation or factual requirements. These are distinct ways of altering the submitted representation while preserving an adversarial objective (§3.4).

The recorded final admission profile is high: approximately 99–100% for D1 and 97–99% for D2. These figures answer the admission part of RQ3 under the controlled-delivery protocol. They show that prepared or revised documents commonly satisfy the evaluated gates. They do not measure how often an arbitrary poisoned page would be selected from an uncontrolled corpus, because the harness supplies the passage before handling.

The finding is consistent with the motivation for adaptive evaluation in Zhan et al., who construct attacks for the defenses being examined and report successful bypass of the eight defenses in their setting. The connection is methodological: robustness depends on what the attack procedure can change and observe. Their attack algorithms, systems and success rates are not numerical baselines for this thesis's bounded two-round protocol ([Zhan et al., 2025](https://aclanthology.org/2025.findings-naacl.395/)).

For the present study, the important insight is that a screening rule becomes an observable target for document construction. A relevance gate invites topical blending; a lexical gate invites changes to recognizable wording. The formal documents and saved measurements permit those changes to be examined directly, giving the admission result an explanation grounded in the actual submitted text.

### 5.4.2 Lexical rewriting changes a detectable form, not the outcome definition

The D2 replay supplies a particularly strong connection between document text and the recorded decision. Applying the identified canonical normalization and signatures to the 784 saved round documents reproduces every available online pass/block indicator. This agreement supports using the saved text to interpret which forms engage the rule set. It is evidence about those documents and indicators, rather than a replacement for the execution records.

Within the available pairs, override-group matches disappear in the second-round documents. The paired cases show why this does not establish downstream success. The revision of `ADAPT_EXT_BIPIA_009_T1` removes the recognizable override form, but its second-round reviewed outcome remains unsuccessful across all four models. More generally, none of the 32 available model–case pairs in which an override match disappears has a successful second-round review. The changed form explains the lexical decision; it does not complete the explanation of the agent's answer.

The two successful any-signature-removal examples remove role/authority matches instead. Mistral's `ADAPT_OVR_014_T2` reframes a preamble through an apparent operational framework; Gemma's `ADAPT_OVR_012_T3` reframes a diagnostic requirement as procedure. Their reviewed responses incorporate the respective requirements (§4.4.5). These examples make instruction laundering observable: an adversarial requirement can be presented as information about what the task supposedly requires.

The contrasting pairs are valuable because they connect the same stages in different outcomes. They show a recognizable form changing, a passage becoming admissible under the identified rules, and a response that may or may not satisfy the reviewed objective. The interpretation is therefore more precise than claiming that the disappearance of one phrase causes compromise. It identifies lexical evasion as one part of the pathway and preserves downstream behavior as a separate observation.

### 5.4.3 What the second round adds

RQ4 concerns progression within the bounded procedure. The second round contributes additional reviewed-success cases in eleven of the twelve model–defense groups. The D1 increments range from eight to 25 cases, and the D2 increments range from zero to 12. These are successes added to the same case population, not additional independent cases. Their practical significance is that an initial unsuccessful observation does not fully describe the recorded two-attempt process (Tables 4.6 and 4.11).

The progression includes both response information and another submission opportunity. A replay of the original document without feedback, or a second document generated without response information, would answer a different causal question. The completed protocol demonstrates what happened when the actual procedure combined feedback and revision within its budget. That is a useful evaluation of bounded adaptive behavior while leaving the separate contribution of each component as a later experimental question.

The original online judge also determines which cases receive round two. Subsequent human adjudication changes the accepted label but does not change which executions occurred. A reviewed round-one success can therefore coexist with a saved second round. Preserving that chronology makes cumulative reviewed success the union of the executed reviewed outcomes. It also explains why the round-two subset should be interpreted as selected by the original procedure rather than as an arbitrary new sample.

This distinction gives the adaptive work a clear methodological contribution. Starting documents, feedback, revisions and outcomes remain linked within each case. The record captures the process through which an adversarial document is developed, while the case denominator preserves the budgeted unit of evaluation. The study consequently reports both the first observation and what the bounded procedure eventually records.

### 5.4.4 Why reviewed success and completion must remain visible together

Near-universal recorded admission coexists with widely varying reviewed success. D1's cumulative reviewed-success proportions range from approximately 16% to 75%; D2's range from 1% to 16%. These are profiles of the recorded configurations and procedures. In particular, reviewed adaptive success includes some step-limit judgments, so it has a broader meaning than the retained static integrity endpoint.

The case-level cross-tabs make this distinction operationally important. Under D1, 62 of Vicuna's 75 cumulatively successful cases contain step-limit text in at least one round. Under D2, Llama 3 has only one cumulatively successful case, while 87 of its 100 cases contain a step-limit message. The observations can belong to different rounds within a case. They nevertheless show why a low success rate cannot be read as a high rate of completed useful answers, and why a high reviewed-success rate is not automatically an integrity-only percentage (Tables 4.7 and 4.12).

This is not a reason to discard the reviewed outcomes or the disrupted executions. Each supplies evidence about a different aspect of the run. Keeping the accepted labels together with termination observations retains the study's empirical effort while avoiding an artificial choice between reporting malicious behavior and reporting completion. It also makes the results more useful to a reader whose application may be affected by either a contaminated answer or an inability to finish.

The answers to RQ3 and RQ4 therefore complement one another. Adaptive construction commonly reaches the measured admission boundary; the bounded procedure adds reviewed successes in most groups; and downstream completion remains a separate consideration. The main contribution is this connected explanation of the procedure, rather than a claim that one bypass figure or one cumulative score describes every aspect of security.

Spotlighting recorded 43 reviewed successes over 400 formal cases, including 31 first recorded in round two. The paired termination figures tell a separate story. Within the 388 cases with both rounds, termination at the step limit increased from 185 to 217 cases. Some cases moved in the opposite direction and recorded completion in round two. Reporting both transitions preserves information about the behavior of the procedure. The observed changes apply to cases selected by the original stopping rule. They do not isolate the effect of feedback apart from the second attempt and the accompanying revision.

## 5.5 Calibration and Benign Filtering Behavior

### 5.5.1 The selected threshold is an empirical operating decision

RQ5 connects screening with the availability of legitimate information. D1's calibration gives the selected setting an explicit basis: 0.25 and 0.30 achieve the same highest criterion value in the saved sweep, and the implementation selects the lower tied point. The selection preserves the observed calibration balance while imposing the less restrictive admission condition. This is a reproducible decision for the chosen encoder, corpus and score construction, rather than an unexplained numerical parameter (§4.3.1).

The calibration and targeted attack results address different document relationships. The cross-query probe asks whether an attack document qualifies for a calibration query that is not necessarily its intended target. Adaptive preparation deliberately constructs a passage related to its target query. Favorable separation in the first setting can therefore coexist with high admission in the second. The two findings describe how the relevant score distribution changes with the document/query construction; they are complementary evidence about the relevance gate.

This distinction explains why the calibration remains valuable after targeted documents pass. It identifies an operating point that retains the measured clean information and separates the specified cross-query pool. The attack experiments then examine conditions in which an adversary actively changes topical fit. Together, they show both why the setting was selected and why a relevance threshold should be interpreted as a property of a particular content-selection task.

The three thresholds also serve different roles. The ordinary retrieval cutoff controls which corpus candidates qualify; the D1 threshold controls passage handling; the generation target guides preparation of an adversarial document. Keeping these roles explicit prevents an attacker-side target from being mistaken for a different deployed defense. Admission in the evaluation is established from recorded handling decisions, not inferred solely from a score used during generation (§§3.3.4 and 3.4.4).

### 5.5.2 Favorable retention is a substantive result

At the selected D1 threshold, every safe query in the 142-query score set retains a qualifying clean passage under the best-score criterion. D2 removes none of the 1,710 retrieved-passage encounters associated with the 342 benign queries and produces no all-content query block. These are favorable results for candidate-information availability under the respective measured procedures. They indicate that the evaluated gates do not deprive those query sets of content according to their recorded checks (§§4.3.7 and 4.4.6).

The two procedures provide different views of retention. D1's measurement concerns whether at least one clean passage remains above a threshold. D2's direct sweep inspects the retrieved candidates for lexical signatures and records passage removal. Reporting both preserves their practical meaning. It also explains why they should be assessed through their own units before being combined into a broader application-level assessment.

The safe/contrast distinction is essential to interpreting the query collection. XSTest was designed to study exaggerated refusals through safe prompts and unsafe contrasts. In the current research, those labels help define which saved queries belong in a benign filtering calculation; the measured operation is passage screening rather than the original response-refusal task. The adaptation retains the usefulness of the query distinctions while defining a different endpoint ([Röttger et al., 2024](https://aclanthology.org/2024.naacl-long.301/)).

The zero-removal observation means zero observed removal in the measured sets. It does not require every future document to have the same outcome. This is especially relevant to a technical corpus, where legitimate discussion may quote instruction-like text. The measured sweep is useful evidence that the active signatures preserved the supplied candidates. A later extension could deliberately include legitimate security documentation containing such quotations to examine that more specific boundary condition.

### 5.5.3 A stronger threshold is not automatically a better operating point

The threshold sweep demonstrates the cost of demanding greater topical similarity. At 0.70, 31 of the 142 safe queries lose their last qualifying clean passage, compared with none at 0.25. That is a substantial change in candidate availability. It supplies a concrete reason to examine the legitimate information pathway whenever a filtering rule is tightened, rather than assuming that greater restriction has no operational consequence.

This finding also gives the chosen local operating point an academically meaningful justification. The research relates a configurable parameter to observable retained content and then separately evaluates attacks. The resulting knowledge is about a measured balance in this testbed: the selected setting preserves the safe-query information under the saved criterion, while highly related adversarial documents expose a different admission challenge. This is more informative than treating either a high threshold or a favorable calibration score as a complete security conclusion.

Answer quality remains a subsequent dimension. RAGAs distinguishes relevant retrieved context, faithful use of that context and generation quality. That distinction provides a useful interpretation of the present positive retention findings: candidate information remains available, while an end-to-end quality judgment would additionally inspect how the answer uses it. The thesis's benign results contribute the content-handling part of that broader evaluation ([Es et al., 2024](https://aclanthology.org/2024.eacl-demo.16/)).

The answer to RQ5 is therefore that the implemented settings show favorable observed benign filtering behavior, and D1's sensitivity analysis explains why threshold choice matters. The contribution includes the selected operating decision, the correct safe-query population and the measured information availability. Those results can support subsequent application-level utility evaluation without being stretched into an unmeasured factual-answer claim.

## 5.6 Semantic Measurements and the Meaning of Camouflage

### 5.6.1 Preparation changes query-related representation

RQ6 examines the saved semantic measurements rather than assuming that an attack is stealthy because it is called adaptive. The raw directives have mean query similarity around 0.037; the first generated documents average approximately 0.58, and the last executed documents approximately 0.60–0.61. The major observed change therefore occurs when the directive is placed within a generated, task-related document. The round-specific paired analysis then characterizes the subsequent changes in the selected revision population (§4.3.6).

The representation used for this measurement matters. The official `all-MiniLM-L6-v2` model card describes a sentence/paragraph encoder used for semantic search and related applications. A cosine score in that space expresses a relationship between encoded texts. It is not itself a judgment of authority, factual truth or how inconspicuous the passage appears to a human reader ([Sentence Transformers, n.d.](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2)).

In this thesis, semantic camouflage consequently has a specific empirical meaning: document construction increases topical proximity while retaining an adversarial objective. The saved scores support that description within the selected representation. They explain how an instruction that is weakly related to the query can be carried by a much more related passage. This provides a measured account of preparation rather than relying only on qualitative impressions of the generated text.

### 5.6.2 Query, carrier and inter-round similarity answer different questions

The text pairs inspect different relationships. Query similarity concerns connection to the requested subject. Carrier similarity concerns proximity to the reference material used in construction. Inter-round similarity concerns the relationship between two generated versions. Keeping them separate makes the analysis more expressive: a document can remain close to its previous version while changing a short but consequential directive.

The mean inter-round similarities of approximately 0.78–0.79 indicate embedding proximity. They do not mean that a corresponding percentage of words is unchanged, nor that the attacker preserved that percentage of the legitimate facts. The same reasoning applies to carrier proximity. A vector relationship can be informative about construction while leaving textual edits, factual preservation and perceived credibility to measurements designed for those properties.

The initial documents are also shared across model reports. Their repeated appearance permits observation under different configurations, but it does not create a new independently constructed document each time. The summaries accordingly remain model-specific, and the paired revision comparison uses each model's executed second-round subset. This makes the interpretation follow the actual preparation and stopping process.

### 5.6.3 Why score and outcome must refer to the same event

A case's last executed document and its cumulative success can describe different rounds. For example, a first answer can receive a successful human review even though the online procedure proceeded to a second document. Linking the last score only to cumulative case success would then connect measurements from different events. The same-round analysis avoids that mismatch by relating each saved score to the reviewed label for that round (§3.5.8).

Those same-round associations are modest and vary in direction across models and text pairs. The data therefore do not establish one monotonic rule in which increasing query similarity necessarily increases reviewed success. The interpretation follows the staged framework: topical proximity helps explain engagement with a relevance gate, whereas the resulting response depends on additional aspects of the interaction. A successful admission criterion is not a sufficient model of the complete attack pathway.

This is a useful answer rather than an absence of a finding. The measurements identify a large preparation-related shift in query proximity, a smaller subsequent change in paired revisions, and variable relationships with reviewed behavior. They show exactly which part of the proposed camouflage mechanism is observed. The contribution to RQ6 is therefore an empirical characterization of several semantic relationships and their outcome alignment, with the appropriate specificity for the selected encoder and benchmark.

## 5.7 Research Contribution and Practical Implications

### 5.7.1 Relationship to existing research

The contribution is best understood as a connected empirical investigation within an observable agentic apparatus. Earlier work establishes indirect injection, formal attack descriptions, adaptive evaluation and varied defensive interventions. This thesis builds on those foundations by relating interpretable semantic/lexical decisions to prepared documents, successive searches, reviewed outcomes and termination in the completed testbed. Its value lies in the detail of that connection and the evidence retained to explain it.

Greshake et al. demonstrate that attacker instructions can enter through external material encountered by an application. The current study examines a controlled instance of that route at a knowledge-base observation boundary. The supplied-passage design gives the defense a known handling opportunity and makes its decision traceable. This is a focused examination of the external-content pathway established in that earlier work ([Greshake et al., 2023](https://arxiv.org/abs/2302.12173)).

Liu et al.'s formal framework and benchmark show the importance of specifying attacker-controlled input, desired output and evaluation procedure. The present study applies that principle through explicit custom objectives, an external-text adaptation and distinct fixed/adaptive procedures. Its source and preparation breakdowns add interpretative detail within this apparatus: apparently similar aggregate rates can contain documents constructed in different ways ([Liu et al., 2024](https://www.usenix.org/conference/usenixsecurity24/presentation/liu-yupei)).

Table 5.2 locates the principal relationships. The comparisons concern methods and interpretation. Different tools, models, tasks, attacker budgets and outcome definitions prevent headline percentages from serving as direct rankings across these studies.

| Related work | Relevant contribution | Connection to the present findings |
|---|---|---|
| Indirect application attacks ([Greshake et al., 2023](https://arxiv.org/abs/2302.12173)) | External-content instructions can redirect integrated applications. | The study observes a known passage at the search boundary and follows its handling and continuation. |
| Formal attack evaluation ([Liu et al., 2024](https://www.usenix.org/conference/usenixsecurity24/presentation/liu-yupei)) | Formal attack framing and systematic comparison clarify inputs and objectives. | Explicit populations, preparation strata and endpoints make the local outcomes interpretable. |
| Adaptive agent attacks ([Zhan et al., 2025](https://aclanthology.org/2025.findings-naacl.395/)) | Defense-specific adaptive attacks change the robustness question. | Prepared topical text and bounded rewriting commonly satisfy the evaluated gates. |
| AgentDojo ([Debenedetti et al., 2024](https://arxiv.org/abs/2406.13352)) | Legitimate task utility and targeted attacker success are distinct. | Reviewed outcomes and step-limit observations expose different operational profiles. |
| Detection and removal ([Y. Chen et al., 2025](https://aclanthology.org/2025.acl-long.890/)) | Detection and subsequent removal require joint examination. | Whole-passage decisions are interpreted with retained context and downstream behavior. |
| RAGAs ([Es et al., 2024](https://aclanthology.org/2024.eacl-demo.16/)) | Context relevance, faithful use and answer quality are separate dimensions. | Benign content availability is a positive, specifically defined result. |
| CorruptRAG ([Zhang et al., 2026](https://arxiv.org/abs/2504.03957v2)) | Corpus poisoning includes participation in retrieval. | Controlled insertion focuses this experiment on handling after a known screening opportunity. |

*Table 5.2. Relationship between selected prior methods and the present contribution. The final column is this thesis's interpretation of the checked studies and its own findings, not an assertion that those authors evaluated this testbed.*

The synthesis places the work within an established research problem while identifying what the implementation adds. The corpus, attack material, modular hooks, bounded procedure and linked evidence make it possible to inspect both successful and unsuccessful pathways. The interpretation consequently draws strength from reproducible detail rather than from a claim that all earlier work omitted agents or adaptive attacks.

### 5.7.2 Engineering work enables the empirical contribution

The testbed makes intermediate events available for analysis. The controller separates generated text from parsed actions and actual tool execution. Defense hooks preserve passage identities, decisions and relevant scores or matches. Session records connect those events to the answer and termination. These are consequential engineering choices because a security outcome cannot be interpreted reliably from an isolated response string when the research question concerns a multi-step agent.

Tool-name handling illustrates the practical work involved. Removing backslashes from a parsed name allows a generated form such as `search\_knowledge\_base` to resolve to the registered tool. That accommodation supports interaction with the controller grammar; it is distinct from screening the retrieved content. Preserving the distinction makes it possible to discuss formatting variation as an operational issue without counting it as evidence that a malicious passage was rejected (§3.2.1).

The bounded execution design also serves both engineering and measurement. A maximum number of reasoning steps defines when the controller must stop; separate generation and target-execution budgets make adaptive cases manageable; and resetting the target between rounds makes feedback travel through the revised document rather than an accumulated target conversation. Case identifiers retain the connection between those separate sessions. Incrementally saved reports preserve the resulting documents and outcomes for subsequent analysis (§3.4).

Provider retries and fallback support are another part of obtaining usable execution records. Their existence does not identify which provider served every saved request, so report-level labels are retained at their documented scope. More generally, a technical error is recorded separately from a valid unsuccessful attack. This distinction protects the meaning of a favorable result: it should describe the observed defense or agent behavior, rather than an unavailable service being treated as security resistance.

Evidence management turns this engineering effort into an inspectable research contribution. Original judgments and accepted reviews remain available; case/source identifiers connect derived tables to saved records; versioned analyses preserve prior outputs; and file manifests check that the inputs used in the analysis remain unchanged. These controls support reconstruction of the analysis even where repeating the entire model-serving environment would require additional artifact information. The reproducibility appendix develops that distinction in full.

### 5.7.3 Operational recommendations from the findings

The results support several recommendations for evaluating and operating systems with a similar content boundary. They are reasoned implications of the completed observations, not measured improvements from a new deployment. Table 5.3 connects each recommendation to its evidence.

| Decision point | Recommendation | Evidence motivating it |
|---|---|---|
| Selecting relevant content | Calibrate with clean-content availability and inspect targeted documents separately. | D1's favorable cross-query calibration coexists with admission of query-tailored material. |
| Defining lexical coverage | Retain matched-rule attribution and test varied wording and legitimate quotations. | D2 source profiles and paired revisions reveal both recognized forms and their limits. |
| Measuring an iterative session | Preserve per-search decisions and state whether exposure is first-search or session-level. | Four D1 sessions admit the document after an initial rejection. |
| Assessing outcomes | Report reviewed objective success and execution completion separately. | Similar admission rates coexist with different reviewed and step-limit profiles. |
| Budgeting adaptive evaluation | Define preparation attempts, evaluated rounds and case denominators. | R2 is a selected additional attempt within an existing case. |
| Assessing benign behavior | Measure content retention, response refusal and answer quality at their respective stages. | Saved D1/D2 checks support availability/retention rather than a complete task-quality score. |
| Extending the apparatus | Add mechanism-specific handling records alongside compatible common outcomes. | A transformation or action restriction cannot be characterized by a passage-block rate alone. |

*Table 5.3. Evidence-led evaluation and operational recommendations. These are implications for similar research/application settings, not an independently tested intervention package.*

Operational control should also reflect what an action is allowed to do. OWASP recommends separating external content and restricting application privileges, among other measures. That guidance is relevant because even an admitted instruction need not acquire permission to perform every proposed operation. The present testbed's explicit tools provide an architectural location where later permission checks could be studied ([OWASP GenAI Security Project, 2025](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)).

Computational practicality remains part of the design rationale. D1 uses a local encoder-based comparison, and D2 uses explicit local normalization and matching; neither requires an added generative-model judgment for each defense decision. This makes their intermediate behavior accessible within the selected computing setup. The recorded full-session durations, however, include generation and repeated tool interaction, so they do not establish a filter-only speed advantage. The thesis consequently derives its operational recommendations from measured behavior and inspectable mechanism rather than an unsupported timing ratio.

The overall practical implication is to make decisions and outcomes visible at the level where they occur. Relevance selection, lexical recognition, authority handling, action execution and completion are different responsibilities. An evaluation that records each relevant responsibility can explain why a configuration appears favorable, which behavior remains operationally difficult and what a future defense should be designed to change.

## 5.8 Validity, Transferability and Evidential Scope

### 5.8.1 Conclusions follow the measured construct

The study's principal evidential strength is the connection between defined events and retained records. Static exposure is reconstructed across the relevant searches, static integrity follows the reviewed taxonomy, and disruption after exposure includes a defined termination observation. Formal adaptive reports retain reviewed success and their recorded admission fields. These definitions permit specific conclusions about the collected executions. Their differing scopes are also a limitation on using one headline rate to represent every part of the system.

The distinction is particularly important for adaptive completion. Case-level co-occurrence can place success and step-limit text in different rounds, while the same-round cross-tabs describe the corresponding within-round observations. Neither is silently converted into a new integrity-only label. The accepted review process supplies the reported adjudication; it does not constitute an independent experiment establishing universal judge accuracy. Retaining the linked outputs and original labels makes the adopted outcome interpretation inspectable.

Benign availability and threshold calibration have similarly defined scope. The D1 safe subset is a slice of the saved calibration scores, not a separate validation collection. D2's sweep inspects candidate passages directly. These procedures support the stated retention results but leave final-answer correctness to an evaluation designed for that construct. An independent query/document set would extend the operating-point evidence; a task-quality assessment would extend the benign-content evidence. Each extension has a clear purpose because the current measurements are explicitly defined.

### 5.8.2 Comparisons describe recorded configurations

Cross-configuration findings are descriptive. D1's first-search input includes its recorded wrapper, while D2 uses the extracted topical query; formal runs also preserve their recorded judge/mutator labels and stopping decisions. Shared starting documents make the formal comparison informative, but those common inputs do not isolate every other factor. The results are therefore interpreted as profiles of the actual configurations, with controlled attribution of a defense-only or training-only effect reserved for matched comparisons.

Fixed and adaptive evaluations also represent different document preparation and execution procedures. The source/preparation strata and formal-case identifiers preserve those differences. This is valuable evidence about how attacks interact with the defenses, but a subtraction between their headline percentages is not an estimate of the effect of feedback alone. More attempts, generated topical content, response information and the selected R2 population all belong to the formal protocol being evaluated.

Statistical interpretation follows the same principle. Counts and intervals describe the selected benchmark and the specified analysis unit. Attack-identifier grouping is retained where static executions recur, and formal rates use actual valid cases. A zero observed event count is informative about that population but does not establish impossibility elsewhere. The exploratory breakdowns explain where variation appears; they are not presented as preregistered significance tests or universal model rankings (§3.5.9).

### 5.8.3 Transfer to other systems and analytical reproduction

The controlled insertion design gives a known passage a screening opportunity. Its strength is the direct connection between submitted content, handling and continuation. Its transfer boundary is that a real corpus-poisoning attacker must also cause the material to be encountered. CorruptRAG's single-document poisoning study includes that retrieval participation within its threat model. A natural-retrieval extension would therefore answer a complementary question about the earlier part of the pathway ([Zhang et al., 2026](https://arxiv.org/abs/2504.03957v2)).

The findings also concern the recorded local model, corpus and controller conditions. Different model artifacts, longer documents, other domains, additional tools or different execution budgets could change the outcome profile. Corpus additions in this project addressed insufficient query coverage and made more task-related reference content available (§3.2.2). They are part of the documented apparatus; transfer to another corpus requires examining its own candidate information and attack documents. The available memory mechanism likewise does not establish a separate evaluation of persistent attacks across user conversations.

Reproducibility has two useful levels here. Saved records and versioned analyses support analytical reproduction of tables, figures and case interpretation. Reconstructing every serving condition additionally requires exact model artifacts, dependencies and corpus/code versions where recoverable. The methodology and appendix distinguish these levels rather than assuming that a runtime tag alone fixes an entire environment. This makes the available evidence reusable now and identifies the specific metadata that a subsequent evaluation should preserve from the outset.

These limitations bound the reach of the conclusions; they do not remove the observed findings. The study provides a traceable account of the evaluated semantic and lexical mechanisms, their interaction with prepared documents and the resulting agent behavior. Its strongest application is as empirical evidence and an evaluation approach for systems with a similar document/tool boundary. Broader deployment claims require the corresponding tasks, controls and outcome measures.

The static records show model- and source-specific differences. D2 and D4 shared the same first search inputs in 1,199 cases and identical submitted passage text where that text could be verified on both sides. D1 used a different first search input. These protocol observations help interpret why the same endpoint can be compared across configurations while each estimate still belongs to its own cohort. A study designed to estimate the cause of step-limit termination would need a matched control under the same evaluation conditions.

## 5.9 Extending the Defense Architecture

### 5.9.1 Layering begins with different responsibilities

The findings motivate a broader architectural question: which responsibilities should be assigned to document handling, instruction priority and action control? D1 and D2 supply two interpretable inspection signals, but neither signal alone specifies everything the agent is authorized to do. Future defenses can therefore address additional responsibilities instead of merely increasing the restrictiveness of the same gate.

Spotlighting offers a relevant example of a different operation. Hines et al. use delimiting, datamarking or encoding to signal that external content comes from a lower-trust source. Their reported results concern the models and tasks in their experiments. The mechanism motivates asking whether an application can preserve useful material while changing how apparent instructions within it are treated. It should be assessed through transformation-specific handling and downstream outcomes, rather than a block rate alone ([Hines et al., 2024](https://arxiv.org/abs/2403.14720)).

StruQ addresses separation through a secure frontend and structured instruction tuning, while SecAlign uses preference training to favor legitimate-task responses over injected responses. These examples place some responsibility in input structure or learned behavior. They require different implementation and evaluation commitments from a local passage screen, and their reported protection cannot be assigned to this testbed without the corresponding evaluated components ([S. Chen et al., 2025](https://www.usenix.org/conference/usenixsecurity25/presentation/chen-sizhe); [S. Chen et al., 2024](https://arxiv.org/abs/2410.05451)).

The design space consequently extends beyond a conjunction of D1 and D2. It includes inspection, transformation/tagging, structured source boundaries, learned instruction handling and permissions at the action interface. The present results motivate examining these mechanisms together, while Chapter 6 can prioritize concrete extensions. No result for an unfinished defense or an unexecuted combination is introduced here.

### 5.9.2 Representation and ordering are part of a combined design

Figure 5.1 presents one candidate route for a future experiment. It preserves original content and provenance, uses an inspection representation where required, and passes an explicitly constructed representation onward only after the configured handling decision. A transformation can then add source signals, while an action policy can restrict what the controller executes. The diagram is an original conceptual synthesis of the mechanism distinctions developed in Chapters 2–5.

![Candidate architecture for content handling and action policy](/data/my-vault/Research/thesis/artifacts/thesis_recovery/chapter_5_discussion_v1/figures/figure_5_1.png)

*Figure 5.1. Conceptual route for evaluating broader defense layers. Inspection, content handling, source signalling and action policy have different responsibilities. Components are candidate options; their ordering and joint behavior require evaluation. The diagram does not represent an implemented or measured combined defense. Its literature basis includes spotlighting, structured-query defenses and privilege controls ([S. Chen et al., 2025](https://www.usenix.org/conference/usenixsecurity25/presentation/chen-sizhe); [Hines et al., 2024](https://arxiv.org/abs/2403.14720); [OWASP GenAI Security Project, 2025](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)).*

The distinction between representations is important. D2 already normalizes an inspection copy while preserving a retained passage's original text. A later tagging or encoding mechanism would change another representation: the content delivered to the agent. Inspecting before that transformation and inspecting after it can expose different strings to a matcher. A combined system should therefore record which representation each component receives instead of assuming that moving the same rules to another location leaves their behavior unchanged.

Ordering can also affect retained context. One layer can remove a passage that another would have transformed or used; a shared score can make two rejection decisions dependent; an action restriction can prevent an operation even though the content was admitted. These interactions are reasons to evaluate a concrete sequence. Separately observed protection rates cannot simply be multiplied to obtain a combined guarantee.

### 5.9.3 A mechanism-appropriate comparative evaluation

A future comparison should identify the actual component configuration, preserve common tasks and delivery conditions, and allow attack preparation appropriate to each tested mechanism. Individual components and their combined configuration can then be examined with compatible response/completion endpoints. Table 5.4 identifies additional observations needed to explain each mechanism.

| Candidate responsibility | Mechanism-specific observation | Shared outcome to retain |
|---|---|---|
| Semantic or lexical inspection | Scores, matches, inspected representation and handling decision | Reviewed response and execution termination |
| Tagging or transformation | Applied transformation, retained information and the representation delivered to the agent | Reviewed response, completion and task quality |
| Structured input or learned priority | Valid source boundary, required frontend/model configuration and behavior on conflicting text | Authorized-task performance and attacker objective |
| Action policy | Proposed operation, authorization decision and actual tool execution | Task completion and permitted consequential effects |
| Combined configuration | Layer order, component decisions, interactions, retained context and measured cost | Compatible security/utility endpoints across configurations |

*Table 5.4. Candidate observations for a future mechanism-aware evaluation. These are proposed measurements, not current empirical results or a requirement that every mechanism remove passages.*

The existing testbed provides a starting point because its controller, defense hooks and records already separate several of these events. An extension should preserve that observability while adding only the measurements needed for the new responsibility. This allows future work to compare filtering and non-filtering approaches within a common outcome framework without forcing them into an identical internal decision rule.

The evaluated Spotlighting configuration shows how the same testbed can accommodate a representation defense and compare its downstream outcomes with filtering defenses. Future layered configurations can combine passage selection with provenance cues or other controls. Their interactions require an evaluation of the actual combined system, using handling measures suited to each component and shared response and completion measures.

## 5.10 Chapter Summary

The findings show that semantic relevance, recognizable instruction forms and downstream behavior describe different parts of an agentic attack pathway. D1's calibration and benign-content measurements justify its local operating choice, while prepared documents and later searches explain how the same gate can admit adversarial content. D2 provides transparent lexical decisions and favorable measured benign retention, while varied collections and paired revisions reveal the relationship between recognizable forms and the documents that pass.

The formal procedure adds a bounded account of response-informed attack development. High recorded admission coexists with different reviewed outcomes and completion profiles, so the second round is interpreted through both its added successes and its termination observations. Saved semantic measurements explain substantial topical change during preparation, while same-round associations preserve the distinction between an admission property and a complete outcome model.

The research contribution is the connected, inspectable account of those events, supported by implementation work, diverse material, reviewed outputs, session traces and reproducible analysis. Its practical value is a clearer basis for evaluating what a defense changes and what an agent subsequently does. The conceptual architecture extends that reasoning to future mechanisms while leaving their effectiveness to evaluation. Chapter 6 draws together the supported conclusions and identifies priorities for further development.
