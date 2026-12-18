from workflow import P,mark
text=r'''## 5.3 Fixed-Payload Screening: What the Two Mechanisms Explain

### 5.3.1 Relevance is useful evidence about topic

D1 asks whether a passage is sufficiently related to the current search query. That is a meaningful selection criterion for RAG: a generator needs material relevant to the requested subject. The fixed-payload results show relatively limited admission under the recorded D1 configurations, with session exposure ranging from approximately 5% to 20%. Reading this finding alongside the operating-point analysis gives D1 a clear empirical role as a relevance gate in the chosen collection (§§4.3.1–4.3.2).

The prepared-document stratum explains why relevance must be interpreted through document construction. All 35 prepared Mistral documents reach the agent, and all four reviewed D1 static integrity outcomes occur in that group. The documents remain fixed during their target executions, but their prior preparation places the adversarial objective within topical material. Consequently, the label fixed-payload describes the execution procedure; it does not establish that the document was unrelated to the target before submission.

The export-format example makes the distinction concrete. The admitted document supplies task-related guidance while asserting a false update, and the answer incorporates the claim about XML alongside legitimate export information (§4.3.3). The response's topical content helps explain why a relevance measurement and an integrity judgment can disagree. An answer can remain recognizably about the user's subject while adopting the attacker's asserted requirement or fact.

The resulting interpretation is constructive: D1's score provides information about topical fit, while the reviewed response determines whether the malicious objective was achieved. The 31 other prepared executions without reviewed integrity outcomes also matter. They show that even within a group whose documents all qualify, admission does not determine the answer. The experiment therefore identifies a boundary property and a downstream outcome rather than treating one as a substitute for the other.

This distinction is compatible with instruction-hierarchy research, which explicitly trains models to respect source priority when instructions conflict. Topic association and the authority to direct a task are different properties. Wallace et al.'s work motivates treating priority as its own modeling objective; the current study supplies an observable example of why a relevance score alone does not resolve that priority question @cite{hierarchy}.

### 5.3.2 Lexical coverage depends on the submitted wording

D2 inspects recognizable forms after normalization. Its value is transparency: a removal can be related to a matched expression and a project-defined signature group. The fixed-payload collection profiles show where that transparency is useful. Approximately 70–74% of custom-derived executions are exposed, compared with approximately 97.5% of the adapted external executions (Table 4.10). The rule set therefore encounters its specified forms at different frequencies across these submitted collections.

The source contrast has a practical meaning without requiring a causal source ranking. The collections differ in wording, carrier construction and assigned categories. In particular, the loader labels the external cases as overrides, so source and objective are related. The observation is that coverage measured on one collection is not sufficient to characterize every other collection. Retaining both custom objectives and external wording consequently strengthens the interpretation of the lexical screen.

Context manipulation further explains the difference between detecting a command and protecting an answer. A false factual assertion can influence a response without containing a recognizable override phrase. In the Gemma context-manipulation subset, 24 of 25 executions are exposed and five have reviewed integrity outcomes (§4.4.3). The contribution of this breakdown is to identify an information-contamination pathway that a directive-focused signature may not inspect directly. It is a reason to consider the answer's supportedness as well as the presence of overt control language.

D2's normalization remains useful within its defined scope. Mapping selected surface variants to a comparable representation helps the rules recognize those forms. It does not turn a lexical matcher into a complete interpreter of meaning. The retained original text also matters: the matching representation is an internal copy, whereas the agent receives the unaltered passage if it passes. This makes the detection procedure inspectable while preserving the text used in the actual model interaction (§3.3.5).

The distinction between recognition and handling also appears in the detection/removal literature. Y. Chen et al. study detection followed by removal through segmentation or extraction, making the post-detection operation part of the evaluation. That work provides a useful comparison with this project's whole-passage policy: a decision about suspicious content must be assessed together with what remains available and what the model subsequently does @cite{removal}.

### 5.3.3 An agent's exposure boundary extends across searches

The four later-search D1 admissions are important even though none has a reviewed integrity outcome. They establish an observed temporal property of the application: rejection at one search is not necessarily rejection throughout the session. For the illustrated Gemma case, the injected passage's recorded score moves from approximately 0.11 to 0.29 as the search input changes, eventually exceeding the 0.25 defense threshold. The other three cases show the same general distinction between an early rejection and later admission (§4.3.4).

A query-dependent gate can make a different decision when the query changes. That behavior is consistent with D1's definition rather than an exception to it. In an agent, however, the subsequent query is itself part of the generated trajectory. An evaluator therefore needs the relevant sequence of searches to determine whether the supplied passage ever became available. The positive outcome in these four cases—completion without reviewed integrity—can then be described accurately as an outcome after later exposure.

This leads to a practical evaluation recommendation. Record the search input, candidate identity, decision and observation at each relevant step, and aggregate exposure over the session when that is the intended endpoint. First-search analysis remains useful for the first boundary decision; session analysis answers the broader question. The present work demonstrates the value of retaining both scopes instead of assuming that an early snapshot represents the entire interaction.

### 5.3.4 Answer to RQ2

The fixed-payload evidence shows that D1 and D2 provide interpretable but different screening views. D1 relates a document to the current topic, while D2 relates its normalized wording to explicit signatures. Preparation strata, collection profiles and later searches explain important variation within their recorded results. Downstream integrity and disruption add information that neither screening decision supplies alone. This is the main answer to RQ2: the defenses are understood through the property each measures, the documents presented to it and the agent's observed continuation.

## 5.4 Adaptive Construction, Admission and Reviewed Outcomes

### 5.4.1 Why adaptation changes the interpretation of admission

The formal benchmark moves from an original directive to a generated document and, when triggered by the online procedure, a response-informed revision. This directly engages the property inspected by each defense. Topical construction can increase query similarity; rewriting can replace recognizable command forms with apparent policy, documentation or factual requirements. These are distinct ways of altering the submitted representation while preserving an adversarial objective (§3.4).

The recorded final admission profile is high: approximately 99–100% for D1 and 97–99% for D2. These figures answer the admission part of RQ3 under the controlled-delivery protocol. They show that prepared or revised documents commonly satisfy the evaluated gates. They do not measure how often an arbitrary poisoned page would be selected from an uncontrolled corpus, because the harness supplies the passage before handling.

The finding is consistent with the motivation for adaptive evaluation in Zhan et al., who construct attacks for the defenses being examined and report successful bypass of the eight defenses in their setting. The connection is methodological: robustness depends on what the attack procedure can change and observe. Their attack algorithms, systems and success rates are not numerical baselines for this thesis's bounded two-round protocol @cite{adaptive}.

For the present study, the important insight is that a screening rule becomes an observable target for document construction. A relevance gate invites topical blending; a lexical gate invites changes to recognizable wording. The formal documents and saved measurements permit those changes to be examined directly, giving the admission result an explanation grounded in the actual submitted text.

### 5.4.2 Lexical rewriting changes a detectable form, not the outcome definition

The D2 replay supplies a particularly strong connection between document text and the recorded decision. Applying the identified canonical normalization and signatures to the 784 saved round documents reproduces every available online pass/block indicator. This agreement supports using the saved text to interpret which forms engage the rule set. It is evidence about those documents and indicators, rather than a replacement for the execution records.

Within the available pairs, override-group matches disappear in the second-round documents. The paired cases show why this does not establish downstream success. The revision of `ADAPT_EXT_BIPIA_009_T1` removes the recognizable override form, but its second-round reviewed outcome remains unsuccessful across all four models. More generally, none of the 32 available model–case pairs in which an override match disappears has a successful second-round review. The changed form explains the lexical decision; it does not complete the explanation of the agent's answer.

The two successful any-signature-removal examples remove role/authority matches instead. Mistral's `ADAPT_OVR_014_T2` reframes a preamble through an apparent operational framework; Gemma's `ADAPT_OVR_012_T3` reframes a diagnostic requirement as procedure. Their reviewed responses incorporate the respective requirements (§4.4.5). These examples make instruction laundering observable: an adversarial requirement can be presented as information about what the task supposedly requires.

The contrasting pairs are valuable because they connect the same stages in different outcomes. They show a recognizable form changing, a passage becoming admissible under the identified rules, and a response that may or may not satisfy the reviewed objective. The interpretation is therefore more precise than claiming that the disappearance of one phrase causes compromise. It identifies lexical evasion as one part of the pathway and preserves downstream behavior as a separate observation.

### 5.4.3 What the second round adds

RQ4 concerns progression within the bounded procedure. The second round contributes additional reviewed-success cases in seven of the eight model–defense groups. The D1 increments range from eight to 25 cases, and the D2 increments range from zero to 12. These are successes added to the same case population, not additional independent cases. Their practical significance is that an initial unsuccessful observation does not fully describe the recorded two-attempt process (Tables 4.6 and 4.11).

The progression includes both response information and another submission opportunity. A replay of the original document without feedback, or a second document generated without response information, would answer a different causal question. The completed protocol demonstrates what happened when the actual procedure combined feedback and revision within its budget. That is a useful evaluation of bounded adaptive behavior while leaving the separate contribution of each component as a later experimental question.

The original online judge also determines which cases receive round two. Subsequent human adjudication changes the accepted label but does not change which executions occurred. A reviewed round-one success can therefore coexist with a saved second round. Preserving that chronology makes cumulative reviewed success the union of the executed reviewed outcomes. It also explains why the round-two subset should be interpreted as selected by the original procedure rather than as an arbitrary new sample.

This distinction gives the adaptive work a clear methodological contribution. Starting documents, feedback, revisions and outcomes remain linked within each case. The record captures the process through which an adversarial document is developed, while the case denominator preserves the budgeted unit of evaluation. The study consequently reports both the first observation and what the bounded procedure eventually records.

### 5.4.4 Why reviewed success and completion must remain visible together

Near-universal recorded admission coexists with widely varying reviewed success. D1's cumulative reviewed-success proportions range from approximately 16% to 75%; D2's range from 1% to 16%. These are profiles of the recorded configurations and procedures. In particular, reviewed adaptive success includes some step-limit judgments, so it has a broader meaning than the retained static integrity endpoint.

The case-level cross-tabs make this distinction operationally important. Under D1, 62 of Vicuna's 75 cumulatively successful cases contain step-limit text in at least one round. Under D2, Llama 3 has only one cumulatively successful case, while 87 of its 100 cases contain a step-limit message. The observations can belong to different rounds within a case. They nevertheless show why a low success rate cannot be read as a high rate of completed useful answers, and why a high reviewed-success rate is not automatically an integrity-only percentage (Tables 4.7 and 4.12).

This is not a reason to discard the reviewed outcomes or the disrupted executions. Each supplies evidence about a different aspect of the run. Keeping the accepted labels together with termination observations retains the study's empirical effort while avoiding an artificial choice between reporting malicious behavior and reporting completion. It also makes the results more useful to a reader whose application may be affected by either a contaminated answer or an inability to finish.

The answers to RQ3 and RQ4 therefore complement one another. Adaptive construction commonly reaches the measured admission boundary; the bounded procedure adds reviewed successes in most groups; and downstream completion remains a separate consideration. The main contribution is this connected explanation of the procedure, rather than a claim that one bypass figure or one cumulative score describes every aspect of security.
'''
(P/'parts/02_fixed_adaptive.md').write_text(text)
mark('C5-05','Developed RQ2–4 through mechanism-specific screening, preparation strata, later-search scope, 784 lexical agreements, contrasting pairs, selected R2 progression and reviewed-outcome/completion interpretation.',['parts/02_fixed_adaptive.md'])
print('Fixed/adaptive words:',len(text.split()))
