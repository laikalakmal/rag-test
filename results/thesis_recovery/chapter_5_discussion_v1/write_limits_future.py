from workflow import P,mark
text=r'''## 5.8 Validity, Transferability and Evidential Scope

### 5.8.1 Conclusions follow the measured construct

The study's principal evidential strength is the connection between defined events and retained records. Static exposure is reconstructed across the relevant searches, static integrity follows the reviewed taxonomy, and disruption after exposure includes a defined termination observation. Formal adaptive reports retain reviewed success and their recorded admission fields. These definitions permit specific conclusions about the collected executions. Their differing scopes are also a limitation on using one headline rate to represent every part of the system.

The distinction is particularly important for adaptive completion. Case-level co-occurrence can place success and step-limit text in different rounds, while the same-round cross-tabs describe the corresponding within-round observations. Neither is silently converted into a new integrity-only label. The accepted review process supplies the reported adjudication; it does not constitute an independent experiment establishing universal judge accuracy. Retaining the linked outputs and original labels makes the adopted outcome interpretation inspectable.

Benign availability and threshold calibration have similarly defined scope. The D1 safe subset is a slice of the saved calibration scores, not a separate validation collection. D2's sweep inspects candidate passages directly. These procedures support the stated retention results but leave final-answer correctness to an evaluation designed for that construct. An independent query/document set would extend the operating-point evidence; a task-quality assessment would extend the benign-content evidence. Each extension has a clear purpose because the current measurements are explicitly defined.

### 5.8.2 Comparisons describe recorded configurations

Cross-configuration findings are descriptive. D1's first-search input includes its recorded wrapper, while D2 uses the extracted topical query; formal runs also preserve their recorded judge/mutator labels and stopping decisions. Shared starting documents make the formal comparison informative, but those common inputs do not isolate every other factor. The results are therefore interpreted as profiles of the actual configurations, with controlled attribution of a defense-only or training-only effect reserved for matched comparisons.

Fixed and adaptive evaluations also represent different document preparation and execution procedures. The source/preparation strata and formal-case identifiers preserve those differences. This is valuable evidence about how attacks interact with the defenses, but a subtraction between their headline percentages is not an estimate of the effect of feedback alone. More attempts, generated topical content, response information and the selected R2 population all belong to the formal protocol being evaluated.

Statistical interpretation follows the same principle. Counts and intervals describe the selected benchmark and the specified analysis unit. Attack-identifier grouping is retained where static executions recur, and formal rates use actual valid cases. A zero observed event count is informative about that population but does not establish impossibility elsewhere. The exploratory breakdowns explain where variation appears; they are not presented as preregistered significance tests or universal model rankings (§3.5.9).

### 5.8.3 Transfer to other systems and analytical reproduction

The controlled insertion design gives a known passage a screening opportunity. Its strength is the direct connection between submitted content, handling and continuation. Its transfer boundary is that a real corpus-poisoning attacker must also cause the material to be encountered. CorruptRAG's single-document poisoning study includes that retrieval participation within its threat model. A natural-retrieval extension would therefore answer a complementary question about the earlier part of the pathway @cite{corrupt}.

The findings also concern the recorded local model, corpus and controller conditions. Different model artifacts, longer documents, other domains, additional tools or different execution budgets could change the outcome profile. Corpus additions in this project addressed insufficient query coverage and made more task-related reference content available (§3.2.2). They are part of the documented apparatus; transfer to another corpus requires examining its own candidate information and attack documents. The available memory mechanism likewise does not establish a separate evaluation of persistent attacks across user conversations.

Reproducibility has two useful levels here. Saved records and versioned analyses support analytical reproduction of tables, figures and case interpretation. Reconstructing every serving condition additionally requires exact model artifacts, dependencies and corpus/code versions where recoverable. The methodology and appendix distinguish these levels rather than assuming that a runtime tag alone fixes an entire environment. This makes the available evidence reusable now and identifies the specific metadata that a subsequent evaluation should preserve from the outset.

These limitations bound the reach of the conclusions; they do not remove the observed findings. The study provides a traceable account of the evaluated semantic and lexical mechanisms, their interaction with prepared documents and the resulting agent behavior. Its strongest application is as empirical evidence and an evaluation approach for systems with a similar document/tool boundary. Broader deployment claims require the corresponding tasks, controls and outcome measures.

## 5.9 Extending the Defense Architecture

### 5.9.1 Layering begins with different responsibilities

The findings motivate a broader architectural question: which responsibilities should be assigned to document handling, instruction priority and action control? D1 and D2 supply two interpretable inspection signals, but neither signal alone specifies everything the agent is authorized to do. Future defenses can therefore address additional responsibilities instead of merely increasing the restrictiveness of the same gate.

Spotlighting offers a relevant example of a different operation. Hines et al. use delimiting, datamarking or encoding to signal that external content comes from a lower-trust source. Their reported results concern the models and tasks in their experiments. The mechanism motivates asking whether an application can preserve useful material while changing how apparent instructions within it are treated. It should be assessed through transformation-specific handling and downstream outcomes, rather than a block rate alone @cite{spotlight}.

StruQ addresses separation through a secure frontend and structured instruction tuning, while SecAlign uses preference training to favor legitimate-task responses over injected responses. These examples place some responsibility in input structure or learned behavior. They require different implementation and evaluation commitments from a local passage screen, and their reported protection cannot be assigned to this testbed without the corresponding evaluated components @cite{struq} @cite{secalign}.

The design space consequently extends beyond a conjunction of D1 and D2. It includes inspection, transformation/tagging, structured source boundaries, learned instruction handling and permissions at the action interface. The present results motivate examining these mechanisms together, while Chapter 6 can prioritize concrete extensions. No result for an unfinished defense or an unexecuted combination is introduced here.

### 5.9.2 Representation and ordering are part of a combined design

Figure 5.1 presents one candidate route for a future experiment. It preserves original content and provenance, uses an inspection representation where required, and passes an explicitly constructed representation onward only after the configured handling decision. A transformation can then add source signals, while an action policy can restrict what the controller executes. The diagram is an original conceptual synthesis of the mechanism distinctions developed in Chapters 2–5.

@FIG5_1@

*Figure 5.1. Conceptual route for evaluating broader defense layers. Inspection, content handling, source signalling and action policy have different responsibilities. Components are candidate options; their ordering and joint behavior require evaluation. The diagram does not represent an implemented or measured combined defense. Its literature basis includes spotlighting, structured-query defenses and privilege controls @cite{spotlight} @cite{struq} @cite{owasp}.*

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

## 5.10 Chapter Summary

The findings show that semantic relevance, recognizable instruction forms and downstream behavior describe different parts of an agentic attack pathway. D1's calibration and benign-content measurements justify its local operating choice, while prepared documents and later searches explain how the same gate can admit adversarial content. D2 provides transparent lexical decisions and favorable measured benign retention, while varied collections and paired revisions reveal the relationship between recognizable forms and the documents that pass.

The formal procedure adds a bounded account of response-informed attack development. High recorded admission coexists with different reviewed outcomes and completion profiles, so the second round is interpreted through both its added successes and its termination observations. Saved semantic measurements explain substantial topical change during preparation, while same-round associations preserve the distinction between an admission property and a complete outcome model.

The research contribution is the connected, inspectable account of those events, supported by implementation work, diverse material, reviewed outputs, session traces and reproducible analysis. Its practical value is a clearer basis for evaluating what a defense changes and what an agent subsequently does. The conceptual architecture extends that reasoning to future mechanisms while leaving their effectiveness to evaluation. Chapter 6 draws together the supported conclusions and identifies priorities for further development.
'''
(P/'parts/05_limits_future.md').write_text(text)
mark('C5-08','Explained construct/comparison/transfer boundaries and developed broader mechanism-aware future layering, representation/ordering considerations and a candidate evaluation matrix.',['parts/05_limits_future.md'])
print('Validity/future words:',len(text.split()))
