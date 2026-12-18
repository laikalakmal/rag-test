from workflow import P,mark
parts=P/'parts';parts.mkdir(exist_ok=True)
body=r'''# Chapter 6: Conclusion and Future Work

This thesis evaluated adaptive indirect prompt injection and two document-handling defenses in an agentic retrieval-augmented generation testbed. It connected the behavior of relevance filtering and normalized pattern matching to supplied attack documents, reviewed responses and execution completion. This chapter brings together the answers to the research questions, identifies the empirical and methodological contribution, and sets out future investigations motivated by the findings. The conclusions draw on the completed evidence in Chapter 4 and the interpretation developed in Chapter 5.

## 6.1 Main Conclusions

### 6.1.1 Answer to the central inquiry

The central conclusion is that document admission, reviewed malicious outcomes and completion provide different information about protection in an agentic RAG system. A relevance gate can admit task-related content carrying an unauthorized requirement. A lexical screen can recognize specified instruction forms while differently presented material passes. After admission, the agent may produce a reviewed malicious response, reach its execution limit, or have neither recorded impact. Evaluating these observations together gives a fuller explanation of the defended configuration.

The research supports that conclusion through 2,354 review-valid fixed-payload executions and 798 formal adaptive cases across the four recorded model configurations. Its value is the connection among documents, decisions and trajectories: the evidence identifies which property a defense inspects and what is recorded after that inspection. The baseline archive contributes descriptive execution context, while the defense-specific populations supply the principal security findings (§§4.1–4.6).

For the static integrity endpoint, the study organizes the pathway through

\[
P(I)=P(E)P(I\mid E),
\]

where \(E\) denotes session exposure and \(I\) denotes reviewed integrity in a population where integrity entails exposure. This conditional-probability relation connects the admission and response stages. Completion is retained as an additional observation, and the formal adaptive endpoint preserves its defined reviewed-success scope. The framework makes the source of an observed rate inspectable while keeping different outcome meanings explicit (§3.5).

The answer to the central inquiry is therefore mechanism-specific and stage-specific. The evaluated semantic and lexical defenses contribute observable screening decisions; prepared and revised documents can engage those decisions successfully; and the resulting response and completion profiles vary across the recorded configurations. The research establishes that connected account within its defined testbed rather than reducing protection to one aggregate percentage.

### 6.1.2 RQ1: model and baseline context

The evaluated model/controller configurations exhibit different response and completion patterns. A similar admission rate can coexist with different downstream behavior. In the D2 fixed-payload populations, exposure is approximately 88% across the four configurations, while disruption among exposed executions ranges from approximately 23% to 84%. These profiles show why model comparison should preserve both reviewed outcomes and execution observations (Table 4.14).

The 2,270-session baseline archive records the original task and controller behavior, including the recovered early Llama 3 run membership. Its descriptive role preserves the development effort and makes the execution setting traceable. The task differs from the later topic-specific evaluations, so the principal defense conclusions use their own reviewed populations. RQ1 is answered through those recorded profiles and baseline context; the experiments do not independently attribute their differences to a particular architecture or alignment method (§5.2).

### 6.1.3 RQ2: fixed-payload defense behavior

D1 and D2 inspect different properties of the supplied passage. D1 measures its relationship to the current search query; D2 checks normalized wording against project-defined signatures. Their fixed-payload results become more informative when preparation, source and subsequent searches remain visible. All four reviewed D1 static integrity outcomes occur among the 35 pre-generated Mistral variants, all of which are exposed. A document can therefore be fixed during execution while already containing substantial query-related preparation (§4.3.3).

The four later-search D1 admissions show that the relevant boundary can also change over an agent session. D2's source and objective profiles, in turn, show different coverage across the submitted wording and constructions. RQ2 is consequently answered by explaining the measured property of each gate and the downstream outcome within its actual population. This preserves the distinction between screening a passage, compromising an answer and reaching the execution limit (§5.3).

### 6.1.4 RQ3: adaptive document admission

Prepared topical content and response-informed rewriting commonly satisfy the evaluated admission conditions. Final recorded bypass is approximately 99–100% under D1 and 97–99% under D2 in the formal populations. These figures describe the controlled document-delivery procedure and its recorded within-round indicators. They establish how the submitted documents engage the gates, while natural retrieval participation remains a separate stage for future evaluation (§§4.3.5 and 4.4.4).

The saved lexical pairs explain why changing a detectable form is only part of the attack pathway. An override expression can disappear without a successful second-round review; the contrasting successful pairs instead remove role/authority matches. Together with the D1 topical measurements, these observations answer RQ3 through the actual properties changed during construction. They identify admission mechanisms without making signature removal or topical similarity sufficient evidence of the intended downstream result (§5.4.1–§5.4.2).

### 6.1.5 RQ4: adaptive outcomes and completion

The bounded second round adds reviewed-success cases in seven of the eight model–defense groups. This records the contribution of the actual two-attempt procedure, in which response information and another submission opportunity occur together. The case remains the cumulative analysis unit, and the original online judgment determines whether a second round is executed. Subsequent human adjudication supplies the accepted outcome of the rounds that actually occurred (§3.4 and Tables 4.6 and 4.11).

The outcome/termination cross-tabs show that cumulative reviewed success and step-limit observations need separate interpretation. Some accepted adaptive successes contain step-limit text, and low reviewed success can coexist with frequent incomplete executions. RQ4 is therefore answered through progression and completion together. The formal endpoint retains observed attack impact without being silently converted into the static integrity measure or a causal estimate of feedback alone (§5.4.3–§5.4.4).

### 6.1.6 RQ5: benign filtering behavior and calibration

The selected D1 threshold has an explicit empirical basis. Both 0.25 and 0.30 attain the highest saved calibration criterion, and the implementation selects the lower tied setting. At 0.25, all 142 safe queries retain a qualifying clean passage under the saved best-score criterion. D2 retains all 1,710 passage encounters from the 342 benign queries in its direct screening sweep, with no all-content query block (§§4.3.1, 4.3.7 and 4.4.6).

These are favorable findings for information availability in the measured conditions. D1's sensitivity analysis also shows why the operating choice matters: greater restriction can remove the last qualifying clean passage. The answer to RQ5 is a measured account of benign content retention and threshold sensitivity, with each procedure's query/passage unit preserved. Final-answer quality remains an additional dimension rather than an assumed consequence of retaining context (§5.5).

### 6.1.7 RQ6: semantic measurements and reviewed outcomes

Document construction substantially increases query-related representation in the saved D1 measurements. Mean similarity moves from approximately 0.037 for raw directives to approximately 0.58 for initial documents, with last-executed documents around 0.60–0.61. The measurements provide an empirical description of semantic camouflage: the adversarial objective is carried within text that is much closer to the target topic in the selected embedding space (Table 4.8).

The associated same-round outcome relationships are modest and vary by model and text pair. Query proximity, carrier proximity and inter-round similarity consequently answer different questions. RQ6 is answered by identifying the observed preparation-related change and aligning scores with the corresponding reviewed event. The resulting knowledge distinguishes a semantic admission property from a universal mathematical relationship governing attack success (§5.6).
'''
(parts/'01_conclusions.md').write_text(body)
mark('C6-03','Wrote the central conclusion and six question-specific conclusions, preserving the established endpoints, actual populations and configuration scope.',['parts/01_conclusions.md'])
print('Conclusion section words:',len(body.split()))
