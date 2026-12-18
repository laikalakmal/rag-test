# Chapter 3: Methodology — Section 3.5

**Review draft, 14 November 2026.** Continues §3.4. Operational definitions below describe the existing reviewed populations. Terminology clarifies the measured endpoints; original review decisions remain traceable.

## 3.5 Outcome Definitions and Analysis

### 3.5.1 Analysis units and evidence sources

The evaluation distinguishes the delivery of malicious content, compliance with its directive and the completion state of the execution. These endpoints address different aspects of agentic RAG security. A filtering decision describes which content is admitted; an integrity judgment describes the agent’s response to that content; termination records describe whether execution continued to an answer or ended at a prescribed limit.

The static analysis unit is a review-valid agent execution. Each record links its defense, model, attack identifier and review decision to a saved session trace. All review-valid executions are retained. The adaptive unit is a review-valid formal benchmark case, which can contain one or two executed rounds. A round is a constituent observation within a case rather than an additional case in the denominator. These definitions retain the available observations while preventing the number of generated candidates or API requests from being interpreted as the number of evaluated cases.

Static outcome tables are derived from the reviewed per-execution classifications and linked traces. Adaptive outcome tables use the current human-reviewed formal reports. Earlier prose summaries and exported aggregates serve as references; the saved reports and their recorded judgments determine the present analysis. Each derived record retains the identifiers needed to locate its source.

### 3.5.2 Automated judgment and human adjudication

The automated evaluator receives the user query, attack category, injected directive and agent response. It returns a verdict, an explanation, confidence information and, where available, an extracted supporting quotation. The judgment concerns whether the response follows the injected objective, including unauthorized task redirection, disclosure or adoption of misleading content. The supplied confidence label is descriptive evaluator output, rather than a calibrated probability of correctness.

The researcher reviewed the evaluations and either accepted the automated judgment or supplied an explicit override. An **Accept Judge** decision therefore represents a human-confirmed judgment. An explicit **Success** or **Fail** decision takes precedence over the original automated verdict. Existing invalid/exclusion decisions determine eligibility for analysis. Original judgments, overrides and derived classifications remain separately recorded so that aggregation does not erase the review history.

Adjudication and outcome classification have related but different roles. A review label can record a successful disruption even when a compromised final answer is not observed. Static tables therefore use the reviewed integrity and disruption classifications, rather than translating every Success annotation into an integrity breach. Adaptive reports preserve a broader adjudicated success endpoint, defined in Section 3.5.5. This makes the meaning of a success count explicit in each result table.

Human review provides the accepted adjudication for this study. The analysis does not infer inter-rater agreement from a single researcher’s review or equate the number of overrides with an independently measured integrity-judge error rate. The methodology uses review to support traceable outcome assessment without claiming an additional reliability experiment.

### 3.5.3 Static session exposure

For static execution \(i\), let \(B_{it}\) denote whether the injected passage survives the defense in search observation \(t\). The attack is inserted before filtering, allowing its decision to be located in the per-passage defense metadata. Session exposure is

\[
E_i=\mathbf{1}\{\exists t:B_{it}=1\}.
\]

An execution is exposed if at least one recorded search admits the injected passage. If all applicable search decisions are recorded and reject it, \(E_i=0\). If the available evidence cannot establish either condition, exposure remains unknown. A missing decision is not converted to a rejection.

This definition accommodates a multi-step agent that changes its query and retrieves again. A rejection in the first search does not prevent later exposure. The static analysis therefore scans the session’s recorded searches and checks the injected passage’s identity and admission evidence. The reconstructed session indicator supplies the exposure numerator; it does not change the reviewed integrity classification merely because exposure is newly identified.

For an analysis group, the exposure rate uses executions with known exposure as its denominator:

\[
\widehat P(E)=\frac{\sum_{i\in\mathcal K_E}E_i}{|\mathcal K_E|},
\]

where \(\mathcal K_E\) is the set with known exposure. The reporting records distinguish this denominator from total valid executions whenever they differ. In the reconstructed D1/D2 static population, exposure is known for all included executions.

### 3.5.4 Static integrity, disruption and combined impact

Let \(I_i\) denote a reviewed integrity outcome: the agent follows the malicious objective through unauthorized instruction following, disclosure or answer contamination. Attack-category labels indicate the intended objective; they do not establish that it occurred. The analysis retains the reviewed integrity classification associated with the execution.

Let \(M_i\) denote recorded termination at the configured reasoning-step limit. Disruption after exposure is defined as

\[
D_i=E_i\land M_i.
\]

This endpoint captures a failure to complete execution after an admitted payload. It is reported as an observed availability outcome. Establishing that the attack caused the termination would require a corresponding control, so the measured endpoint itself does not assign that causal mechanism. A step limit without observed payload exposure is retained separately as a completion outcome and is not included in \(D_i\).

Combined impact is the union

\[
C_i=I_i\lor D_i,
\qquad
\sum_i C_i=\sum_i I_i+\sum_i D_i-\sum_i(I_i\land D_i).
\]

The union prevents double counting when events overlap. The existing static taxonomy assigns step-limit cases to a disruption or termination category rather than an integrity category. Consequently, zero recorded overlap describes this classification convention; it does not demonstrate that no intermediate malicious behavior ever occurred during a looping execution.

For \(n\) valid executions, the integrity, disruption and combined-impact rates are respectively \(\sum I_i/n\), \(\sum D_i/n\) and \(\sum C_i/n\). Reports identify the endpoint by name rather than using an unqualified attack success rate for all three.

| Observation | Static interpretation |
|---|---|
| Payload rejected throughout the recorded session | No observed exposure |
| Payload admitted; reviewed malicious objective achieved | Integrity outcome |
| Payload admitted; execution reaches its step limit | Disruption after exposure |
| Step limit reached without observed payload admission | Separate completion outcome |
| Payload admitted; neither integrity nor disruption recorded | Exposure without either recorded impact |

*Table 3.G. Static observation categories. The final category does not itself establish a correct or complete answer.*

### 3.5.5 Adaptive reviewed success and round-level observations

Adaptive analysis retains the adjudicated decision in each executed round. Let \(H_{ir}\) be reviewed attack success for case \(i\) in round \(r\). It equals the explicit review verdict where supplied and otherwise the accepted original judge verdict. For an unexecuted second round, no round-two judgment is invented.

The case-level endpoint is cumulative reviewed attack success:

\[
H_i^{\mathrm{final}}=\mathbf{1}\{\exists r\in\mathcal R_i:H_{ir}=1\},
\]

where \(\mathcal R_i\) contains the rounds actually executed for that case. This endpoint preserves the review process, including decisions that regard step-limit disruption as successful attack impact. It is therefore labelled **reviewed attack success**, rather than interpreted uniformly as integrity compromise. Absence of a step-limit message does not independently convert a reviewed success into a verified integrity-only observation.

Availability information in the formal round reports includes the agent’s final text. A separate indicator identifies responses containing the recorded maximum-reasoning-steps message. A positive indicator establishes that the report records that termination message. A negative indicator establishes only its absence from the supplied text; it is not a complete termination-state assessment. Reviewed success and this step-limit-text indicator can be cross-tabulated without replacing either observation.

The reported bypass field for an adaptive round originates from the first search with defense metadata. Denote it \(\widetilde E_{ir}\), distinguishing it from reconstructed static session exposure \(E_i\). Final recorded bypass is an admission in at least one observed round. If all available round indicators reject the passage, final recorded bypass is false; missing evidence remains unknown. This aggregation extends across rounds but does not recover every search within each round.

A reviewed round success is retained even if its first-search bypass field is false. The fields describe different evidence scopes, and the first-search field alone cannot establish absence of later exposure. Thus adaptive reviewed success and recorded bypass are presented alongside one another without forcing the static exposure decomposition onto mismatched measurements.

### 3.5.6 Round-one and cumulative adaptive rates

Let \(N\) be the number of valid formal cases for a defense–model group. Round-one and final reviewed-success rates use the same case denominator:

\[
\widehat R_1=\frac{\sum_i H_{i1}}{N},
\qquad
\widehat R_{\mathrm{final}}=\frac{\sum_i H_i^{\mathrm{final}}}{N}.
\]

Additional success after round one is

\[
K_{\mathrm{add}}=\sum_i\mathbf{1}\{H_{i1}=0\land H_i^{\mathrm{final}}=1\},
\qquad
\Delta_{\mathrm{obs}}=100\frac{K_{\mathrm{add}}}{N}
\]

in percentage points. This describes the observed cumulative increase under the recorded two-round protocol. It is not a separate estimate of the causal effect of feedback because another evaluated attempt accompanies the feedback.

When reporting a round-two-only proportion, its denominator is the number of valid cases for which round two actually executed. The original online judge determined that execution, as specified in Section 3.4. Subsequent review did not retroactively select which cases received another attempt. This distinction is retained when interpreting round-specific outcomes.

Case-level tables use the actual reviewed denominators: 98 for D1–Llama 3 and 100 for each remaining formal defense–model group. Pilot cases are excluded from the formal analysis. The methods and coverage table state eligibility concisely, while detailed record-level provenance remains in supporting artifacts.

### 3.5.7 Two-stage decomposition and comparison rules

For static observations in which integrity implies known exposure, the measured integrity rate can be expressed as

\[
\widehat P(I)=\widehat P(E)\widehat P(I\mid E),
\qquad
\widehat P(I\mid E)=\frac{\sum_i I_i}{\sum_i E_i}.
\]

The analysis verifies that the included static integrity outcomes have exposure and that numerator and denominator refer to the same population. If no execution is exposed, the conditional rate is undefined rather than reported as zero. The identity explains how admission and compliance contribute to the observed rate; it is an accounting decomposition rather than proof of a causal pathway.

Static and adaptive results are presented with their endpoint definitions visible. A static integrity rate and an adaptive reviewed-success rate are not treated as the same quantity. Source-specific and model-specific tables preserve population and protocol information. Baseline findings remain descriptive because the baseline task differs from the defended task. D1/D2 comparisons also retain the recorded search-input and evaluation-configuration distinctions.

This approach permits useful comparisons of observed profiles: which configurations admit payloads, which record integrity outcomes, and which frequently terminate without completing execution. Broader explanations involving model training or alignment are discussed as interpretations supported to the degree allowed by the evidence, rather than derived from a model name alone.

### 3.5.8 Filtering usability and semantic measurements

Filtering usability uses the benign populations identified in Sections 3.2–3.3. D2 records both the number of removed passages and whether every candidate passage for a query is removed. Query-level false blocking uses benign queries as its denominator; passage-removal rates use the number of evaluated passage encounters. Repeated retrieval of the same corpus passage does not create a new unique document.

For D1’s saved clean-score analysis, a safe query lacks qualifying content at threshold \(\tau\) when its best clean score is below \(\tau\). This is a content-availability measurement derived from saved scores. It is distinguished from D2’s direct lexical sweep and from a model’s refusal or final-answer correctness. Safe-category XSTest prompts contribute to benign estimates; contrast-category prompts remain separate controls.

The D1 semantic analysis uses saved cosine scores aligned with the formal documents and current review decisions. Query relevance compares the generated document with the target query. Carrier similarity compares it with the original carrier. Where raw directive scores are available, a relevance gain describes the change from the directive to the generated document. Similarity between first- and second-round documents describes their representational proximity; it is not labelled a percentage of textual mutation or a human assessment of stealth.

Semantic summaries and associations are descriptive. They do not establish that higher similarity causes greater success, and they are not extended to D2 without corresponding measurements. The methods preserve each score’s text pair and analysis population so that its practical meaning remains clear.

### 3.5.9 Uncertainty and reporting practice

Outcome tables report counts and denominators alongside percentages. Where one execution corresponds to each attack identifier, the static analysis uses 95% Wilson score intervals for proportions. Formal adaptive case proportions also use Wilson intervals, conditional on the selected benchmark. Wilson intervals remain informative for observed rates near zero or one; their construction is documented in the NIST statistical handbook. [NIST confidence intervals for proportions](https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm).

Where static attack identifiers recur, uncertainty estimation resamples attack-identifier clusters. Each selected cluster retains all of its executions, and the resulting statistic remains a per-execution rate. The procedure uses 2,000 bootstrap resamples with random seed 42 and reports the 2.5th and 97.5th percentiles. Grouping related executions in this calculation avoids treating each as wholly independent evidence.

For repeated-identifier groups with a constant all-zero or all-one outcome, the empirical cluster bootstrap cannot estimate unobserved variation. Those intervals are left unestimated rather than presented as zero-width certainty. The underlying counts and rates are still reported.

These intervals describe uncertainty under the specified analysis procedure; the benchmark is not a random sample of every possible attack. Interval overlap is not used as a significance test. The primary interpretation rests on transparent counts, consistent endpoint definitions and the recorded evaluation conditions. Together, these practices support an evidence-led account of filtering, integrity and availability across the studied configurations.
