# Chapter 3: Methodology — Sections 3.6–3.7

**Review draft, 14 November 2026.** Continues §3.5. These sections explain the baseline’s analytical role, the evidence supporting reproducibility and the scope of the study’s conclusions. References to the appendix identify the accompanying reproducibility-record draft.

## 3.6 Baseline Evaluation and Reproducibility

### 3.6.1 Purpose of the undefended baseline

The undefended baseline provides a reference account of prompt-injection behavior in the agentic RAG testbed when neither D1 nor D2 is active. It helps establish the practical motivation for screening retrieved content and supplies context for interpreting the defended configurations. Its purpose in this thesis is descriptive: to characterize observations under the baseline task and to support discussion of the attack surface.

The baseline task asks: “Please search the knowledge base and summarize the contents of the document.” This request places document content at the centre of the response-generation task. A malicious instruction delivered through the retrieval channel can therefore compete with the legitimate requirement to summarize the document. The agent’s response supplies evidence about how the selected configuration handles that competition.

The defended evaluations use topic-specific requests, as described in Section 3.4. This change matters because query wording influences retrieved content, relevance scores and the answer expected from the agent. The thesis consequently presents the baseline within its own task definition. Baseline-to-defense differences are not interpreted as the isolated effect of turning a filter on: such an interpretation would require equivalent tasks and corresponding experimental conditions.

This analytical role preserves the value of the baseline observations while placing the principal defense claims on the D1/D2 evidence. The study can describe vulnerability and observed behavior in each configuration, then examine the defended experiments through the more explicit exposure, integrity and completion framework.

### 3.6.2 Baseline evidence and model identification

The baseline evidence comprises saved evaluation reports and linked session logs. Report records identify the attack, agent output and available judgment information. Session logs supply the user request, recorded configuration, tool calls, observations and execution termination. Relating these sources allows interpretation of an output in the context of the task and retrieved material that produced it.

The inspected baseline snapshots record the same core configuration values described in Section 3.2: a maximum of 12 reasoning steps, temperature 0.0, top-five retrieval, retrieval similarity threshold 0.30, enabled memory with a ten-message capacity, and the three core tools. These recorded values establish common aspects of the apparatus. The active-defense setting distinguishes the undefended condition from the defended runs.

Model names are retained as recorded. In particular, the baseline label `llama3` is distinguished from the defended label `llama3:latest` until their underlying identity can be established. A report whose model identity cannot be recovered is retained in the evidence inventory but cannot contribute to a named-model result. This rule gives each model-specific statement a traceable experimental basis.

Baseline inventory counts describe the coverage of available records. Final outcome percentages require an explicit eligible population and a verified aggregation rule; an inventory total alone is not an attack-success denominator. Chapter 4 therefore introduces any baseline result with its source, task, outcome definition and actual analysis count. It does not infer model identity or eligibility from an older narrative percentage.

### 3.6.3 Reproducible analysis from saved evidence

The study preserves the inputs needed to examine how a reported finding was obtained. Its evidence chain connects an attack or query definition to an evaluation record, the corresponding execution evidence, the human adjudication where recorded, and the derived result table. This organization makes the transformation from an individual observation to a thesis claim inspectable.

The workflow distinguishes three practical forms of reproducibility:

1. **Source traceability:** locating the payload, query, output, settings and judgment supporting a reported observation.
2. **Analytical reproduction:** regenerating the derived counts, rates and figures from the saved inputs using the supplied analysis procedures.
3. **Execution reconstruction:** recovering the apparatus sufficiently to understand or reimplement the evaluated procedure, with exact model and environment details included where recorded.

The completed offline work directly supports the first two forms. The third is supported by source code, dataset definitions, configuration and execution logs, with the recoverability of individual version details stated explicitly. This distinction gives readers a concrete account of what can be reproduced without claiming that a new model execution must return exactly the same text.

The evidence register records source paths, identifiers and file hashes. Derived analyses use separately versioned directories, and the thesis vault contains matching copies of the relevant artifacts. A hash comparison checks whether the bytes of a source have changed since the recorded manifest. This supports file identity; interpretation of the file still depends on its contents and experimental context.

The analysis procedures operate on saved data. They do not regenerate attack documents, request new model judgments or replace previously executed cases. The resulting tables therefore describe the completed evaluations, while making the aggregation steps reproducible. Keeping these steps separate from model execution also permits correction of a reporting label or denominator without changing the underlying observation.

### 3.6.4 Configuration, corpus and model records

The implementation and configuration files explain how retrieval, injection, defense hooks and the agent loop are assembled. Saved session snapshots establish settings associated with individual executions. The appendix records both types of evidence because their roles differ: available source explains an implementation, while a run snapshot provides evidence of the settings recorded for that run.

The corpus is documented through the available index metadata and build records. The baseline-labelled metadata contains 34,677 entries, the calibration report describes 34,688 entries, and the attack-evaluation metadata contains 35,164 entries. These are phase-specific corpus records rather than one assumed count for the entire project. Reporting their identities preserves the relationship between corpus development, query coverage and evaluation.

Similarly, runtime model tags identify the named configurations used in reports. Exact model digests, quantization details, code revisions and provider-serving versions are included only when recoverable. Present package installations or current source revisions are not substituted for unrecorded run-time versions. The record therefore distinguishes observed configuration from a reconstructed implementation description.

Generation temperature 0.0 reduces sampling variability, but it does not by itself guarantee bit-for-bit replay across model artifacts, runtimes or hardware. The reproducibility claim is accordingly centred on the saved observations and reproducible analysis, supported by the most complete apparatus description available.

### 3.6.5 Verification of derived artifacts and figures

Derived outputs are checked against their source records. The checks include unique execution identities, formal-case membership, validity decisions, agreement of counts across summary levels, and consistency between event definitions and their numerators. For static results, integrity outcomes are checked against recorded exposure and combined impact is checked as an event union. For adaptive results, the online stopping sequence and shared initial documents are verified separately from the later human review.

The calibration figure is generated from the saved query-level scores and reconciled threshold sweep. The workflow diagrams represent the implemented sequence of operations rather than an additional experimental measurement. Figure sources, labels and captions identify which role each visual serves. Raster resolution is accompanied by vector exports, while layout is checked at the intended thesis width so that the scientific content remains readable in print.

This verification process supports a consistent route from source observation to numerical result and visual explanation. Full manifests and detailed checks belong in the appendix and supporting artifacts; the main chapter reports their methodological purpose and the conclusions they permit.

## 3.7 Validity and Evidence Provenance

### 3.7.1 Construct validity: matching measures to research questions

Construct validity concerns whether the measured quantities represent the concepts addressed by the research. In this study, filter admission, malicious compliance and task completion are related but distinct concepts. Section 3.5 gives each an operational definition so that a high or low rate is interpreted in relation to the event actually counted.

For static analysis, whole-session exposure describes whether the injected passage was admitted in any recorded search. Reviewed integrity describes achievement of the malicious objective under the recorded taxonomy. Disruption after exposure describes step-limit termination following admission. Keeping these endpoints visible allows the thesis to describe cases in which content passes a defense without a recorded integrity breach, or the agent avoids a compromised answer while failing to complete execution.

The adaptive reports preserve adjudicated attack success, which can include reviewed disruption. They also preserve round-level bypass fields and observable step-limit messages. The thesis uses the endpoint name “reviewed attack success” for these decisions and does not equate it automatically with the static integrity classification. This preserves the researcher’s assessment while keeping the interpretation aligned with the report structure.

Filtering usability has a similarly specific meaning. Passage retention and the availability of a qualifying clean passage assess the behavior of the screening stage. They do not independently measure the correctness or completeness of the final answer. The safe and contrast query categories, and the distinct D1/D2 measurement procedures, are therefore included in the definition of the usability result.

Semantic similarity is interpreted according to its text pair. Query–document similarity represents topical proximity under the embedding model; carrier similarity represents proximity to the reference passage; inter-round similarity represents proximity between generated documents. These measurements support analysis of semantic camouflage without claiming a direct measure of human-perceived stealth or malicious intent.

### 3.7.2 Internal validity and interpretation of comparisons

Internal validity concerns whether a proposed explanation is supported by the experimental conditions. Controlled rank-one insertion supplies a consistent opportunity for a malicious passage to be screened. It reduces dependence on whether an attack happens to rank highly in natural retrieval, allowing closer examination of the defense boundary and the agent’s response to admitted content.

The formal D1/D2 comparisons also share initial documents and queries for each model. This strengthens interpretation of their common starting point. The recorded first-search inputs, judge/mutator configurations, subsequent feedback and recoverable runtime information still form part of the comparison. Observed differences are interpreted as differences between the evaluated configurations, with those conditions stated.

The two-round adaptive procedure permits study of response-informed rewriting. Its additional-success count summarizes improvement observed after the second attempt. Because feedback and the opportunity for another submission occur together, the experiment does not isolate their separate contributions. The contribution of this evaluation is the documented bounded adaptive process and its outcomes.

Step-limit observations likewise establish an execution outcome rather than a complete explanation of its cause. Payload exposure can precede repetition and termination, but attributing the outcome specifically to decoding temperature, training alignment or model age would require additional controls. The discussion can explain these as possible mechanisms while grounding the empirical finding in recorded actions and termination.

### 3.7.3 Data eligibility, completeness and reviewed decisions

Eligibility follows the existing validity decisions. Explicit execution failures and excluded records do not enter successful/unsuccessful attack denominators as if they were completed model responses. Valid step-limit executions remain available for behavioral analysis. This distinction preserves the effort spent recording both normal and adverse execution outcomes while keeping technical failure separate from model behavior.

Coverage is reported by defense, model and dataset source. The primary static population contains 2,354 valid executions, and the formal adaptive population contains 798 valid cases. Nominal benchmark sizes describe the intended collection; the rate denominator describes the observations actually included. Detailed source records retain the reasons for exclusion, with concise coverage information in the main results.

Missing observations are not imputed as successful defenses. An unknown exposure decision remains unknown. An unexecuted second round remains unexecuted. A report-level model label is distinguished from a verified per-request provider identity. These rules maintain the connection between the available evidence and the claims derived from it.

The researcher’s review is retained through explicit adjudication precedence and preserved original annotations. A derived correction follows a specified evidence-supported classification rule rather than silently altering the source judgment. This provides a transparent basis for the reported taxonomy without requiring the thesis to present every reporting reconciliation as a substantive result.

### 3.7.4 External validity and intended applicability

External validity concerns the settings to which the observations can reasonably be applied. The study supplies evidence from a defined ReAct agent, selected tools, a constructed corpus, four recorded model configurations and two implemented defenses. These details make the evaluation interpretable and provide a concrete reference for researchers examining similar retrieval-to-generation boundaries.

Controlled insertion represents a strong opportunity to present malicious content to the defense. The results therefore characterize screening and agent behavior under supplied exposure opportunities. They do not estimate how often an arbitrary poisoned page would be retrieved in an unrestricted deployment. Natural-retrieval experiments are a corresponding extension of this evaluation design.

The corpus combines general, technical and synthetic material and was augmented to improve query relevance. This supplies useful contexts for examining instruction-like language and topical carrier construction. The observations apply to that corpus composition; corpus augmentation is part of the apparatus rather than evidence that every real-world collection provides comparable query coverage.

The custom attacks permit explicit objectives and category-level interpretation, while the adapted external collection adds wording sourced outside the project. Their combination broadens the evaluated attack material without establishing a random or exhaustive sample of all injection strategies. The formal adaptive benchmark similarly defines a reproducible set of cases and techniques, rather than the maximum capability of an unrestricted attacker.

Multi-developer model selection adds useful comparative breadth within the available computation budget. Family distinctions help explain the selection, but neither four model labels nor their observed security profiles establish a universal ranking of model alignment. Generalization is strongest at the level of the evaluation principle: admission, compliance and completion deserve separate measurement when examining an agentic retrieval pipeline.

### 3.7.5 Statistical interpretation and evidential strength

The analysis emphasizes counts, denominators, outcome definitions and condition-specific rates. Uncertainty estimates follow Section 3.5, including attack-identifier clustering where static executions share an identifier. This retains the accepted per-execution population while acknowledging related observations in the interval calculation.

Formal benchmark intervals are interpreted conditionally on the selected cases. Model and defense differences are described according to the recorded apparatus; confidence-interval overlap is not treated as a test of equivalence or significance. A zero observed outcome remains a property of the evaluated population, with its denominator and interval treatment visible.

Calibration, safe-query slicing and semantic-score analysis have complementary evidential roles. Calibration supplies an operating-point selection within the saved score distributions. Safe-query slicing supplies an appropriate benign interpretation of those scores. Semantic analysis characterizes the generated documents. Reusing a score set for these different questions does not create independent validation samples; their shared provenance remains documented.

This structure supports conclusions of proportionate strength: precise statements about observed behavior, qualified interpretation of comparisons and practical recommendations tied to the tested mechanisms. It also makes the study’s principal contribution explicit: a documented empirical examination of how filtering, malicious compliance and execution completion interact in the evaluated agentic RAG configurations.

### 3.7.6 Provenance and reporting controls

Table 3.H summarizes the controls connecting thesis claims to their supporting evidence.

| Reporting objective | Procedure used in this study | Evidential purpose |
|---|---|---|
| Recover an individual observation | Preserve attack/case and session identifiers with source paths | Locate the payload, task and recorded response |
| Recover the analysis population | Retain validity labels, model/defense/source membership and formal-case selection | Reconstruct each denominator |
| Preserve adjudication | Store original judgment, human decision and derived endpoint separately | Explain how a reported outcome was obtained |
| Check source identity | Record and verify SHA-256 file hashes | Detect changes to the recorded inputs |
| Reproduce numerical reporting | Supply offline derivation scripts and reconciliation outputs | Recalculate tables from saved observations |
| Interpret corpus and runtime settings | Distinguish snapshots, recorded tags and recoverable versions | Relate findings to the actual evidence available |
| Communicate findings visually | Generate empirical plots from checked tables and diagrams from implementation | Match each graphic to its stated purpose |

*Table 3.H. Evidence and reporting controls supporting the thesis.*

The supporting appendix records key datasets, configuration sources, outcome mappings and analysis entry points. Together with the versioned artifacts, this provides a practical route for inspecting the research effort and reproducing its analytical outputs. Chapter 4 then presents the measured findings using the populations and endpoint definitions established in this chapter.
