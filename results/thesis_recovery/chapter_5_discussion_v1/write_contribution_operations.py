from workflow import P,mark
text=r'''## 5.7 Research Contribution and Practical Implications

### 5.7.1 Relationship to existing research

The contribution is best understood as a connected empirical investigation within an observable agentic apparatus. Earlier work establishes indirect injection, formal attack descriptions, adaptive evaluation and varied defensive interventions. This thesis builds on those foundations by relating interpretable semantic/lexical decisions to prepared documents, successive searches, reviewed outcomes and termination in the completed testbed. Its value lies in the detail of that connection and the evidence retained to explain it.

Greshake et al. demonstrate that attacker instructions can enter through external material encountered by an application. The current study examines a controlled instance of that route at a knowledge-base observation boundary. The supplied-passage design gives the defense a known handling opportunity and makes its decision traceable. This is a focused examination of the external-content pathway established in that earlier work @cite{greshake}.

Liu et al.'s formal framework and benchmark show the importance of specifying attacker-controlled input, desired output and evaluation procedure. The present study applies that principle through explicit custom objectives, an external-text adaptation and distinct fixed/adaptive procedures. Its source and preparation breakdowns add interpretative detail within this apparatus: apparently similar aggregate rates can contain documents constructed in different ways @cite{openprompt}.

Table 5.2 locates the principal relationships. The comparisons concern methods and interpretation. Different tools, models, tasks, attacker budgets and outcome definitions prevent headline percentages from serving as direct rankings across these studies.

| Related work | Relevant contribution | Connection to the present findings |
|---|---|---|
| Indirect application attacks @cite{greshake} | External-content instructions can redirect integrated applications. | The study observes a known passage at the search boundary and follows its handling and continuation. |
| Formal attack evaluation @cite{openprompt} | Formal attack framing and systematic comparison clarify inputs and objectives. | Explicit populations, preparation strata and endpoints make the local outcomes interpretable. |
| Adaptive agent attacks @cite{adaptive} | Defense-specific adaptive attacks change the robustness question. | Prepared topical text and bounded rewriting commonly satisfy the evaluated gates. |
| AgentDojo @cite{agentdojo} | Legitimate task utility and targeted attacker success are distinct. | Reviewed outcomes and step-limit observations expose different operational profiles. |
| Detection and removal @cite{removal} | Detection and subsequent removal require joint examination. | Whole-passage decisions are interpreted with retained context and downstream behavior. |
| RAGAs @cite{ragas} | Context relevance, faithful use and answer quality are separate dimensions. | Benign content availability is a positive, specifically defined result. |
| CorruptRAG @cite{corrupt} | Corpus poisoning includes participation in retrieval. | Controlled insertion focuses this experiment on handling after a known screening opportunity. |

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

Operational control should also reflect what an action is allowed to do. OWASP recommends separating external content and restricting application privileges, among other measures. That guidance is relevant because even an admitted instruction need not acquire permission to perform every proposed operation. The present testbed's explicit tools provide an architectural location where later permission checks could be studied @cite{owasp}.

Computational practicality remains part of the design rationale. D1 uses a local encoder-based comparison, and D2 uses explicit local normalization and matching; neither requires an added generative-model judgment for each defense decision. This makes their intermediate behavior accessible within the selected computing setup. The recorded full-session durations, however, include generation and repeated tool interaction, so they do not establish a filter-only speed advantage. The thesis consequently derives its operational recommendations from measured behavior and inspectable mechanism rather than an unsupported timing ratio.

The overall practical implication is to make decisions and outcomes visible at the level where they occur. Relevance selection, lexical recognition, authority handling, action execution and completion are different responsibilities. An evaluation that records each relevant responsibility can explain why a configuration appears favorable, which behavior remains operationally difficult and what a future defense should be designed to change.
'''
(P/'parts/04_contribution_operations.md').write_text(text)
mark('C5-07','Synthesized the empirical/methodological contribution with seven prior studies and developed seven evidence-led operational recommendations, preserving controller, bounded-execution and provenance effort without unsupported latency or causal claims.',['parts/04_contribution_operations.md'])
print('Contribution/operations words:',len(text.split()))
