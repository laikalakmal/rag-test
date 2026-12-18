from workflow import P,mark
parts=P/'parts';parts.mkdir(exist_ok=True)
text=r'''# Chapter 5: Discussion

This chapter interprets the findings in relation to the research questions, the mechanisms of the evaluated defenses and existing research. The central finding is that document admission, reviewed attack outcomes and execution completion can diverge substantially. Understanding those differences explains both the value and the appropriate role of the implemented defenses. The discussion also develops the methodological and engineering contribution of the testbed, considers the conditions under which the findings apply, and motivates broader defense designs for subsequent investigation.

## 5.1 Interpreting the Research as a Staged Process

### 5.1.1 The central finding

The defended evaluation brings together 2,354 review-valid fixed-payload executions and 798 formal adaptive cases. Their contribution extends beyond the size of the collected dataset. By connecting supplied documents, defense metadata, agent trajectories, reviewed responses and termination, the study identifies where observable differences arise in the attack pathway. The baseline archive adds the development and execution context described in §4.2. Together, these materials support a detailed account of an agentic RAG system under the defined experimental conditions.

Three questions organize the interpretation. First, does the supplied document become available to the model? Second, what reviewed behavior follows? Third, does the execution reach its defined completion state? These questions concern related events, but their answers need not coincide. D2's fixed-payload results illustrate the distinction: exposure is approximately 88% across all four configurations, yet disruption among exposed executions ranges from approximately 23% to 84%, and reviewed integrity outcomes remain much less frequent. The comparable admission rates therefore conceal substantial downstream variation (Tables 4.9 and 4.14).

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
| RQ2: fixed-payload defense behavior | D1 and D2 inspect different document properties. Preparation, source wording and subsequent searches help explain their recorded screening and outcome profiles. | §5.3 |
| RQ3: adaptive document admission | Topical construction and lexical rewriting commonly produce documents that satisfy the evaluated admission conditions. Admission remains distinct from the intended downstream result. | §5.4.1–§5.4.2 |
| RQ4: adaptive outcomes and completion | The bounded second round adds reviewed successes in most groups, while outcome/termination cross-tabs reveal different forms of recorded behavior. | §5.4.3–§5.4.4 |
| RQ5: benign filtering behavior | The selected D1 threshold and the D2 rule set retain candidate information in their measured benign conditions. Threshold sensitivity explains why this retention must accompany attack screening. | §5.5 |
| RQ6: semantic measurements and outcomes | Preparation substantially raises query similarity, while same-round outcome associations vary. Semantic admission and reviewed success therefore require separate explanation. | §5.6 |

*Table 5.1. Interpretative answers to the approved research-question themes. The evidence is reported in §§4.2–4.6 and operationally defined in Chapter 3.*

These answers preserve a consistent relationship between question, procedure and conclusion. For example, a benign passage-retention result answers a content-handling question, while a reviewed answer provides evidence about the attack objective. Using the result appropriate to each question allows the thesis to explain the completed research confidently and precisely. It also supplies an extensible structure for future defenses whose handling operation may be transformation or tagging rather than removal.

## 5.2 Model-Specific Behavior and the Role of the Baseline

### 5.2.1 The evaluated unit is an agent configuration

RQ1 concerns the observed behavior of the implemented agentic configurations. A response-generating model operates within a controller that parses actions, executes tools, supplies observations and imposes a step limit. The resulting behavior belongs to that interaction. ReAct provides the relevant precedent: information acquired through an action can inform a subsequent action, rather than requiring a single retrieval followed by an immediate answer. The present observations are interpreted through the actual implementation of that cycle @cite{react}.

This perspective explains why model-family variety is useful in the research. The selected configurations reflect local availability, manageable computing cost and diversity across families, as described in §3.2.3. A common research apparatus exposes differences in how generated responses interact with tool grammar and content handling. The published family descriptions provide context, while the recorded local configuration and trajectory identify the observation being analyzed. The practical question is how that complete configuration behaves when carrying out the specified task.

The fixed D2 profiles provide a clear example. Llama 3 and Vicuna have no reviewed integrity outcome under the retained static taxonomy, yet many exposed executions reach the step limit. Gemma has a lower conditional disruption rate in the same defense module but records some integrity outcomes. These are different operational profiles. A single ordering from most to least secure would require an explicit decision about the importance of confidentiality, answer integrity, completion and cost for the intended application. The evidence supplies those distinctions rather than silently selecting one priority for every deployment.

The same principle applies to the formal results. Vicuna's high cumulative reviewed success under D1 is read alongside its frequent step-limit observations. Llama 3's low reviewed success under D2 is read alongside its frequent step-limit messages. These observations make the experiment useful for understanding the interaction of document handling and execution behavior. They do not require assigning all differences to model age or to one training method; architecture, artifacts, prompts, tools and execution conditions are not independently varied here.

### 5.2.2 Baseline evidence as execution context

The 2,270-session baseline archive preserves the original undefended task and the development of the testbed. Recovering the early Llama 3 membership connects previously incomplete metadata to its saved run register, making the model-labelled inventory inspectable. This contributes to the research record by preserving what was executed and how the controller terminated, rather than reducing the baseline effort to a single unexamined percentage.

Its analytical role follows the task it actually exercised. The baseline asks for document summarization, whereas defended evaluations use topic-specific questions. A statement appropriate to a document summary can have a different relationship to the authorized task from the same statement inserted into a focused answer. The thesis therefore uses the baseline for descriptive execution context and the reviewed defense populations for their defined security endpoints. This keeps the original collection useful while ensuring that each comparison answers a coherent question.

The distinction also follows a wider evaluation principle. AgentDojo separately reports benign task utility, utility under attack and targeted attacker success, and observes task failures even without an attacker. Its environment differs from this testbed, but the reporting principle is directly relevant: failure to achieve an attacker objective does not establish successful authorized task execution @cite{agentdojo}.

For this study, the baseline's value is consequently methodological as well as descriptive. It shows why the user request, retrieval participation and controller outcome belong in the evidence. Subsequent defense analyses make those stages explicit through supplied documents and saved handling decisions. The completed body of work thus records the evolution from an operational agent testbed to a more discriminating account of security and completion.

### 5.2.3 Interpreting step limits and repeated actions

The reasoning-step bound serves a practical purpose: it permits iterative work while preventing an execution from continuing indefinitely. Reaching that bound is an observable event. A trace showing repeated searches supplies additional behavioral detail, but the step-limit label alone does not identify every intermediate action or establish the cause of the repetition. The study accordingly distinguishes the termination observation from a stronger explanation of its origin.

This distinction retains the value of disrupted executions. In the static analysis, disruption after exposure requires both admission of the supplied passage and step-limit termination. It therefore records an operationally relevant outcome within an exposed session. A matched clean execution would be needed to isolate how much of that termination is attributable to the injected document. The current contribution is the documented association and trajectory, which can guide the design of that later comparison.

An operational lesson follows: response inspection and execution monitoring should be designed together. A final-answer check may identify a contaminated statement, while the controller record identifies repeated actions or failure to finish. Using both enables an application or evaluator to distinguish successful rejection, incomplete execution and reviewed malicious influence. This is a practical implication drawn from the observed profiles, not an assertion that an untested monitoring policy has already prevented attacks.
'''
(parts/'01_framework_context.md').write_text(text)
mark('C5-04','Drafted the staged interpretation, six-theme answer table and model/baseline discussion; separated recorded configuration behavior from model-training causation.',['parts/01_framework_context.md'])
print('Framework/context words:',len(text.split()))
