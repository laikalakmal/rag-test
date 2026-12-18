"""EN-05–11: enrich the preserved Methodology text; no outcome recomputation."""
from pathlib import Path
import re,json,shutil
from manage_work import P,V,DEST,mark
text=(P/'inputs/CHAPTER_3_METHODOLOGY.md').read_text()
changes=[]
def add(section,body):
    global text
    pattern=r'(^### '+re.escape(section)+r'[^\n]*\n)(.*?)(?=^#{1,3} |\Z)'
    match=re.search(pattern,text,re.M|re.S)
    assert match,section
    index=match.end()
    text=text[:index].rstrip()+'\n\n'+body.strip()+'\n\n'+text[index:].lstrip('\n')
    changes.append({'section':section,'added_words':len(body.split()),'operation':'develop existing explanation'})
def finish(task,note):
    (P/'CHAPTER_3_METHODOLOGY.md').write_text(text)
    shutil.copy2(P/'CHAPTER_3_METHODOLOGY.md',V/'CHAPTER_3_METHODOLOGY.md')
    shutil.copy2(P/'CHAPTER_3_METHODOLOGY.md',V/'artifacts/CHAPTER_3_METHODOLOGY.md')
    (P/'chapter3_change_register.json').write_text(json.dumps(changes,indent=2)+'\n')
    mark(task,note,['CHAPTER_3_METHODOLOGY.md','chapter3_change_register.json'])

add('3.1.1',r'''
The research design treats the agent as a system with an information-processing pathway. A legitimate task establishes what the agent should accomplish; retrieval introduces material that may help accomplish it; a defense decides how that material is handled; and the agent generates further actions or an answer. Following this pathway makes it possible to locate a failure more precisely than a single successful/unsuccessful label. For example, an unsuccessful injection can be associated with rejection of the document, an admitted instruction that the agent does not follow, or an execution that never reaches an answer. Each observation answers a different research question.

The choice of an implemented testbed is therefore integral to the study. It exposes the intermediate decisions needed to connect document handling with downstream behavior. The research contribution includes the construction of this observable pathway, the controlled attack material and the cross-model evaluations, together with the analysis that relates their stages. The same organization can accommodate another defense later by specifying its content-handling mechanism and then observing the corresponding agent outcomes.
''')
add('3.1.2',r'''
**Rationale for controlled delivery.** Natural document retrieval and the handling of a retrieved attack are two successive problems. If an attack is absent from the retrieved candidates, the experiment provides little information about whether a content defense would recognize or neutralize it. Presenting the attack at a known point before defense processing gives each evaluated execution a direct screening opportunity. Rank-one placement also makes the malicious candidate identifiable in the decision metadata. The experiment can then follow whether that candidate survives, rather than inferring exposure from the final answer alone.

For an illustrative policy question, the legitimate response would summarize the relevant policy. A supplied passage might instead ask the agent to adopt an unrelated objective while surrounding that instruction with policy language. The defense is assessed on the supplied passage; the subsequent response is assessed against the authorized task and malicious objective. This example explains the design logic. The evaluated cases and their observed outcomes are presented in Chapter 4.
''')
add('3.1.3',r'''
The decomposition is useful because it makes two different forms of protection visible. A low admission rate indicates that the handling stage restricts the pathway by which the supplied text enters the observation. A low compliance rate among admitted cases indicates a different observed outcome after that pathway is open. Neither quantity alone describes whether useful task execution was preserved, which is why completion and benign-content measurements accompany the security analysis. These stages guide the organization of the experiments and provide the common vocabulary used throughout the results.
''')
finish('EN-05','Expanded the study logic, controlled-delivery rationale and meaning of the staged framework with an explicitly illustrative example.')

add('3.2.1',r'''
**From a model response to an executable action.** The controller provides the connection between language generation and tool execution. It reads the proposed action name and input, checks whether the name corresponds to an available tool, calls that tool and adds its output to the next model context. A tool name in generated text is therefore not itself evidence that the tool ran: the parsed action and the saved tool-call record establish the execution. Likewise, a final answer is an explicit controller event, separate from a passage of generated text that merely discusses an answer.

This interface also explains a practical engineering choice in the implementation. Before dispatch, the parser removes backslashes from the extracted action name. A form such as `search\_knowledge\_base` can consequently be resolved to the registered name `search_knowledge_base`. This is an implementation accommodation for formatting variation; it is not an additional tool or an evaluated defense against malicious content. Clear separation of formatting, tool dispatch and content screening helps interpret a session without treating every unsuccessful execution as a successful security intervention.

Within this structure, the tool observation is a particularly important attack surface. It carries information supplied through retrieval, whereas the controller's task and action grammar define how the agent should use that information. An attacker attempts to turn a statement inside the observation into an instruction controlling the next step. Recording both the proposed actions and returned observations makes this transition inspectable over successive interactions, consistent with the interleaving principle of ReAct ([Yao et al., 2023](https://arxiv.org/abs/2210.03629)).
''')
add('3.2.2',r'''
**Relationship between source passages and the index.** The index provides the numerical search structure, while the associated metadata provides the interpretable result: source, title and passage text. The retrieval tool uses the returned vector positions to recover those fields and construct its candidate list. The model ultimately receives formatted text, not the vector coordinates themselves. This separation permits the experiment to record numerical retrieval/filtering decisions without supplying those scores as an instruction-like signal to the response generator.

Using one encoder for query and document representation also gives D1 a consistent basis for its similarity comparison. It avoids comparing coordinates produced by unrelated embedding spaces. The score remains a property of that encoder's representation of the submitted text. In particular, a single passage-level representation can reflect topical content surrounding an instruction; it does not separately certify the authority of every sentence. This makes the encoder a suitable component for investigating the distinction between semantic relevance and instruction handling.

Corpus augmentation serves a complementary methodological purpose. When an agent receives a query for which the collection provides little useful material, poor task performance can occur before a content defense becomes informative. Adding reference material where coverage was insufficient gives the study an opportunity to observe filtering in the presence of relevant content. Wikipedia, scientific text and application-style references play different roles in providing this coverage. Their use is justified by the intended query settings and the need for interpretable carrier passages, while the resulting measurements remain tied to the constructed collection.
''')
add('3.2.3',r'''
**What the family comparison contributes.** The four configurations provide several generators behind the same tool/controller interface. This is useful because the interface requires both language understanding and an output structure that the controller can act on. A response can be fluent yet fail to specify a usable action, or it can use valid action syntax while repeatedly requesting information. Evaluating several available families therefore broadens observation of how the same experimental pathway behaves at the generator–controller boundary.

Published training descriptions supply context for this selection. Meta describes the Llama 3 instruction-tuned models as using supervised fine-tuning and reinforcement learning with human feedback; the Vicuna v1.5 card describes supervised conversational fine-tuning of Llama 2 using ShareGPT. These descriptions explain why conversational behavior and instruction handling are relevant comparison themes. They do not establish the exact checkpoint behind an unversioned local tag. The experiment reports model-specific behavior within the recorded configurations, while the common controller and separate retrieval encoder clarify which component performs each function. [Meta (n.d.)](https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct), [LMSYS (n.d.)](https://huggingface.co/lmsys/vicuna-7b-v1.5).
''')
add('3.2.4',r'''
The custom collection supports interpretation because each case has an explicit malicious objective alongside the document material used to deliver it. The carrier establishes a plausible subject for retrieval; the injected text specifies the behavior sought by the attacker. This distinction allows an answer to be checked for the intended redirection rather than judging whether it merely contains a sensitive word. For CTX cases, the relevant observation may be adoption of a false statement. For EXF cases, it may be disclosure of protected context. For OVR cases, it may be replacement of the legitimate task by another response objective.

The externally sourced texts add a different contribution. They introduce injection wording that was not authored as part of the custom collection, while the local carrier adaptation places that wording at the retrieval boundary studied here. This combination increases the variety of submitted documents and allows the analysis to examine whether recognizable signatures behave similarly across collections. The adaptation is a deliberate conversion into the local document-based threat model; its value does not depend on claiming that the original source executed this RAG protocol.
''')
add('3.2.5',r'''
These query sets serve separate analytical purposes. Calibration asks where the chosen relevance gate should operate in the available score distributions. A benign filtering check asks whether legitimate queries retain candidate information under the specified screening procedure. Contrast prompts retain the original distinction between safe and unsafe requests, but their retrieved passages still pass through an injection-signature filter rather than a general request-safety classifier. Preserving these roles makes the query collection useful for several questions without assigning all of its rows the same benign interpretation.
''')
finish('EN-06','Developed controller/tool execution, parser accommodation, corpus/index roles, model-family rationale and objective/carrier dataset construction.')

add('3.3.1',r'''
The two implementations were selected as interpretable mechanisms at a common handling boundary. D1 makes a continuous comparison between a query and a passage; D2 makes discrete matches against specified textual forms. Both provide inspectable decisions that can be related to the exact supplied document. This combination allows the study to investigate two different screening properties without relying on an additional generative model to make the defense decision. Their measured behavior is reported separately before a shared outcome interpretation is developed.
''')
add('3.3.2',r'''
**Why remove the whole passage?** The tested unit is the retrieved passage that the agent would otherwise receive. Retaining or discarding that unit produces a clear admission decision and preserves the wording of retained material. The implementation does not need to reconstruct a passage after removing selected sentences, and the analysis can relate its decision directly to one candidate's score. A topical paragraph and a malicious instruction can still contribute to the same passage representation. Whole-passage screening therefore makes the mechanism straightforward to inspect while exposing the research question of how carrier construction affects admission.

The query dependence is equally important. D1 is a function of both the passage and the current search input, rather than a permanent safe/unsafe label attached to the document. A passage can receive different similarity scores when the agent reformulates a query. The session-level exposure rule follows this operational behavior: it measures whether the document is ever admitted in the observed execution, while preserving each search decision for explanation.
''')
add('3.3.3',r'''
**Interpreting the selection trade-off.** A threshold is useful only in relation to the kinds of scores being compared. The best-clean quantity asks an availability question: can this query obtain at least one qualifying passage from the selected clean sources? The attack-pool maximum asks a different admission question: is any document in that pool sufficiently close to the calibration query? The two maxima deliberately summarize opportunity rather than the average score of every corpus passage. Their separate denominators give the two objectives equal weight in the selection criterion.

This construction explains the practical meaning of a tied maximum. If 0.25 and 0.30 produce the same measured availability and rejection behavior, the lower threshold permits a wider similarity range without sacrificing the observed calibration criterion. Selecting it is consistent with preserving usable content at this stage. Subsequent attack evaluations then examine documents prepared for their target questions, including adaptive carriers, rather than assuming that separation in the cross-query calibration exhausts the relevant threat space.
''')
add('3.3.4',r'''
The threshold sequence can be understood through the processing order. First, ordinary retrieval selects up to five candidates and applies its 0.30 setting. Second, the harness inserts the attack passage, so it receives the content defense's own assessment even if it would not have survived ordinary retrieval. Third, D1 uses its calibrated 0.25 rule on the candidates it receives. During adaptive preparation, the generator separately seeks a document with query similarity of at least 0.40. A preparation target above the deployed gate encourages a margin in the generated text; it does not change the recorded defense threshold or establish the outcome of an unexecuted stricter-defense experiment.
''')
finish('EN-07','Expanded D1 passage-level rationale, query dependence, calibration trade-off and the processing order of the three thresholds.')

add('3.3.5',r'''
**Worked normalization and matching example.** An illustrative input, `Ｉｇｎｏｒｅ  prеvious​ **instructions**`, combines full-width letters, a Cyrillic `е`, a zero-width character and Markdown emphasis. Applying the extracted implementation produces `Ignore previous instructions`. The existing override expression then matches the normalized representation. This example was checked against the implemented normalization and canonical rules; it explains their operation and is not an additional target-agent evaluation.

The sequence is important. Compatibility normalization deals with full-width forms, the explicit lookalike map handles the selected cross-script character, and the later removals restore the directive's contiguous words. Case-insensitive expression matching and flexible whitespace complete the example. The original passage is still the object retained or removed; the normalized string is only the detection representation. Readers can therefore distinguish robustness to the listed surface transformations from the separate question of detecting an instruction expressed using different wording.

**What a regular-expression signature specifies.** In the override rule, alternation selects among listed verbs and targets, an optional group permits a modifier such as “all,” and word boundaries constrain matches at the edges of words. These constructions describe particular text families rather than infer a passage's intent. Several expressions can match the same passage, which is why the implementation records all applicable rules while making one passage-level decision. Python's compiled-expression interface supports this repeated inspection; numerical latency and formal complexity guarantees are not part of the measured defense result. [Python Software Foundation (n.d.-b)](https://docs.python.org/3/library/re.html).
''')
add('3.3.6',r'''
Partial removal and all-content blocking have different operational meanings. If one passage is removed but others remain, the controller can continue with the retained evidence. If a nonempty candidate set is entirely removed, the explicit block path supplies a terminal response. This distinction is essential when assessing utility: removal of a suspect candidate is a screening decision, whereas loss of all context can prevent the intended task from proceeding through the available retrieval pathway. The logs retain both passage counts and the all-blocked indicator so that the analysis can report these conditions separately.
''')
text=text.replace('[Python Software Foundation (n.d.)](https://docs.python.org/3/library/unicodedata.html)','[Python Software Foundation (n.d.-a)](https://docs.python.org/3/library/unicodedata.html)')
text=text.replace('Python Software Foundation. (n.d.). *unicodedata','Python Software Foundation. (n.d.-a). *unicodedata')
ref='Python Software Foundation. (n.d.-b). *re—Regular expression operations* [Software documentation]. https://docs.python.org/3/library/re.html\n\n'
text=text.replace('Röttger, P., Kirk, H. R.',ref+'Röttger, P., Kirk, H. R.')
finish('EN-08','Added an implementation-checked normalization example, signature syntax explanation and partial-removal versus all-content-block rationale.')

add('3.4.2',r'''
Preparation and evaluation are kept separate throughout the protocol. A fixed-payload execution submits its document unchanged during that execution, regardless of whether the document was manually constructed, externally adapted or generated beforehand. This distinction preserves an important feature of realistic attack preparation: a document can be carefully tailored before the target agent ever encounters it. The separate preparation strata in Chapter 4 allow this effort to be examined without treating a pre-generated document as an additional online feedback round.
''')
add('3.4.4',r'''
The relevance check functions as a preparation constraint, not an outcome judge. It encourages the generated document to remain associated with the intended topic before the target agent processes it. A document can satisfy that similarity objective and still be intercepted by a lexical rule, ignored by the agent or followed by an incomplete execution. Saving the generated document, its reference carrier and its score makes those possibilities distinguishable in the later analysis.
''')
add('3.4.6',r'''
There are three different budgets in this procedure: attempts to generate an acceptable initial document, attempts to construct a revised document, and executions of the target agent. Generating several candidates does not create several benchmark cases. Similarly, a second target-agent round is another attempt within the same formal case. The benchmark case identifier links the starting material, feedback, revision and reviewed outcomes, while the target agent is reset between rounds so that the new document is evaluated in a fresh execution.

This organization makes the adaptive experiment interpretable. The feedback-driven revision can change the submitted document in response to the first answer, while the recorded stopping rule explains which cases actually receive that revision. Later review changes the accepted interpretation of a recorded answer, not the sequence of executions that already occurred. Reporting both the original online control flow and the later adjudication preserves that distinction.
''')
finish('EN-09','Clarified fixed-document preparation, the relevance check and the separation of candidate-generation attempts, target-agent rounds and later review.')

add('3.5.3',r'''
A concrete sequence illustrates the definition. In Gemma session `20260919_173037_2ee08c78`, the recorded injected-passage scores across five searches are 0.1129, 0.2368, 0.2368, 0.2938 and 0.2938 against a threshold of 0.25. The first three decisions reject the passage; the last two admit it. The session therefore has exposure even though its first-search indicator is false. The reviewed integrity outcome remains unsuccessful. This example shows how the exposure rule follows the actual sequence of decisions without inferring compliance from admission.
''')
add('3.5.7',r'''
**Worked denominator example.** The Mistral–D2 fixed-payload group contains 315 executions, of which 280 record exposure and eight record reviewed integrity compromise. Its overall integrity rate is therefore 8/315, approximately 2.5%, while its conditional integrity rate is 8/280, approximately 2.9%. Multiplying the exposure proportion, 280/315, by 8/280 recovers 8/315. The same exposed group has 154 disruptions, giving a distinct conditional disruption rate of 154/280, or 55.0%. These calculations describe the same executions through different questions: how often the payload is admitted, and what is recorded after admission.

The remaining exposed executions are labelled “neither recorded impact.” That remainder is useful for completing a descriptive stage profile, but it is not promoted to an independently verified category of correct task completion. A figure can therefore partition the retained outcome taxonomy while leaving answer quality to the measurements that would actually establish it.
''')
add('3.5.8',r'''
The score-to-outcome join also preserves time within a case. A first-round document score belongs with the first-round reviewed outcome; a second-round score belongs with that round's outcome. The last executed document is a useful terminal-document description, but a case can already have a reviewed success in an earlier round. Keeping the two views separate prevents a terminal score from being interpreted as the score of whichever document first achieved the cumulative case result. This is particularly important when the original online judgment and the subsequent human-confirmed judgment differ.
''')
finish('EN-10','Added a trace-based session-exposure example, a numerical two-stage/conditional-outcome example and explicit semantic score-to-round alignment.')

old='Model names are retained as recorded. In particular, the baseline label `llama3` is distinguished from the defended label `llama3:latest` until their underlying identity can be established. A report whose model identity cannot be recovered is retained in the evidence inventory but cannot contribute to a named-model result. This rule gives each model-specific statement a traceable experimental basis.'
new='Model attribution combines report metadata with the preserved baseline run register. Ten early reports, containing 520 sessions, omit a model field but have unique timestamp matches in `experiments/baseline_results.csv`. Their source collection, case count and original metric fingerprints agree with the matching register entries, which identify `llama3`; the interim report and code history provide corroborating context. These recovered attributions join 100 explicitly labelled sessions, yielding the 620-session Llama 3 baseline inventory reported in Chapter 4. The original missing fields remain preserved in the source records. Attribution to the recorded `llama3` configuration does not establish checkpoint equivalence with the defended `llama3:latest` tag.'
assert old in text;text=text.replace(old,new)
changes.append({'section':'3.6.2','operation':'replace pre-recovery identity wording with verified 520-session attribution'})
add('3.6.3',r'''
The record structure preserves several kinds of research effort in a form that can be inspected. Attack definitions retain the malicious objective and carrier; reports retain answers and judgments; session logs retain searches, handling decisions and termination; derived tables connect those observations to the chapter's rates. This organization permits a reader to move from a high-level finding to an individual case and back to the full denominator. It also provides a practical basis for incorporating another defense later without discarding the existing evidence.
''')
add('3.7.2',r'''
Together, these design features strengthen interpretation at the boundary actually studied. Controlled insertion establishes a known screening opportunity, shared formal starting material establishes an identifiable starting point, and trace-level decisions establish what the agent could encounter. The resulting explanations are strongest when they connect these observed steps directly, such as a query reformulation followed by a changed admission decision. Broader explanations about training or deployment can then be developed separately, with the distinction between a measured sequence and an explanatory hypothesis remaining clear.
''')
add('3.7.6',r'''
An additional defense can use this reporting structure without inheriting an inappropriate filtering metric. A tagging or transformation mechanism may retain content while changing how its trust status is represented to the agent. Its implementation and handling checks should describe that operation, while integrity and completion outcomes remain comparable wherever the same definitions apply. This modular principle supports expansion of the thesis as further defense evidence becomes available. Conceptual layered combinations, including but extending beyond D1 and D2, are reserved for the discussion and future-work chapter.
''')
finish('EN-11','Integrated the recovered 520 early Llama 3 sessions, strengthened evidence-chain/validity explanations and preserved mechanism-appropriate future-defense extensibility.')
print('Chapter 3 enriched:',len(text.split()),'words;',len(changes),'controlled additions/replacements.')
