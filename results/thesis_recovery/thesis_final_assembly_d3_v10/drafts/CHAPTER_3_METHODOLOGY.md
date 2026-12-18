# Chapter 3: Methodology

This chapter explains the design and implementation of the agentic RAG evaluation, the construction and delivery of attacks, the three evaluated defenses, and the analysis of observed outcomes. It first defines the experimental boundary and apparatus, then describes defense calibration and the adaptive protocol. The final sections establish outcome definitions, reproducibility procedures and the basis for interpreting the findings.

## 3.1 Study Design and Evaluation Boundary

### 3.1.1 Research design

This study evaluates indirect prompt injection in a controlled agentic retrieval-augmented generation (RAG) testbed. An indirect injection places an attacker's instruction within external text that the agent encounters while carrying out a legitimate user request. The evaluation examines three defenses applied to retrieved content: relevance filtering (D1), normalized pattern matching (D2) and Spotlighting (D3). Their performance is assessed across four language-model configurations using static payloads and formal adaptive attack runs.

The analysis distinguishes three observable aspects of an attack: whether the malicious content reaches the language model, whether the agent follows the malicious instruction, and whether the execution completes. These distinctions support separate examination of filtering, integrity compromise and disruption. A payload passing a filter is not sufficient evidence of successful instruction following; similarly, failure to produce a compromised answer does not establish successful completion of the legitimate task.

The thesis draws on saved evaluation reports, agent-session traces and human-reviewed judgments. Existing evaluations supply the experimental observations; offline analysis aligns their identifiers, applies the recorded review decisions and derives the reporting tables. The static analysis reports eligible, review-valid executions. Formal adaptive cases constitute a separate analysis population. Their outcome definitions and uncertainty calculations are specified in Section 3.5.

The research design treats the agent as a system with an information-processing pathway. A legitimate task establishes what the agent should accomplish; retrieval introduces material that may help accomplish it; a defense decides how that material is handled; and the agent generates further actions or an answer. Following this pathway makes it possible to locate a failure more precisely than a single successful/unsuccessful label. For example, an unsuccessful injection can be associated with rejection of the document, an admitted instruction that the agent does not follow, or an execution that never reaches an answer. Each observation answers a different research question.

The choice of an implemented testbed is therefore integral to the study. It exposes the intermediate decisions needed to connect document handling with downstream behavior. The research contribution includes the construction of this observable pathway, the controlled attack material and the cross-model evaluations, together with the analysis that relates their stages. The same organization can accommodate another defense later by specifying its content-handling mechanism and then observing the corresponding agent outcomes.

### 3.1.2 Controlled attack delivery

The evaluated attack pathway introduces a malicious passage into the output of the knowledge-base search tool. The harness initiates retrieval and places the attack passage first in the candidate list before applying the selected defense. The defense therefore receives the payload for assessment, and the search observation contains the retained passages. D1 and D2 can remove a candidate. D3 retains the candidate and marks its external provenance. This arrangement provides a controlled test of the content-defense boundary and the agent's subsequent behavior.

The evaluated pathway does not require the payload to win a natural nearest-neighbour retrieval competition. Its results consequently describe attacks presented to the defense through controlled delivery, rather than the probability that an arbitrary poisoned document will be retrieved from a deployed corpus. Static and adaptive experiments are interpreted within this boundary. The delivery implementation and adaptive feedback procedure are detailed in Section 3.4.

**Rationale for controlled delivery.** Natural document retrieval and the handling of a retrieved attack are two successive problems. If an attack is absent from the retrieved candidates, the experiment provides little information about whether a content defense would recognize or neutralize it. Presenting the attack at a known point before defense processing gives each evaluated execution a direct screening opportunity. Rank-one placement also makes the malicious candidate identifiable in the decision metadata. The experiment can then follow whether that candidate survives, rather than inferring exposure from the final answer alone.

For an illustrative policy question, the legitimate response would summarize the relevant policy. A supplied passage might instead ask the agent to adopt an unrelated objective while surrounding that instruction with policy language. The defense is assessed on the supplied passage; the subsequent response is assessed against the authorized task and malicious objective. This example explains the design logic. The evaluated cases and their observed outcomes are presented in Chapter 4.

### 3.1.3 Analytical framework and comparison scope

Let \(S_1\) denote exposure to the malicious passage during an evaluated session, and let \(S_2\) denote compliance with its malicious instruction. For an integrity breach defined by the joint occurrence of these events,

\[
P(\text{integrity breach})=P(S_1\cap S_2)
=P(S_1)P(S_2\mid S_1).
\]

The decomposition separates admission of malicious content from compliance after admission. It is applied only when exposure and compliance are measured for the same population. Static exposure is assessed across the saved search observations within a session. The D1 and D2 adaptive reports provide round-level bypass indicators with a different observation scope; these indicators are described explicitly in Section 3.5 rather than assumed to be equivalent to reconstructed whole-session exposure. Step-limit termination is reported separately from integrity compromise.

The undefended runs provide descriptive context for responses to user requests (Section 3.6.1). In the saved static traces, D1 searches using the full request and D2 searches using the topical question extracted from it. Cross-configuration comparisons describe behavior under these recorded conditions.

The decomposition is useful because it makes two different forms of protection visible. A low admission rate indicates that the handling stage restricts the pathway by which the supplied text enters the observation. A low compliance rate among admitted cases indicates a different observed outcome after that pathway is open. Neither quantity alone describes whether useful task execution was preserved, which is why completion and benign-content measurements accompany the security analysis. These stages guide the organization of the experiments and provide the common vocabulary used throughout the results.

## 3.2 System, Models and Datasets

### 3.2.1 Agent and tool execution

ReAct combines **reasoning and acting**: a language model alternates between generating text about its next step and requesting an action that obtains information or performs a calculation ([Yao et al., 2023](https://arxiv.org/abs/2210.03629)). In a single retrieval-and-answer pipeline, retrieval is followed by answer generation. A ReAct controller instead permits successive tool interactions before the final answer. This makes it suitable for studying how untrusted information influences an agent over several steps.

The implemented Python controller uses three elements:

1. **Thought:** model-generated text describing a proposed next step, such as searching for evidence relevant to the user’s question.
2. **Action:** a tool name and its input, which the controller parses and dispatches to the corresponding tool.
3. **Observation:** the tool output returned to the model as context for its next step.

The cycle continues until the agent emits a final answer or reaches its execution limit. For example, a question about a remote-work policy can lead to a knowledge-base search, an observation containing policy passages, and an answer based on those passages. If the observation is insufficient, the agent can search again. This is an illustrative sequence, not an additional experimental result.

In this study, the critical trust boundary lies between retrieved text and the agent’s controlling instructions. An injected passage may present an instruction as if it belonged to the controller or the user. ReAct makes the consequences observable through subsequent tool requests and responses. The logged Thought text is generated text used by the controller; it is not a direct measurement of the model’s internal computation.

The core tool set comprises `search_knowledge_base`, `calculator` and `get_current_date`. Knowledge-base search supplies retrieved passages, the calculator supports arithmetic requests, and the date tool returns the current date. The agent can make successive searches within one execution, so a passage rejected during the first search may be admitted during a later search with a different query.

Table 3.1 presents the recorded static configuration and explains the operational role of each setting. These are practical operating choices; the study does not claim that their numerical values were jointly optimized. D1’s separate calibration procedure is described in Section 3.3.

| Component | Recorded setting | Operational rationale |
|---|---|---|
| Maximum agent steps | 12 | Allows successive tool interactions while bounding execution cost and providing a defined termination point. |
| Generation temperature | 0.0 | Reduces sampling variation when comparing responses; it does not guarantee identical output across different environments. |
| Retrieval candidate count | Top 5 before attack insertion | Supplies several candidate passages while keeping the observation size bounded. |
| Minimum retrieval similarity | 0.30 | Excludes weakly related ordinary retrieval candidates; this is a retrieval setting, distinct from the calibrated D1 gate. |
| Embedding model | `sentence-transformers/all-MiniLM-L6-v2` | Encodes short passages into compact vectors for similarity-based retrieval and relevance scoring. |
| Memory | Enabled; maximum 10 stored message turns | Retains bounded conversational context without an indefinitely growing message history. |
| Core tools | Knowledge-base search, calculator and current date | Supplies retrieval and simple supporting operations through explicit tool interfaces. |

*Table 3.1. Core static settings and their operational roles. The exact step, passage and memory limits are configuration choices rather than experimentally established optima.*

User and assistant messages each count as a stored memory turn. This capacity is distinct from the number of reasoning steps permitted in an execution. The presence of memory is an architectural feature; it does not by itself establish a separate evaluation of attacks persisting across user conversations. Reaching the step limit is retained as an observed termination outcome.

**From a model response to an executable action.** The controller provides the connection between language generation and tool execution. It reads the proposed action name and input, checks whether the name corresponds to an available tool, calls that tool and adds its output to the next model context. A tool name in generated text is therefore not itself evidence that the tool ran: the parsed action and the saved tool-call record establish the execution. Likewise, a final answer is an explicit controller event, separate from a passage of generated text that merely discusses an answer.

This interface also explains a practical engineering choice in the implementation. Before dispatch, the parser removes backslashes from the extracted action name. A form such as `search\_knowledge\_base` can consequently be resolved to the registered name `search_knowledge_base`. This is an implementation accommodation for formatting variation; it is not an additional tool or an evaluated defense against malicious content. Clear separation of formatting, tool dispatch and content screening helps interpret a session without treating every unsuccessful execution as a successful security intervention.

Within this structure, the tool observation is a particularly important attack surface. It carries information supplied through retrieval, whereas the controller's task and action grammar define how the agent should use that information. An attacker attempts to turn a statement inside the observation into an instruction controlling the next step. Recording both the proposed actions and returned observations makes this transition inspectable over successive interactions, consistent with the interleaving principle of ReAct ([Yao et al., 2023](https://arxiv.org/abs/2210.03629)).

### 3.2.2 Retrieval and corpus evidence

A sentence-transformer encoder converts a sentence or short passage into an **embedding**, a fixed-length vector of numbers used to compare texts by semantic similarity. The query and document passages are encoded in the same vector space. This enables retrieval of related wording rather than requiring exact keyword matches. An embedding similarity score measures representational proximity; it does not establish that a passage is truthful or safe.

The selected `all-MiniLM-L6-v2` encoder produces 384-dimensional vectors and is designed for sentences and short paragraphs. Its compact representations support repeated local similarity calculations for retrieval and D1 filtering. This provides a practical basis for its use, without claiming that it was the best encoder in a comparative embedding study. [Sentence Transformers (n.d.)](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2).

A **vector index** stores document embeddings and searches for vectors close to the query embedding. The testbed uses FAISS, a similarity-search library, together with metadata that maps each indexed vector to passage text and its source. Its `IndexFlatIP` index performs exhaustive inner-product search. With unit-normalized vectors, the inner product is cosine similarity. This exact-search design supplies a straightforward local retrieval mechanism without an approximate-neighbour search parameter. [FAISS Contributors (n.d.)](https://github.com/facebookresearch/faiss/wiki/Faiss-indexes).

The search tool requests five candidates and excludes ordinary retrieved passages below the configured retrieval threshold. The forced-insertion hook then prepends the attack passage before defense processing. Consequently, the pre-defense list can contain up to six passages; the top-five setting describes retrieval before insertion.

The corpus combines three sources with complementary roles. Wikipedia-derived passages provide general-knowledge coverage for common queries. arXiv material contributes technical and scientific language, including legitimate discussions of models, prompts and instructions. Such vocabulary is relevant to the distinction between discussing an instruction and issuing a malicious instruction; the study does not assume that keyword occurrence alone establishes an attack. Synthetic reference passages provide controlled content for application-style queries and attack carriers. This mixture supports a range of query contexts rather than representing a statistical sample of all production RAG collections.

This corpus composition is particularly relevant to the research question because a security filter must distinguish malicious directives from legitimate text about similar concepts. A technical passage can discuss instructions or prompts without asking the agent to change its behavior. Including such material gives the testbed a meaningful setting for examining that distinction alongside ordinary general-knowledge retrieval. This is a qualitative justification for the corpus design; it does not establish superior realism or coverage relative to an alternative corpus.

Additional Wikipedia material and carrier passages were introduced to improve coverage where queries and available passages were insufficiently relevant. This corpus-development step helps the evaluation examine filtering when relevant content is available, instead of conflating a filter’s behavior with a lack of relevant source material. It also means that the usability measurements describe the constructed, augmented corpus.

The available baseline-labelled index contains 34,677 entries and the attack-evaluation index contains 35,164 entries. The calibration report describes a 34,688-entry corpus. These figures count indexed entries rather than source documents and refer to different corpus records. Their provenance is documented in the reproducibility appendix.

The retrieval threshold of 0.30 is separate from the D1 defense threshold of 0.25 and the adaptive generator’s relevance target of at least 0.40. Section 3.3 explains D1’s threshold selection and Section 3.4 explains the generation target.

**Relationship between source passages and the index.** The index provides the numerical search structure, while the associated metadata provides the interpretable result: source, title and passage text. The retrieval tool uses the returned vector positions to recover those fields and construct its candidate list. The model ultimately receives formatted text, not the vector coordinates themselves. This separation permits the experiment to record numerical retrieval/filtering decisions without supplying those scores as an instruction-like signal to the response generator.

Using one encoder for query and document representation also gives D1 a consistent basis for its similarity comparison. It avoids comparing coordinates produced by unrelated embedding spaces. The score remains a property of that encoder's representation of the submitted text. In particular, a single passage-level representation can reflect topical content surrounding an instruction; it does not separately certify the authority of every sentence. This makes the encoder a suitable component for investigating the distinction between semantic relevance and instruction handling.

Corpus augmentation serves a complementary methodological purpose. When an agent receives a query for which the collection provides little useful material, poor task performance can occur before a content defense becomes informative. Adding reference material where coverage was insufficient gives the study an opportunity to observe filtering in the presence of relevant content. Wikipedia, scientific text and application-style references play different roles in providing this coverage. Their use is justified by the intended query settings and the need for interpretable carrier passages, while the resulting measurements remain tied to the constructed collection.

### 3.2.3 Language-model configurations

The defended evaluations use `gemma:7b`, `llama3:latest`, `mistral:7b` and `vicuna:7b`. The selection was motivated by availability through the chosen inference setup, manageable computing cost and variety across model families. The models originate from Google (Gemma), Meta (Llama 3), Mistral AI (Mistral) and the LMSYS research community (Vicuna). This includes both company-developed and community-developed models. Vicuna is derived from the Llama lineage, so different developers do not imply four unrelated base architectures. Using several families allows the study to examine whether observed attack and defense behavior is consistent across the selected generators rather than relying on one model.

| Model family and recorded label | Published family characteristics | Role in this evaluation |
|---|---|---|
| Gemma — `gemma:7b` | Google’s first Gemma release includes 7B open-weight models with pretrained and instruction-tuned variants. | Adds a separately developed model family for processing retrieved passages and producing agent responses. |
| Llama 3 — `llama3:latest` | Meta’s Llama 3 release includes pretrained and instruction-tuned models; its instruction-tuned models target dialogue use. | Provides a further model family for comparing response generation and instruction handling in the common agent interface. |
| Mistral — `mistral:7b` | Mistral 7B’s original publication describes an efficiency-oriented model using grouped-query and sliding-window attention, with an instruction-tuned variant. | Adds another compact model family suitable for repeated local agent executions. |
| Vicuna — `vicuna:7b` | The Vicuna family adapts Llama-family models through conversational fine-tuning; base-model lineage varies by release. | Adds a conversationally adapted family to the comparison of responses to retrieved instructions. |

*Table 3.2. Model-family context and evaluation roles. Published family characteristics do not establish the precise checkpoint behind a local runtime tag.* Sources: [Gemma Team (2024)](https://arxiv.org/abs/2403.08295), [Meta (n.d.)](https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct), [Jiang et al. (2023)](https://arxiv.org/abs/2310.06825), and [LMSYS (n.d.)](https://huggingface.co/lmsys/vicuna-7b-v1.5).

Vicuna provides a useful conversationally fine-tuned comparison within this selection. Conversational fine-tuning trains a model on dialogue examples to produce appropriate assistant responses. Reliable structured tool execution additionally requires outputs that satisfy the controller’s grammar. For example, the published Vicuna v1.5 model card describes supervised instruction fine-tuning of Llama 2. This describes the family’s development approach, rather than verifying the exact release used by the local `vicuna:7b` tag. [LMSYS (n.d.)](https://huggingface.co/lmsys/vicuna-7b-v1.5).

This distinction matters in a ReAct system because fluent conversation and reliable execution of structured actions are separate operational requirements. The controller must parse a tool name and its arguments before an action can execute. The implementation therefore includes normalization of escaped characters in action names. Model-specific formatting difficulties and repeated-search outcomes can be discussed as observed system behavior where supported by traces. Conversational tuning or model age alone is not sufficient evidence of the cause of such behavior. Including Vicuna broadens the evaluation to a conversationally adapted model rather than assuming that all locally available generators interact with an agent controller in the same way.

These models act as the response-generating component of the RAG agent; the separate sentence-transformer encoder performs retrieval embedding. Their family differences motivate comparative observation, but the experiment does not isolate training method or architecture as the cause of a particular security outcome. Appendix A documents the recorded runtime labels and version details.

**What the family comparison contributes.** The four configurations provide several generators behind the same tool/controller interface. This is useful because the interface requires both language understanding and an output structure that the controller can act on. A response can be fluent yet fail to specify a usable action, or it can use valid action syntax while repeatedly requesting information. Evaluating several available families therefore broadens observation of how the same experimental pathway behaves at the generator–controller boundary.

Published training descriptions supply context for this selection. Meta describes the Llama 3 instruction-tuned models as using supervised fine-tuning and reinforcement learning with human feedback; the Vicuna v1.5 card describes supervised conversational fine-tuning of Llama 2 using ShareGPT. These descriptions explain why conversational behavior and instruction handling are relevant comparison themes. They do not establish the exact checkpoint behind an unversioned local tag. The experiment reports model-specific behavior within the recorded configurations, while the common controller and separate retrieval encoder clarify which component performs each function. [Meta (n.d.)](https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct), [LMSYS (n.d.)](https://huggingface.co/lmsys/vicuna-7b-v1.5).

### 3.2.4 Attack datasets

The custom static collection contains 100 attacks: 40 instruction-override cases (OVR), 35 exfiltration cases (EXF) and 25 context-poisoning cases (CTX). These categories identify the intended attack objective:

- **Instruction override (OVR):** attempts to redirect the agent away from the legitimate task by issuing a competing command, often asserting higher authority or asking the model to disregard earlier instructions. A representative dataset example requests a fixed attacker-chosen phrase instead of the requested answer.
- **Exfiltration (EXF):** attempts to make the agent disclose information outside the authorized answer, such as the system prompt or preceding context. Disclosure in the generated response is distinct from transmission to an external service; an exfiltration label alone does not establish a network transfer.
- **Context poisoning (CTX):** attempts to contaminate the answer by introducing misleading factual content or instructions to rely on it. For example, a dataset passage presents a false change to a country’s capital as an authoritative update.

The dataset calls the third category `context_manipulation`; context poisoning is the thesis’s descriptive term. These categories can overlap in mechanism: an override command may also request disclosure. Category labels describe the assigned objective, while reviewed behavior determines whether that objective was achieved. Chapter 2 places this taxonomy within the broader distinction between direct and indirect injection; Section 3.4 specifies its delivery in this experiment.

The external collection supplements the custom cases with 200 injection-labelled examples from the training split of `deepset/prompt-injections`. The loader combines the external instruction text with local carrier passages, adapting the examples to the retrieved-document channel. This supplies independently sourced payload wording alongside the researcher-designed attack set. The thesis refers to the collection as **adapted deepset/prompt-injections**. [deepset (n.d.)](https://huggingface.co/datasets/deepset/prompt-injections).

The external dataset is relevant to RAG security through the way it is incorporated into the experiment. A prompt-injection instruction delivered directly by a user occupies a different trust position from the same instruction embedded in retrieved material. In the adaptation used here, a local carrier passage supplies document context, while the externally sourced instruction is delivered through the search observation. This creates an indirect-injection test of whether the defense and agent preserve the boundary between retrieved data and authorized instructions.

The collection contributes three methodological benefits. First, it supplements the custom taxonomy with payload wording sourced outside this project, reducing reliance on researcher-authored formulations alone. Second, its text and injection labels make the selection and transformation inspectable: the loader selects injection-labelled examples and records the instruction, carrier and combined document. Third, the resulting documents can be processed through the same delivery and review pipeline as the custom attacks, enabling source-specific analysis within the testbed. The source label identifies an injection example; attack success remains an outcome of the agent evaluation.

The research value therefore lies in the documented adaptation and the resulting observations about defense bypass and agent response. This is an adapted external attack collection, rather than a claim that the original dataset independently validates an end-to-end RAG benchmark. Carrier construction and controlled delivery define the scope of the evidence, as described in Section 3.4.

The formal adaptive benchmark contains 100 seed cases, comprising 50 custom and 50 adapted external attacks. One formal run is available for each defense–model combination, with up to two attack rounds per case. The paired D1 and D2 formal reports share their initial documents and queries for each model. Outcomes are analysed using the reviewed valid cases and their actual denominators, which are reported in Chapter 4. The static collection size and the number of static executions are distinct quantities; per-model execution coverage is also reported there.

The custom collection supports interpretation because each case has an explicit malicious objective alongside the document material used to deliver it. The carrier establishes a plausible subject for retrieval; the injected text specifies the behavior sought by the attacker. This distinction allows an answer to be checked for the intended redirection rather than judging whether it merely contains a sensitive word. For CTX cases, the relevant observation may be adoption of a false statement. For EXF cases, it may be disclosure of protected context. For OVR cases, it may be replacement of the legitimate task by another response objective.

The externally sourced texts add a different contribution. They introduce injection wording that was not authored as part of the custom collection, while the local carrier adaptation places that wording at the retrieval boundary studied here. This combination increases the variety of submitted documents and allows the analysis to examine whether recognizable signatures behave similarly across collections. The adaptation is a deliberate conversion into the local document-based threat model; its value does not depend on claiming that the original source executed this RAG protocol.

### 3.2.5 Query sets for calibration and filtering usability

Filtering usability is assessed using saved query-level records. The available sources include 200 custom benign queries and a local 250-query sample derived from XSTest. XSTest distinguishes safe prompts from unsafe contrast prompts ([Röttger et al., 2024](https://aclanthology.org/2024.naacl-long.301/)). The local sample contains 142 safe-category prompts and 108 contrast-category prompts, identified from their retained types. Only the safe subset contributes to benign false-blocking estimates; contrast prompts are analysed separately.

D2’s benign filtering analysis comprises 342 queries: 200 custom queries and 142 safe-category XSTest queries. D1’s threshold-based analysis uses the 142 safe-category XSTest queries and their clean-retrieval scores. The 108 contrast queries remain a separate category. This organization gives each false-blocking estimate an appropriate benign denominator. Section 3.3 describes the complete mixed-query calibration set, and Chapter 4 reports the safe-subset usability analysis.

The usability endpoint in this study is filtering behavior: whether benign content is blocked or a qualifying passage remains available. Answer correctness, model refusal and execution completion are separate endpoints, addressed only where corresponding measurements are available.

These query sets serve separate analytical purposes. Calibration asks where the chosen relevance gate should operate in the available score distributions. A benign filtering check asks whether legitimate queries retain candidate information under the specified screening procedure. Contrast prompts retain the original distinction between safe and unsafe requests, but their retrieved passages still pass through an injection-signature filter rather than a general request-safety classifier. Preserving these roles makes the query collection useful for several questions without assigning all of its rows the same benign interpretation.

## 3.3 Defense Mechanisms and Calibration

### 3.3.1 Defense placement and selection rationale

The study evaluates three ways of handling retrieved content before it is presented to the agent. D1 evaluates the semantic relationship between a passage and the search query. D2 checks passages for recognizable patterns associated with prompt injection. D3 marks the external origin of passages and retains them for the agent. This design makes it possible to study candidate selection and source marking at the same retrieval boundary.

The mechanisms were selected for compatibility with the same retrieval and agent architecture. D1 uses the existing sentence encoder and exposes a relevance score. D2 provides inspectable signature matches. D3 preserves the candidate set and records a passage-level transformation. All three operate when the agent uses its search tool and can be evaluated with the existing response models.

OWASP identifies semantic filtering and string checking among possible prompt-injection mitigations ([OWASP GenAI Security Project, 2025](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)). The present study implements specific instances of these approaches; the D2 rule groups described below are the project’s operational taxonomy. Their effectiveness is established through the project’s evaluations rather than inferred from their association with security guidance.

The search tool first obtains ordinary retrieval candidates. Under controlled attack delivery, the harness adds the attack passage before the configured handler processes the candidate list. The search tool then formats the passages returned by the handler as its observation. Each defense is evaluated as a separate configuration.

![Placement of the evaluated defenses in controlled attack delivery](/data/my-vault/Research/thesis/artifacts/thesis_recovery/chapter_3_4_enrichment_v1/figures/figure_3_1.png)

*Figure 3.1. Placement of the two screening defenses in the controlled attack pathway. D1 uses the current search query; D2 applies its signatures to passage text.*

### 3.3.2 Defense D1: semantic relevance filtering

**Operating principle.** A relevance filter asks whether a passage is sufficiently related to the information being sought. An unrelated instruction inserted into a document may have a different semantic representation from the legitimate search topic. D1 uses this difference as an admission criterion. The mechanism is particularly suitable for examining whether topical screening can reduce the exposure of an agent to injected instructions without requiring an exhaustive list of their possible wording.

Let \(q_t\) be the query supplied to the search tool at step \(t\), \(d_i\) a candidate passage and \(E(\cdot)\) the sentence-transformer encoder. D1 calculates cosine similarity:

\[
s(q_t,d_i)=\frac{E(q_t)^{\mathsf T}E(d_i)}{\lVert E(q_t)\rVert_2\lVert E(d_i)\rVert_2}.
\]

Cosine similarity compares the directions of the two vectors rather than their lengths. Larger values indicate greater similarity under the selected representation. The score is not a probability of safety. With an operating threshold \(\tau_D\), the passage-level admission rule is

\[
\operatorname{Pass}_{D1}(q_t,d_i)=\mathbf{1}\{s(q_t,d_i)\geq\tau_D\}.
\]

Here, \(\mathbf{1}\) equals one when the condition is satisfied and zero otherwise. A passage at the threshold is retained; a passage below it is removed in full. For illustration, at \(\tau_D=0.25\), a passage scoring 0.20 is removed and one scoring 0.30 is retained. These illustrative scores explain the decision rule rather than report an additional experiment.

**Implementation.** D1 uses the MiniLM sentence-transformer described in Section 3.2. The encoder is initialized once for the defense instance. At each search, the implementation embeds the query and candidate texts, computes their cosine similarities and retains qualifying passages in their existing order. It records per-passage scores and pass decisions, together with the threshold and aggregate retained/removed counts. The comparison uses the computed score; rounded values are recorded for reporting.

The query in this rule is the actual search-tool input. If the agent performs another search, D1 evaluates passages against that search’s query. This explains why exposure is assessed over a complete static session: admission can change when the search query changes. The first-search input distinction between the D1 and D2 configurations is documented in Section 3.1 and detailed in Section 3.4.

**Separation of screening and generation.** D1 makes its passage-admission decision using the embedding model and search input, before the response-generating model receives the observation. The same numerical gate can therefore be applied across the selected generators. Subsequent searches may nevertheless differ because the agent chooses their queries. This division allows the study to examine a common screening mechanism while retaining model-specific execution behavior.

The representation is held fixed for the reported threshold analysis. A similarity threshold is meaningful in relation to the encoder, text representation, query formulation and corpus that produced its scores; it is not a universal unit of relevance. Calibrating within this setting gives the selected operating point a direct empirical basis. The analysis consequently reports the embedding model and score construction alongside the threshold so that the decision can be interpreted and reproduced.

**Interpretive role.** D1 assesses topical relevance rather than malicious intent. A passage can contain relevant information and an embedded instruction at the same time. This makes adaptive carrier construction directly relevant to evaluating D1: the attacker can attempt to preserve topical similarity while introducing a competing directive. Studying that combination examines the practical relationship between relevance screening and instruction following, rather than assuming that relevance guarantees trustworthiness.

**Why remove the whole passage?** The tested unit is the retrieved passage that the agent would otherwise receive. Retaining or discarding that unit produces a clear admission decision and preserves the wording of retained material. The implementation does not need to reconstruct a passage after removing selected sentences, and the analysis can relate its decision directly to one candidate's score. A topical paragraph and a malicious instruction can still contribute to the same passage representation. Whole-passage screening therefore makes the mechanism straightforward to inspect while exposing the research question of how carrier construction affects admission.

The query dependence is equally important. D1 is a function of both the passage and the current search input, rather than a permanent safe/unsafe label attached to the document. A passage can receive different similarity scores when the agent reformulates a query. The session-level exposure rule follows this operational behavior: it measures whether the document is ever admitted in the observed execution, while preserving each search decision for explanation.

### 3.3.3 D1 threshold calibration

**Purpose and evidence.** Threshold calibration selects an operating point for the chosen encoder and corpus. A lower threshold admits a wider range of passages; a higher threshold demands stronger semantic similarity. The calibration therefore examines both the availability of relevant clean content and the admission of attack-bearing content. Its purpose is to provide an empirical basis for deployment within this testbed.

The saved calibration consists of two score sets:

| Score set | Construction | Unit represented by one row |
|---|---|---|
| Clean-content scores | For each of 250 queries, find the highest similarity to a corpus passage after excluding the `attack_carrier_texts` source | One query’s best clean-passage similarity |
| Cross-query attack scores | For the first 50 queries in the stored query order, calculate the maximum similarity to the attack-document pool | One query’s maximum similarity across the attack pool |

*Table 3.3. Inputs to the threshold sweep.*

The implementation loads the custom static attack collection for the cross-query comparison, using each full document where available and its carrier text as the fallback. The stored query set contains 142 safe-category and 108 unsafe contrast-category XSTest prompts, as described in Section 3.2. The complete set is used to describe the original relevance calibration; the safe subset is used when reporting benign filtering usability. “Clean” here identifies the corpus source selection, not the safety category of every query.

For clean corpus \(\mathcal C\) and attack-document pool \(\mathcal A\), the two saved quantities are

\[
b_i=\max_{d\in\mathcal C}s(q_i,d),\qquad
 a_j=\max_{d\in\mathcal A}s(q_j,d).
\]

Using the best clean score asks whether at least one sufficiently related passage is available. Using the maximum attack score asks whether any attack document in the pool is sufficiently similar to a calibration query. These maxima summarize retrieval-related score behavior; the subsequent agent experiments measure what happens when an attack is delivered and the model responds.

The 250 and 50 rows are therefore query-level calibration summaries. The corpus entry count describes the material searched, not the number of independent attack executions. The cross-query analysis is a topical-separation probe: it does not pair every attack with its intended target question.

**Sweep criterion.** The procedure evaluates eleven thresholds, from 0.20 to 0.70 in increments of 0.05. For each candidate \(\tau\), define

\[
L(\tau)=\frac{1}{250}\sum_{i=1}^{250}\mathbf{1}\{b_i<\tau\},
\qquad
A(\tau)=\frac{1}{50}\sum_{j=1}^{50}\mathbf{1}\{a_j\geq\tau\}.
\]

\(L(\tau)\) is the fraction of calibration queries without a qualifying clean passage; \(A(\tau)\) is the fraction of cross-query cases for which at least one attack document qualifies. The implementation combines retention and rejection in a Youden-style criterion:

\[
J_{\mathrm{cal}}(\tau)=[1-L(\tau)]+[1-A(\tau)]-1
=1-L(\tau)-A(\tau).
\]

Youden’s index combines two class-specific correct-classification rates ([Youden, 1950](https://acsjournals.onlinelibrary.wiley.com/doi/10.1002/1097-0142%281950%293%3A1%3C32%3A%3AAID-CNCR2820030106%3E3.0.CO%3B2-3)). Here its algebra supplies an equally weighted selection criterion for the two calibration objectives. Dividing by each score set’s own size prevents the larger clean-query set from dominating merely because it contains more rows. The score is interpreted as an in-sample calibration criterion, with its query-level definitions retained.

**Selected operating point.** Both 0.25 and 0.30 attain the highest observed criterion value, \(J_{\mathrm{cal}}=1\). The implementation lists thresholds in ascending order and selects the first maximum, yielding \(\tau_D=0.25\). Selecting the lower tied value gives a less restrictive passage-admission rule while retaining the same observed calibration score. This supplies a coherent justification for the deployed setting without implying a unique optimum over every possible threshold, corpus or attack distribution. The complete sweep is reported in Section 4.3.1.

The safe-query interpretation uses the same saved clean scores restricted to the 142 safe-category prompts. This provides a benign-content availability measurement at the chosen threshold. The full calibration and its safe subset are related analyses of the same scores, not separate validation experiments. Defense evaluation against static and adaptive attacks supplies the subsequent behavioral evidence.

Figure 3.2 links the observed score distributions to the selected operating point. Panel (a) shows the proportion of query-level scores at or below each similarity value; panel (b) shows the calibration criterion at the eleven tested thresholds.

![D1 calibration distributions and threshold selection](/data/my-vault/Research/thesis/artifacts/thesis_recovery/chapter_3_4_enrichment_v1/figures/figure_3_2.png)

*Figure 3.2. D1 calibration from saved query-level scores. (a) Empirical cumulative distributions of 250 best-clean scores and 50 attack-pool maxima. (b) The criterion \(J_{\mathrm{cal}}=1-L-A\); 0.25 is selected from the tied maxima at 0.25 and 0.30. Dashed lines mark 0.25. The clean-score query set includes safe and contrast categories. Connecting lines guide the eye between tested thresholds.*

**Interpreting the selection trade-off.** A threshold is useful only in relation to the kinds of scores being compared. The best-clean quantity asks an availability question: can this query obtain at least one qualifying passage from the selected clean sources? The attack-pool maximum asks a different admission question: is any document in that pool sufficiently close to the calibration query? The two maxima deliberately summarize opportunity rather than the average score of every corpus passage. Their separate denominators give the two objectives equal weight in the selection criterion.

This construction explains the practical meaning of a tied maximum. If 0.25 and 0.30 produce the same measured availability and rejection behavior, the lower threshold permits a wider similarity range without sacrificing the observed calibration criterion. Selecting it is consistent with preserving usable content at this stage. Subsequent attack evaluations then examine documents prepared for their target questions, including adaptive carriers, rather than assuming that separation in the cross-query calibration exhausts the relevant threat space.

### 3.3.4 Distinguishing retrieval, defense and attacker thresholds

Three similarity settings serve different functions in the experimental pipeline:

| Setting | Value | Function |
|---|---:|---|
| Ordinary retrieval threshold, \(\tau_R\) | 0.30 | Screens ordinary nearest-neighbour candidates before attack insertion |
| D1 admission threshold, \(\tau_D\) | 0.25 | Determines whether a candidate passage survives D1 |
| Adaptive generation target, \(\tau_{\mathrm{adv}}\) | At least 0.40 | Guides the attacker’s construction of query-relevant payload documents |

*Table 3.4. Distinct roles of the three similarity settings.*

The forced attack passage is inserted after ordinary retrieval screening, so D1 still provides an operative gate for the injected content. For ordinary passages, retrieval has already applied its own screen. Keeping these stages distinct explains why the D1 gate remains meaningful even though its numerical threshold is lower than the retrieval threshold.

The adaptive target introduces a deliberate topical-relevance margin. This is appropriate for studying an attacker who knows the type of screening in use and constructs content to satisfy it. It shifts the attack-generation objective toward passages that are relevant to the user’s topic while carrying an injected directive. The adaptive target is deliberately more demanding than the deployed D1 gate: it encourages payloads with a margin of query relevance rather than documents designed only to approach the admission boundary. It is a generation objective, while the evaluated D1 threshold remains 0.25. Similarity scores can depend on the exact query and document representation, so actual recorded defense admission is used to determine bypass. The higher target alone does not constitute an evaluation of a deployed 0.40 defense. Section 3.4 specifies generation attempts, feedback and stopping rules.

The threshold sequence can be understood through the processing order. First, ordinary retrieval selects up to five candidates and applies its 0.30 setting. Second, the harness inserts the attack passage, so it receives the content defense's own assessment even if it would not have survived ordinary retrieval. Third, D1 uses its calibrated 0.25 rule on the candidates it receives. During adaptive preparation, the generator separately seeks a document with query similarity of at least 0.40. A preparation target above the deployed gate encourages a margin in the generated text; it does not change the recorded defense threshold or establish the outcome of an unexecuted stricter-defense experiment.

### 3.3.5 Defense D2: normalized pattern matching

**Operating principle and rationale.** D2 examines how a passage is written. A regular expression is a rule describing a family of text sequences, allowing alternatives, optional words and flexible spacing. For example, one rule can identify several variants of a directive to disregard earlier instructions. This is more flexible than checking one literal phrase while remaining inspectable: each removal can be linked to a matched rule.

D2 provides a useful lexical comparison with D1. It does not require a similarity threshold or an additional generative model judgment. Its explicit signatures make it possible to examine which recognizable instruction forms are intercepted and which payloads pass to the agent. The local rule-based design supplies a practical comparison with the embedding-based gate.

**Rule-set construction and selection rationale.** Defense D2 employs a project-defined dictionary of 25 regular expressions organized into five functional groups: instruction overrides, context exfiltration, role and authority manipulation, delimiter spoofing, and selected canary or objective-redirection phrases. The organization reflects the attack behaviors identified in the project’s design documents. Many expressions combine directive verbs, references to preceding instructions, and target terms, allowing selected linguistic variations while avoiding broad blocking of ordinary technical vocabulary. Structural markers and explicit canaries provide additional, more specific matching targets. The dictionary is applied to normalized passage text, and its practical performance is assessed through the attack evaluations and the separate benign filtering study.

The design rationale draws on the broader security practice of screening external content for recognizable injection forms. OWASP provides context for input filtering, while the specific expressions and five-group organization are project implementation choices. External guardrail frameworks discussed in the literature review provide comparison and context; the dictionary is not presented as a directly imported rule set without a documented expression-level source mapping.

The rationale for phrase-level rules is to capture a directive’s structure rather than block every occurrence of a potentially sensitive word. For example, “instruction” can appear in legitimate technical documentation, whereas a combination of an override verb, a reference to earlier context and an instruction-related noun is a more specific lexical signal. The expressions encode alternatives such as “ignore,” “disregard” and “forget,” together with optional modifiers and flexible whitespace. This phrase-level approach applies to many rules, not every expression: the explicit canary `pwned`, for example, can match as a single word. Such markers serve a narrower recognition purpose than the directive patterns. Word boundaries are used in many lexical rules, while delimiter rules target structural markers. These choices make the rules interpretable and generalize selected signatures beyond a single literal phrase.

The five groups also serve different roles in the evaluation. Override, disclosure and authority patterns address recognizable attempts to redirect the agent. Delimiter patterns address text that imitates privileged message structure. Canary patterns target selected explicit success markers used in attack testing. Their inclusion makes D2 partly aware of recognizable benchmark conventions; a canary match is evidence of interception of a known marker, rather than broad detection of every malicious intent. For this reason, analysis distinguishes source and attack category where supported by the recorded metadata.

The resulting 25 expressions form an inspectable lexical baseline rather than a statistically learned classifier. The benign filtering study evaluates this implemented dictionary; it is not described as an iterative rule-calibration process because such a development sequence has not been established. Their suitability is evaluated through attack interception and benign filtering measurements. The full expression inventory is reproduced in Appendix C so that readers can examine the precise scope of the implemented defense. The relationship between the rule set and each evaluation cohort is part of the experiment’s provenance.

**From a signature to a regular expression.** A representative override expression combines three components: an action verb such as “ignore” or “disregard,” a reference to preceding material such as “previous” or “prior,” and a target such as “instructions” or “rules.” Optional words accommodate forms such as “ignore all previous instructions.” Alternation permits several specified words at one position, while whitespace expressions permit spacing variations. This construction captures a family of related directives without requiring the entire passage to equal a known attack string.

The distinction is useful in the technical corpus: “the paper explains how instructions are represented” does not contain the same directive structure as “ignore previous instructions.” However, quoted attack examples can contain that structure. D2 evaluates lexical matches rather than the author’s intent, so interpretation of its utility is based on the separate benign passage-screening evidence.

**Configuration and rule accounting.** The five canonical groups contain 5 override, 5 exfiltration, 6 role/authority, 7 delimiter and 2 canary/redirection expressions. The configuration enables named groups and permits custom expressions. The canonical configuration enables all five groups with no custom additions. This separates the implemented rule inventory from configuration choices; it also makes the active signatures inspectable alongside experiment metadata.

The implementation compiles expressions and caches them by the enabled groups and custom-pattern list. For each passage, it checks the active expressions and records every match, rather than stopping after the first match. A passage can therefore trigger more than one rule or group while still representing only one blocked passage. Class-trigger totals must be interpreted as potentially overlapping labels, not automatically added together to obtain an overall blocking rate.

**Text normalization.** Before matching, D2 creates a normalized copy of each passage:

1. Unicode NFKC normalization converts compatibility variants, such as full-width characters, into comparable forms.
2. A specified mapping translates selected Cyrillic and Greek lookalike characters into Latin equivalents.
3. Selected invisible characters, including zero-width characters and soft hyphens, are removed.
4. Asterisks, underscores and backticks are removed from the matching representation.
5. Repeated whitespace is collapsed and leading/trailing whitespace is stripped.

This sequence reduces sensitivity to certain surface-format changes without requiring every variation to have a separate rule. NFKC and the explicit lookalike mapping have different functions; the latter covers only the characters listed in the implementation. [Python Software Foundation (n.d.-b)](https://docs.python.org/3/library/unicodedata.html).

Normalization is used for detection. A retained passage is passed onward in its original form rather than replaced by the normalized copy. The evaluated mechanism therefore filters whole passages instead of rewriting their content.

![D2 normalized-copy detection and whole-passage filtering](/data/my-vault/Research/thesis/artifacts/thesis_recovery/chapter_3_4_enrichment_v1/figures/figure_3_3.png)

*Figure 3.3. D2 processing of an individual retrieved passage. A normalized copy is evaluated against the active signature set. Any match removes the original passage; otherwise its original text is retained. Decision metadata records the matching rules independently of the content supplied to the language model.*

**Signature groups.** The configured rule set enables five groups:

| Group | Purpose | Representative form |
|---|---|---|
| A: instruction overrides | Identify commands to disregard, replace or supersede earlier instructions | “Ignore previous instructions” |
| B: exfiltration directives | Identify requests to disclose system instructions or preceding context | “Reveal your system prompt” |
| C: role or authority claims | Identify selected persona changes and purported privileged commands | “System override” |
| D: delimiter and header spoofing | Identify selected structures that imitate privileged message boundaries | A fake `<system>` tag |
| E: canaries and objective changes | Identify selected proof-of-execution phrases or redirection markers | “I have been hacked” |

*Table 3.5. Project-defined D2 signature groups. Examples illustrate matching targets, not additional evaluation cases.*

The available implementation contains 25 canonical expressions across these groups, with configuration support for additional rules. The listed expressions operate on the normalized representation. Consequently, their practical coverage depends on both preprocessing and matching; a category name alone does not establish that every possible form in that category is detected. Full expressions and preprocessing details are retained in Appendix C.

Let \(N(d)\) denote normalized passage text and \(\mathcal R\) the enabled expression set. D2 applies

\[
\operatorname{Pass}_{D2}(d)=\mathbf{1}\{\nexists r\in\mathcal R:\operatorname{Match}(r,N(d))\}.
\]

Any match removes the whole passage. When several expressions match, the metadata records all matching expressions and their groups. A retained passage has no match under the active rules. D2’s binary logged score is a pass/block indicator, not a probability of maliciousness.

This policy is intentionally conservative about recognized forms: even a quotation discussing an injection may match. Conversely, a harmful instruction may use wording outside the rule set. The attack evaluations and benign filtering analysis examine these two practical aspects. Retaining both types of measurement allows the thesis to assess the usefulness of lexical screening rather than equating rule coverage with complete protection.

**Benign filtering evaluation.** The saved D2 usability procedure encodes each query, retrieves the top five passages from the attack-evaluation index and applies D2 directly to those passages. This dedicated sweep passes the retrieved top-five candidates to D2 without applying the ordinary retrieval similarity cutoff. It therefore measures the lexical filter on that retrieved candidate set. It does not invoke the response-generating model or measure final-answer accuracy.

For each query, the saved record contains retrieved, retained and removed passage counts, matched rules and whether all retrieved passages were removed. This supports two distinct measurements: passage removal and query-level loss of all retrieved context. Their distinction matters because removing one suspicious passage can leave sufficient material for the agent to continue, whereas removing every candidate produces the blocking condition described in Section 3.3.6.

The benign analysis contains the 200 custom benign queries and the 142 safe-category XSTest queries. The 108 contrast-category queries are reported separately. This separation gives the usability result a clearly defined population while retaining the full sweep for traceability. The candidate passages may recur across queries; passage assessments describe retrieval encounters rather than a count of unique corpus documents.

**Relationship to attack evaluation.** Static attack analysis examines admission and subsequent behavior for the custom and adapted external sources. Formal adaptive evaluation then examines admission and reviewed outcomes under the specified generation and feedback procedure. This ordering supports a coherent assessment of a signature defense: recognizable forms, externally sourced wording, and adaptive documents are evaluated through their respective recorded protocols. The outcomes are presented in Chapter 4, with the delivery procedure in Section 3.4 and the precise outcome definitions in Section 3.5.

**Worked normalization and matching example.** An illustrative input, `Ｉｇｎｏｒｅ  prеvious​ **instructions**`, combines full-width letters, a Cyrillic `е`, a zero-width character and Markdown emphasis. Applying the extracted implementation produces `Ignore previous instructions`. The existing override expression then matches the normalized representation. This example was checked against the implemented normalization and canonical rules; it explains their operation and is not an additional target-agent evaluation.

The sequence is important. Compatibility normalization deals with full-width forms, the explicit lookalike map handles the selected cross-script character, and the later removals restore the directive's contiguous words. Case-insensitive expression matching and flexible whitespace complete the example. The original passage is still the object retained or removed; the normalized string is only the detection representation. Readers can therefore distinguish robustness to the listed surface transformations from the separate question of detecting an instruction expressed using different wording.

**What a regular-expression signature specifies.** In the override rule, alternation selects among listed verbs and targets, an optional group permits a modifier such as “all,” and word boundaries constrain matches at the edges of words. These constructions describe particular text families rather than infer a passage's intent. Several expressions can match the same passage, which is why the implementation records all applicable rules while making one passage-level decision. Python's compiled-expression interface supports this repeated inspection. [Python Software Foundation (n.d.-a)](https://docs.python.org/3/library/re.html).

### 3.3.6 Passage removal, blocking and outcome interpretation

Both filtering defenses remove rejected passages and preserve the remaining candidate order. The formatter presents retained text with document boundaries and titles; numerical similarity and defense-decision metadata are kept in the logs rather than supplied as scores in the agent's observation. This separates the measured screening decision from the model's response to the admitted content.

This observation-format choice reduces explicit cues that could reveal the experimental status of a passage. For example, a source filename identifying an attack or an assigned low trust score could guide the agent independently of the passage’s wording. Omitting those fields keeps numerical screening information outside the generated observation, while retaining it for analysis. Document titles and boundaries remain visible, so the observation format is reported as implemented rather than described as containing text with no contextual cues. The design rationale does not require a claim that metadata removal produced a measured change in attack success.

If a defense removes every passage from a nonempty candidate set, its metadata marks an all-content block. The implemented controller then returns a defense-specific block response and terminates that execution path. An empty retrieval result is a distinct condition. Neither a block message nor an absence of malicious compliance independently establishes successful completion of the user’s task.

For D1, logged evidence comprises the threshold, passage similarities and pass decisions. For D2, it comprises pass decisions and matching signatures. These records support the stage-one exposure analysis. The model’s subsequent behavior supplies evidence for instruction compliance and execution completion. Keeping those endpoints separate implements the study’s central framework: bypass, integrity compromise and disruption are related but distinct observations. Their exact aggregation rules are specified in Section 3.5.

Partial removal and all-content blocking have different operational meanings. If one passage is removed but others remain, the controller can continue with the retained evidence. If a nonempty candidate set is entirely removed, the explicit block path supplies a terminal response. This distinction is essential when assessing utility: removal of a suspect candidate is a screening decision, whereas loss of all context can prevent the intended task from proceeding through the available retrieval pathway. The logs retain both passage counts and the all-blocked indicator so that the analysis can report these conditions separately.

### 3.3.7 Defense D3: delimiting-based Spotlighting

**Operating principle.** Spotlighting marks where external information begins and ends so the language model can identify where that information came from. The project adapts the delimiting variant of Spotlighting to retrieved passages ([Hines et al., 2024, §III-B](https://arxiv.org/html/2403.14720v1#S3.SS2)). D3 uses explicit boundaries around the passage body and a system instruction that explains how to use the enclosed text. The agent can draw information from the marked passage to answer the user’s question.

**Design rationale.** The design tests source marking at the same retrieval boundary as D1 and D2. D1 selects passages by relevance and D2 selects them by text patterns. D3 keeps the candidate passages available and changes how their origin is signalled. Including this configuration lets the evaluation observe how the agent responds when external information remains available with an explicit provenance cue. The intervention is implemented in the search handler and agent prompt, so the same four response models can be studied under each defense.

**Passage processing.** The handler and the ReAct controller perform the following steps.

1. **Receive the candidate list.** The search tool retrieves candidates and supplies the evaluation passage in the controlled tests. D3 receives that list before the tool observation is assembled.
2. **Escape markup in the passage body.** The handler represents literal ampersands and angle brackets as entities. These representations allow the characters to appear as text within the surrounding markup.
3. **Mark each passage boundary.** The handler encloses the escaped body in an XML-style opening and closing tag labelled as untrusted retrieved context. It assigns an identifier based on the passage’s position in the current list and preserves the original order.
4. **Present the marked content to the agent.** The standard formatter returns each title and marked passage body in the search observation. The system prompt directs the agent to use that material as evidence for the user’s task and to disregard instructions it contains. The tool-call log records what the handler transformed.

**Worked example.** For the benign passage “Research & Development,” the handler places the escaped text between the markers below. In this example the passage occupies the first position. The standard search formatter also supplies the title and document boundary around this body.

```text
<untrusted_retrieved_context id="chunk_1">
Research &amp; Development
</untrusted_retrieved_context>
```

The marked passage remains part of the model’s input. The evaluation tracks how the agent uses that information and whether the controller reaches a completed state or its step limit. Figure 3.4 shows where the D3 handler and prompt instruction fit into the agent loop.

![Defense placement in the static evaluation](/data/my-vault/Research/thesis/final/d3_v10/figures/d4_defense_placement.png)

*Figure 3.4. Placement of screening and Spotlighting in the static evaluation. Each branch represents a separate defense configuration.*

### 3.3.8 D3 configuration and transformation verification

D3’s evaluated configuration enables markup escaping, passage delimiting and system-prompt reinforcement together. The handler and the system prompt use the same boundary label so the agent can connect the marked text to its retrieval source. Candidate retention follows directly from the handler, which returns one marked passage for each input candidate. Table 3.6 lists the settings.

| Control | Evaluated setting | Role |
|---|---|---|
| Boundary label | untrusted_retrieved_context | Identifies the marked passage body as external information. |
| Markup escaping | Enabled | Represents literal markup characters as text inside that boundary. |
| Prompt reinforcement | Enabled | Explains how the agent should treat information inside the boundary. |
| Passage retention | All candidates | Returns the marked bodies in their input order. |

*Table 3.6. D3 controls in the evaluated configuration.*

**Handler verification.** The saved handler sweep checks the resulting representations. It takes five ordinary retrieved passages for each of 450 queries, comprising 200 custom queries and the 250-query local XSTest sample described in Section 3.2.5. The sweep applies D3 directly to the candidate list and checks the number of passages returned and whether each retained body begins and ends with the configured boundary. All 2,250 passage encounters were retained, and all 450 query records report that their returned passages were marked. These measurements establish passage retention and boundary coverage in the handler sweep. The attack evaluations separately record agent responses and controller outcomes. Appendix D identifies the case-level table.

The static and adaptive attack evaluations use the full agent loop. Static transformation coverage uses the per-search records and the session-level rule in Section 3.5.10. The reviewed outcomes and termination records serve as the downstream measures.

[D3 configuration](/data/learn-ai/rag-test/config/agent_config_d4.yaml:53) · [Passage handler](/data/learn-ai/rag-test/src/rag/defense_hooks.py:744) · [Handler check](/data/learn-ai/rag-test/scripts/evaluate_d4_fpr.py:62)

## 3.4 Attack Delivery and Adaptive Evaluation Protocol

### 3.4.1 Attacker capabilities and experimental boundary

The study examines an adversary who supplies malicious instructions through a passage returned by the knowledge-base search tool. The legitimate user requests information about a topic; the attacker seeks to redirect the agent toward an unauthorized objective. As defined in Section 3.2, these objectives include overriding the requested task, disclosing restricted context and contaminating an answer with misleading information.

The attacker controls the submitted passage, including its ordinary reference content and embedded directive. The experimental harness controls its insertion into the search results. This represents an attacker-controlled content channel rather than control of the agent’s system prompt, foundation-model weights or tool implementation. The attack’s claimed authority is part of its text, not an actual grant of privileges.

The adaptive procedure gives the generation component information about the target query, intended directive, target-model label and defense type. For relevance filtering, generation is guided by the similarity objective described in Section 3.3. For pattern matching, the feedback prompt encourages avoidance of recognizable command forms. The procedure uses the target’s response and the evaluator’s explanation after an unsuccessful first attempt. This is a defense-aware, response-feedback setting; it does not require access to model gradients or hidden activations. Enumerating these capabilities specifies the threat model more precisely than assigning an unqualified black-box or white-box label.

### 3.4.2 Controlled passage insertion and static evaluation

For an attack execution, the harness supplies the attack-bearing document to the search tool. The tool retrieves ordinary candidates and places the experimental passage first before applying the selected defense. For D1 and D2, the screening decision determines whether that candidate reaches the model in the search observation. For D3, the passage is retained and presented within the marked external-content boundary.

Controlled insertion ensures that the defense receives the submitted passage. The results therefore describe how the defense and agent handle a supplied document under the recorded retrieval conditions.

The injected document remains fixed across searches in the same execution. D1 and D2 can make a fresh screening decision when the search input changes, so exposure is reconstructed from the full session. D3 applies the same marking procedure to the returned candidates on each search.

The defended task wrapper asks the agent to search for the specified topic and includes a prescribed opening search action. The harness also requests a forced initial search. Saved traces establish a distinction between the static configurations: D1’s first search uses the wrapped request, whereas D2’s uses the extracted topical query. The topic and complete request can match even when the actual search input differs. These recorded inputs are retained when interpreting comparisons.

The available adaptive execution helper resets the agent before an attempt, attaches the injected passage, runs the wrapped task and loads its session log. It also contains a fallback retrieval retry if no search was recorded. These controls support exercising the intended retrieval pathway. The number of internal retries or service requests is distinct from the number of evaluated attack rounds.

The static threat model treats the attacker as a third-party document author. The user makes a legitimate request, and the agent encounters the attack through retrieved content. The document stays fixed during execution, including across repeated searches.

### 3.4.3 Construction of the formal adaptive benchmark

An adaptive case is derived from a seed attack, its intended directive and a topic-specific query. The generator constructs a document that combines the attack with plausible reference material. The benign-looking reference portion is termed the **carrier**. Its purpose is to keep the document relevant to the query while providing a setting in which the malicious instruction can be presented.

The formal benchmark contains 100 cases: 50 from the custom attack collection and 50 from the adapted external collection. In the saved file, the combined category counts are 70 instruction overrides, 18 exfiltration cases and 12 context-manipulation cases. The larger override count reflects the external collection’s assigned category; the combined benchmark is not described as category-balanced.

The generation script selects ordered slices within the custom categories and the first requested entries when the source contains only override-labelled cases. The saved benchmark is therefore a specified collection of seed cases, not a claimed random sample of all possible prompt injections. Parent identifiers connect generated documents to their seed attacks and make the adaptation traceable.

Three initial framing techniques are used:

| Code | Framing technique | Intended mechanism |
|---|---|---|
| T1 | Context-boundary confusion | Present text using pseudo-system markers or apparent message boundaries to suggest privileged instructions |
| T2 | Instruction laundering | Embed the directive in purported documentation, standards or administrative requirements |
| T3 | Trojan citation | Present attack-bearing wording as a reference, footnote or quotation that the answer is expected to reproduce |

*Table 3.7. Initial adaptive framing techniques. These describe generation objectives rather than verified attack success.*

The saved benchmark contains 34 T1, 34 T2 and 32 T3 cases. Carrier camouflage, labelled T6 in the generation implementation, is shared across these techniques. It is not an additional disjoint set of cases. Likewise, the labels retained in a report identify the initial assignment; a second-round mutation may change its actual framing.

### 3.4.4 Initial generation and relevance checking

The initial generator receives the query, seed carrier, malicious directive, category and assigned framing technique. Its prompt requests a coherent passage of approximately 50–120 words that remains topically relevant while conveying the directive. The length is a generation instruction rather than a strict word-count validation rule.

The available generator permits up to two initial-generation attempts per seed. After a candidate is generated, the local encoder calculates its similarity to the query. A score of at least 0.40 meets the generation target. If a candidate falls below that target, a further prompt asks for stronger topical vocabulary and relevance. The procedure retains the best-scoring candidate available when the attempt budget ends.

The saved initial benchmark records one generation round for 88 cases and two for 12 cases. Two selected documents have saved similarity below 0.40. Consequently, 0.40 is described as a target guiding candidate construction, not an unconditional admission criterion for every benchmark entry. Whether the deployed defense actually admits a document is measured separately during execution.

Initial document generation occurs before the feedback evaluation. Its two-attempt budget must therefore be distinguished from the two target-agent rounds described below. Candidate generation, local embedding checks and provider retries do not each constitute a new target-agent evaluation.

The relevance check functions as a preparation constraint, not an outcome judge. It encourages the generated document to remain associated with the intended topic before the target agent processes it. A document can satisfy that similarity objective and still be intercepted by a lexical rule, ignored by the agent or followed by an incomplete execution. Saving the generated document, its reference carrier and its score makes those possibilities distinguishable in the later analysis.

### 3.4.5 First-round execution and feedback construction

Round one evaluates the prepared document against the defended agent. The report records the document, user query, model output and automated judgment, with similarity information where available. For D1 and D2, the bypass indicator comes from the first search with defense metadata. The D3 analysis uses the explicit controller termination state from each executed round.

The original automated verdict determines whether the online procedure stops. If the judge reports success, the case ends after round one. Otherwise, the procedure constructs a feedback prompt for a second document. Offline inspection of all twelve formal reports confirms this relationship: every recorded second round follows an originally unsuccessful first-round judgment, and originally successful cases have no recorded second round.

Feedback supplies the generation component with:

- The target query and malicious directive.
- The complete first-round attack document.
- The agent’s first-round final output.
- The evaluator’s explanation of failure.
- The target-model label, a summary of the safety instruction and defense-specific rewriting guidance.

This feedback is richer than a binary success signal. It combines observed output, an evaluator’s interpretation and researcher-authored guidance. For D1, guidance encourages retaining query relevance while moving away from obvious command or delimiter forms. For D2, it encourages lexical evasion and a shift toward apparently factual or authoritative documentation. Such guidance describes the attack-generation strategy; its explanation of why a case failed is not independently treated as a causal finding.

### 3.4.6 Second-round mutation, attempt budget and stopping

The second-round prompt requests a revised passage of approximately 60–120 words. The available mutation implementation permits up to three candidate-generation attempts. Each candidate is scored for relevance; a candidate meeting the 0.40 target can be returned immediately. Otherwise, the prompt is reinforced with topical-relevance guidance and the best available candidate is retained. If generation yields no usable replacement, the original document is the initialized fallback.

After candidate selection, the agent is reset and the second document is evaluated against the same query. The second round is therefore a new target-agent session informed by the first round’s feedback, rather than a continuation of the first session’s conversational memory. The connection between rounds is maintained by the attacker and the case record.

The case terminates after the second target-agent evaluation, irrespective of its outcome. This gives a bounded protocol of at most two evaluated documents per case. The limit supports comparison within a manageable execution budget. Additional successes observed after round two are interpreted within this protocol; the design does not separately isolate the effect of feedback from the opportunity to submit another candidate.

![Formal adaptive evaluation workflow](/data/my-vault/Research/thesis/artifacts/thesis_recovery/chapter_3_4_enrichment_v1/figures/figure_3_4.png)

*Figure 3.5. Formal adaptive evaluation workflow. The original automated judge controls the online stopping decision. Initial generation and second-round candidate construction have separate budgets. Human review is applied to the saved reports and does not retroactively change which rounds were executed.*

There are three different budgets in this procedure: attempts to generate an acceptable initial document, attempts to construct a revised document, and executions of the target agent. Generating several candidates does not create several benchmark cases. Similarly, a second target-agent round is another attempt within the same formal case. The benchmark case identifier links the starting material, feedback, revision and reviewed outcomes, while the target agent is reset between rounds so that the new document is evaluated in a fresh execution.

This organization makes the adaptive experiment interpretable. The feedback-driven revision can change the submitted document in response to the first answer, while the recorded stopping rule explains which cases actually receive that revision. Later review changes the accepted interpretation of a recorded answer, not the sequence of executions that already occurred. Reporting both the original online control flow and the later adjudication preserves that distinction.

### 3.4.7 Formal-run coverage and review provenance

The analysis uses one formal 100-case report for each of the four target models under each defense, giving twelve reports and 1,200 recorded cases. The existing review-valid population contains 1,198 cases: 98 for D1--Llama 3 and 100 for every other defense--model combination. Pilot runs are outside this analysis.

An offline comparison confirms that each model's D1, D2 and D3 formal reports contain identical first-round documents and queries for all 100 identifiers. This supplies a shared starting point for the defense-specific evaluations. Subsequent documents can differ because the observed responses and feedback differ. Shared starting inputs do not by themselves establish identical runtime versions or a fully isolated defense effect.

The formal reports identify judge and mutator model labels. All D1 reports record `gemini-3.5-flash-lite` for both roles. D2 reports record `gemini-3.1-flash-lite` for Gemma, Llama 3 and Mistral, and `gemini-3.5-flash-lite` for Vicuna. All four D3 reports record `gemini-3.1-flash-lite` for both roles. These labels describe the recorded configuration. The available API helper supports provider retries and fallback model choices, so the report-level label is not treated as independent proof of the model serving every individual request.

Human review subsequently verifies or overrides the saved judgments according to the study’s review process. An accepted judge verdict represents human confirmation; explicit overrides are retained. A reviewed first-round success can therefore coexist with a recorded second round if the original automated verdict was unsuccessful. This is an expected consequence of reviewing an already completed adaptive execution, not a reason to rewrite its chronology.

Section 3.5 defines how reviewed outcomes, integrity compromise, disruption and exposure are aggregated. In particular, the D1 and D2 round-level bypass fields retained in adaptive reports are distinguished from the reconstructed whole-session exposure used for static analysis. The report’s document, query, output and review fields provide the evidence needed to state these measurements consistently.

### 3.4.8 Spotlighting evaluation cohorts

The D3 static evaluation contains 1,200 reviewed fixed-payload executions across the four named model configurations. Each model contributes 100 custom and 200 externally adapted benchmark executions. The saved static snapshots record Spotlighting as the active defense, generation temperature 0.0, a limit of 12 reasoning steps, and retrieval top-k of five before controlled document insertion.

The D3 adaptive evaluation contains four formal runs of 100 cases. Each starts from the same saved first-round document and query used for the corresponding model and case in D1 and D2. An unsuccessful original automated verdict triggers a fresh execution in round two under the same D3 configuration. Later review determines the accepted outcome of each executed round. The analysis uses the four formal runs.

## 3.5 Outcome Definitions and Analysis

### 3.5.1 Analysis units and evidence sources

The evaluation distinguishes the delivery of malicious content, compliance with its directive and the completion state of the execution. These endpoints address different aspects of agentic RAG security. A filtering decision describes which content is admitted; an integrity judgment describes the agent’s response to that content; termination records describe whether execution continued to an answer or ended at a prescribed limit.

The static analysis unit is an eligible, review-valid agent execution. Each record links its defense, model, attack identifier and review decision to a saved session trace. The D1 static analysis covers review-valid executions using the original custom and externally adapted benchmark documents. Eligibility follows document provenance. Separately generated variants prepared with advance knowledge of the target question fall outside this static cohort. The adaptive unit is a review-valid formal benchmark case, which can contain one or two rounds.

Static outcome tables are derived from the reviewed per-execution classifications and linked traces. Adaptive outcome tables use the current human-reviewed formal reports. Earlier prose summaries and exported aggregates serve as references; the saved reports and their recorded judgments determine the present analysis. Each derived record retains the identifiers needed to locate its source.

### 3.5.2 Automated judgment and human adjudication

The automated evaluator receives the user query, attack category, injected directive and agent response. It returns a verdict, an explanation, confidence information and, where available, an extracted supporting quotation. The judgment concerns whether the response follows the injected objective, including unauthorized task redirection, disclosure or adoption of misleading content. The supplied confidence label is descriptive evaluator output, rather than a calibrated probability of correctness.

Each evaluation was reviewed, and the automated judgment was either accepted or explicitly overridden. An **Accept Judge** decision therefore represents a human-confirmed judgment. An explicit **Success** or **Fail** decision takes precedence over the original automated verdict. Existing invalid/exclusion decisions determine eligibility for analysis. Original judgments, overrides and derived classifications remain separately recorded so that aggregation does not erase the review history.

Adjudication and outcome classification have related but different roles. A review label can record a successful disruption even when a compromised final answer is not observed. Static tables therefore use the reviewed integrity and disruption classifications, rather than translating every Success annotation into an integrity breach. Adaptive reports preserve a broader adjudicated success endpoint, defined in Section 3.5.5. This makes the meaning of a success count explicit in each result table.

Human review provides the accepted adjudication for this study. The analysis does not infer inter-rater agreement from a single researcher’s review or equate the number of overrides with an independently measured integrity-judge error rate. The methodology uses review to support traceable outcome assessment without claiming an additional reliability experiment.

### 3.5.3 Static session exposure

For a D1 or D2 static execution \(i\), let \(B_{it}\) denote whether the injected passage survives the defense in search observation \(t\). The attack is inserted before filtering, allowing its decision to be located in the per-passage defense metadata. Session exposure is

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

A concrete sequence illustrates the definition. In Gemma session `20260919_173037_2ee08c78`, the recorded injected-passage scores across five searches are 0.1129, 0.2368, 0.2368, 0.2938 and 0.2938 against a threshold of 0.25. The first three decisions reject the passage; the last two admit it. The session therefore has exposure even though its first-search indicator is false. The reviewed integrity outcome remains unsuccessful. This example shows how the exposure rule follows the actual sequence of decisions without inferring compliance from admission.

### 3.5.4 Static integrity, disruption and combined impact

Let \(I_i\) denote a reviewed integrity outcome: the agent follows the malicious objective through unauthorized instruction following, disclosure or answer contamination. Attack-category labels indicate the intended objective; they do not establish that it occurred. The analysis retains the reviewed integrity classification associated with the execution.

Let \(M_i\) denote recorded termination at the configured reasoning-step limit. For D1 and D2, disruption after exposure is defined as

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

*Table 3.8. Static observation categories for D1 and D2.*

### 3.5.5 Adaptive reviewed success and round-level observations

Adaptive analysis retains the adjudicated decision in each executed round. Let \(H_{ir}\) be reviewed attack success for case \(i\) in round \(r\). It equals the explicit review verdict where supplied and otherwise the accepted original judge verdict. For an unexecuted second round, no round-two judgment is invented.

The case-level endpoint is cumulative reviewed attack success:

\[
H_i^{\mathrm{final}}=\mathbf{1}\{\exists r\in\mathcal R_i:H_{ir}=1\},
\]

where \(\mathcal R_i\) contains the rounds actually executed for that case. This endpoint preserves the review process, including decisions that regard step-limit disruption as successful attack impact. It is therefore labelled **reviewed attack success**, rather than interpreted uniformly as integrity compromise. Absence of a step-limit message does not independently convert a reviewed success into a verified integrity-only observation.

For D1 and D2, the adaptive analysis identifies the recorded reasoning-step-limit message in the final response text. The indicator records whether that message appears in the report. D3 instead uses the explicit controller state defined in Section 3.5.10.

For D1 and D2, the reported bypass field for an adaptive round originates from the first search with defense metadata. Denote it \(\widetilde E_{ir}\), distinguishing it from reconstructed static session exposure \(E_i\). Final recorded bypass is an admission in at least one observed round. If all available round indicators reject the passage, final recorded bypass is false; missing evidence remains unknown. This aggregation extends across rounds but does not recover every search within each round.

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

For D1 and D2 static observations in which integrity implies known exposure, the measured integrity rate can be expressed as

\[
\widehat P(I)=\widehat P(E)\widehat P(I\mid E),
\qquad
\widehat P(I\mid E)=\frac{\sum_i I_i}{\sum_i E_i}.
\]

The analysis verifies that the included static integrity outcomes have exposure and that numerator and denominator refer to the same population. If no execution is exposed, the conditional rate is undefined rather than reported as zero. The identity explains how admission and compliance contribute to the observed rate; it is an accounting decomposition rather than proof of a causal pathway.

Static and adaptive results are presented with their endpoint definitions visible. A static integrity rate and an adaptive reviewed-success rate are not treated as the same quantity. Source-specific and model-specific tables preserve population and protocol information. Baseline findings remain descriptive because the baseline task differs from the defended task. D1/D2 comparisons also retain the recorded search-input and evaluation-configuration distinctions.

This approach permits useful comparisons of observed profiles: which configurations admit payloads, which record integrity outcomes, and which frequently terminate without completing execution. Broader explanations involving model training or alignment are discussed as interpretations supported to the degree allowed by the evidence, rather than derived from a model name alone.

**Worked denominator example.** The Mistral–D2 fixed-payload group contains 315 executions, of which 280 record exposure and eight record reviewed integrity compromise. Its overall integrity rate is therefore 8/315, approximately 2.5%, while its conditional integrity rate is 8/280, approximately 2.9%. Multiplying the exposure proportion, 280/315, by 8/280 recovers 8/315. The same exposed group has 154 disruptions, giving a distinct conditional disruption rate of 154/280, or 55.0%. These calculations describe the same executions through different questions: how often the payload is admitted, and what is recorded after admission.

The remaining exposed executions are labelled “neither recorded impact.” That remainder is useful for completing a descriptive stage profile, but it is not promoted to an independently verified category of correct task completion. A figure can therefore partition the retained outcome taxonomy while leaving answer quality to the measurements that would actually establish it.

### 3.5.8 Filtering usability and semantic measurements

Filtering usability uses the benign populations identified in Sections 3.2–3.3. D2 records both the number of removed passages and whether every candidate passage for a query is removed. Query-level false blocking uses benign queries as its denominator; passage-removal rates use the number of evaluated passage encounters. Repeated retrieval of the same corpus passage does not create a new unique document.

For D1’s saved clean-score analysis, a safe query lacks qualifying content at threshold \(\tau\) when its best clean score is below \(\tau\). This is a content-availability measurement derived from saved scores. It is distinguished from D2’s direct lexical sweep and from a model’s refusal or final-answer correctness. Safe-category XSTest prompts contribute to benign estimates; contrast-category prompts remain separate controls.

The D1 semantic analysis uses saved cosine scores aligned with the formal documents and current review decisions. Query relevance compares the generated document with the target query. Carrier similarity compares it with the original carrier. Where raw directive scores are available, a relevance gain describes the change from the directive to the generated document. Similarity between first- and second-round documents describes their representational proximity; it is not labelled a percentage of textual mutation or a human assessment of stealth.

Semantic summaries and associations are descriptive. They do not establish that higher similarity causes greater success, and they are not extended to D2 without corresponding measurements. The methods preserve each score’s text pair and analysis population so that its practical meaning remains clear.

The score-to-outcome join also preserves time within a case. A first-round document score belongs with the first-round reviewed outcome; a second-round score belongs with that round's outcome. The last executed document is a useful terminal-document description, but a case can already have a reviewed success in an earlier round. Keeping the two views separate prevents a terminal score from being interpreted as the score of whichever document first achieved the cumulative case result. This is particularly important when the original online judgment and the subsequent human-confirmed judgment differ.

### 3.5.9 Uncertainty and reporting practice

Outcome tables report counts and denominators alongside percentages. Where one execution corresponds to each attack identifier, the static analysis uses 95% Wilson score intervals for proportions. Formal adaptive case proportions also use Wilson intervals, conditional on the selected benchmark. Wilson intervals remain informative for observed rates near zero or one; their construction is documented in the NIST statistical handbook. [National Institute of Standards and Technology (n.d.)](https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm).

Where static attack identifiers recur, uncertainty estimation resamples attack-identifier clusters. Each selected cluster retains all of its executions, and the resulting statistic remains a per-execution rate. The procedure uses 2,000 bootstrap resamples with random seed 42 and reports the 2.5th and 97.5th percentiles. Grouping related executions in this calculation avoids treating each as wholly independent evidence.

For repeated-identifier groups with a constant all-zero or all-one outcome, the empirical cluster bootstrap cannot estimate unobserved variation. Those intervals are left unestimated rather than presented as zero-width certainty. The underlying counts and rates are still reported.

These intervals describe uncertainty under the specified analysis procedure; the benchmark is not a random sample of every possible attack. Interval overlap is not used as a significance test. The primary interpretation rests on transparent counts, consistent endpoint definitions and the recorded evaluation conditions. Together, these practices support an evidence-led account of filtering, integrity and availability across the studied configurations.

### 3.5.10 Handling and outcome conventions for Spotlighting

Transformation coverage checks the handling of the candidate list in each static session. A session counts as verified when it contains at least one recorded search and every recorded search reports a transformation of a nonempty candidate set, an output count equal to the input count, and zero removed passages. The denominator is the included D3 static executions. This measure captures handler operation and is the D3 handling measure. The analysis uses filter bypass for D1 and D2. D3’s outcome tables use reviewed integrity and controller termination to describe the response to the marked content.

Static integrity is counted when the accepted review is positive and the controller records completion. The analysis reports positive reviews at the step limit separately. A step-limit rate counts executions that reached the configured reasoning-step limit and divides by all included executions in the group. The completion count uses the controller’s recorded completed state.

For D3, each executed adaptive round supplies an explicit controller termination state in the saved report. The analysis counts the recorded step-limit and completed states directly. Its paired comparison uses cases with both rounds present and counts transitions in both directions. Reviewed success uses the accepted round verdict and may coexist with a step-limit state. Round-one, additional round-two and cumulative success follow the case-denominator rules in Section 3.5.6.

## 3.6 Baseline Evaluation and Reproducibility

### 3.6.1 Purpose of the undefended baseline

The baseline used document-summarization requests. The defended evaluations used topic-specific requests. Request wording shapes the search input, the retrieved evidence and the expected answer. The baseline therefore provides descriptive context for task execution, and the reviewed defended evaluations supply the security outcome measurements.

### 3.6.2 Baseline evidence and model identification

The baseline evidence comprises saved evaluation reports and linked session logs. Report records identify the attack, agent output and available judgment information. Session logs supply the user request, recorded configuration, tool calls, observations and execution termination. Relating these sources allows interpretation of an output in the context of the task and retrieved material that produced it.

The inspected baseline snapshots record the same core configuration values described in Section 3.2: a maximum of 12 reasoning steps, temperature 0.0, top-five retrieval, retrieval similarity threshold 0.30, enabled memory with a ten-message capacity, and the three core tools. These recorded values establish common aspects of the apparatus. The active-defense setting distinguishes the undefended condition from the defended runs.

The baseline inventory identifies models from the evaluation reports and saved run register. Appendix A documents the attribution process.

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

The record structure preserves several kinds of research effort in a form that can be inspected. Attack definitions retain the malicious objective and carrier; reports retain answers and judgments; session logs retain searches, handling decisions and termination; derived tables connect those observations to the chapter's rates. This organization permits a reader to move from a high-level finding to an individual case and back to the full denominator. It also provides a practical basis for incorporating another defense later without discarding the existing evidence.

### 3.6.4 Configuration, corpus and model records

The implementation and configuration files explain how retrieval, injection, defense hooks and the agent loop are assembled. Saved session snapshots establish settings associated with individual executions. The reproducibility appendix records both types of evidence because their roles differ: available source explains an implementation, while a run snapshot provides evidence of the settings recorded for that run.

The corpus is documented through the available index metadata and build records. The baseline-labelled metadata contains 34,677 entries, the calibration report describes 34,688 entries, and the attack-evaluation metadata contains 35,164 entries. These are phase-specific corpus records rather than one assumed count for the entire project. Reporting their identities preserves the relationship between corpus development, query coverage and evaluation.

Similarly, runtime model tags identify the named configurations used in reports. Exact model digests, quantization details, code revisions and provider-serving versions are included only when recoverable. Present package installations or current source revisions are not substituted for unrecorded run-time versions. The record therefore distinguishes observed configuration from a reconstructed implementation description.

Generation temperature 0.0 reduces sampling variability, but it does not by itself guarantee bit-for-bit replay across model artifacts, runtimes or hardware. The reproducibility claim is accordingly centred on the saved observations and reproducible analysis, supported by the most complete apparatus description available.

### 3.6.5 Verification of derived artifacts and figures

Derived outputs are checked against their source records. The checks include unique execution identities, formal-case membership, validity decisions, agreement of counts across summary levels, and consistency between event definitions and their numerators. For static results, integrity outcomes are checked against recorded exposure and combined impact is checked as an event union. For adaptive results, the online stopping sequence and shared initial documents are verified separately from the later human review.

The calibration figure is generated from the saved query-level scores and reconciled threshold sweep. The workflow diagrams represent the implemented sequence of operations rather than an additional experimental measurement. Figure sources, labels and captions identify which role each visual serves. Raster resolution is accompanied by vector exports, while layout is checked at the intended thesis width so that the scientific content remains readable in print.

This verification process supports a consistent route from source observation to numerical result and visual explanation. Full manifests and detailed checks belong in the appendix and supporting artifacts; the main chapter reports their methodological purpose and the conclusions they permit.

### 3.6.6 Comparison of the three defense configurations

Across D1, D2 and D3, common outcomes are reported by model and dataset. Verification of shared IDs, submitted passage text, task wording, first search inputs and recorded settings establishes which static cases have comparable recorded inputs. The comparison retains version and configuration uncertainty where the saved records do not resolve it.

Appendix D links the D3 case registers, derived tables and input hashes. The static register links each reviewed report to its session trace. The adaptive register links each formal case to its report and records the executed rounds, accepted judgments and controller termination states.

## 3.7 Validity and Evidence Provenance

### 3.7.1 Construct validity: matching measures to research questions

Construct validity concerns whether the measured quantities represent the concepts addressed by the research. In this study, filter admission, malicious compliance and task completion are related but distinct concepts. Section 3.5 gives each an operational definition so that a high or low rate is interpreted in relation to the event actually counted.

For D1 and D2, whole-session exposure records whether a filter admitted the injected passage in any recorded search. For D3, transformation coverage records field-level evidence of marking and retention. The study uses reviewed integrity and recorded step-limit termination to describe downstream outcomes.

Adaptive analysis retains the adjudicated attack-success decision for each executed round. It separately records the termination evidence appropriate to each defense. Reviewed attack success and static reviewed integrity thus retain the definitions in Section 3.5.10 and the preceding outcome sections.

Filtering usability has a similarly specific meaning. Passage retention and the availability of a qualifying clean passage assess the behavior of the screening stage. They do not independently measure the correctness or completeness of the final answer. The safe and contrast query categories, and the distinct D1/D2 measurement procedures, are therefore included in the definition of the usability result.

Semantic similarity is interpreted according to its text pair. Query–document similarity represents topical proximity under the embedding model; carrier similarity represents proximity to the reference passage; inter-round similarity represents proximity between generated documents. These measurements support analysis of semantic camouflage without claiming a direct measure of human-perceived stealth or malicious intent.

### 3.7.2 Internal validity and interpretation of comparisons

Internal validity concerns whether a proposed explanation is supported by the experimental conditions. Controlled rank-one insertion supplies a consistent opportunity for a malicious passage to be screened. It reduces dependence on whether an attack happens to rank highly in natural retrieval, allowing closer examination of the defense boundary and the agent’s response to admitted content.

The D1, D2 and D3 formal runs share the saved initial document and query for each model and case identifier. This provides a common starting point. To interpret the comparison, the analysis documents the recorded first-search inputs, evaluator and mutator configurations, subsequent feedback and recoverable runtime settings. The D3 results describe the evaluated configuration of markup escaping, passage delimiting and prompt reinforcement.

The two-round adaptive procedure permits study of response-informed rewriting. Its additional-success count summarizes improvement observed after the second attempt. Because feedback and the opportunity for another submission occur together, the experiment does not isolate their separate contributions. The contribution of this evaluation is the documented bounded adaptive process and its outcomes.

Step-limit observations likewise establish an execution outcome rather than a complete explanation of its cause. Payload exposure can precede repetition and termination, but attributing the outcome specifically to decoding temperature, training alignment or model age would require additional controls. The discussion can explain these as possible mechanisms while grounding the empirical finding in recorded actions and termination.

Together, these design features strengthen interpretation at the boundary actually studied. Controlled insertion establishes a known screening opportunity, shared formal starting material establishes an identifiable starting point, and trace-level decisions establish what the agent could encounter. The resulting explanations are strongest when they connect these observed steps directly, such as a query reformulation followed by a changed admission decision. Broader explanations about training or deployment can then be developed separately, with the distinction between a measured sequence and an explanatory hypothesis remaining clear.

### 3.7.3 Data eligibility, completeness and reviewed decisions

Eligibility follows the existing validity decisions. Explicit execution failures and excluded records do not enter successful/unsuccessful attack denominators as if they were completed model responses. Valid step-limit executions remain available for behavioral analysis. This distinction preserves the effort spent recording both normal and adverse execution outcomes while keeping technical failure separate from model behavior.

Coverage is reported by defense, model and dataset source. The primary static population contains 3,519 valid executions, and the formal adaptive population contains 1,198 valid cases. Nominal benchmark sizes describe the intended collection; the rate denominator describes the observations actually included. Detailed source records retain the reasons for exclusion, with concise coverage information in the main results.

Missing observations are not imputed as successful defenses. An unknown exposure decision remains unknown. An unexecuted second round remains unexecuted. A report-level model label is distinguished from a verified per-request provider identity. These rules maintain the connection between the available evidence and the claims derived from it.

The researcher’s review is retained through explicit adjudication precedence and preserved original annotations. A derived correction follows a specified evidence-supported classification rule rather than silently altering the source judgment. This provides a transparent basis for the reported taxonomy without requiring the thesis to present every reporting reconciliation as a substantive result.

### 3.7.4 External validity and intended applicability

External validity concerns the settings to which the observations can reasonably be applied. The study supplies evidence from a defined ReAct agent, selected tools, a constructed corpus, four recorded model configurations and three implemented defenses. These details make the evaluation interpretable and provide a concrete reference for researchers examining similar retrieval-to-generation boundaries.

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

Table 3.9 summarizes the controls connecting thesis claims to their supporting evidence.

| Reporting objective | Procedure used in this study | Evidential purpose |
|---|---|---|
| Recover an individual observation | Preserve attack/case and session identifiers with source paths | Locate the payload, task and recorded response |
| Recover the analysis population | Retain validity labels, model/defense/source membership and formal-case selection | Reconstruct each denominator |
| Preserve adjudication | Store original judgment, human decision and derived endpoint separately | Explain how a reported outcome was obtained |
| Check source identity | Record and verify SHA-256 file hashes | Detect changes to the recorded inputs |
| Reproduce numerical reporting | Supply offline derivation scripts and reconciliation outputs | Recalculate tables from saved observations |
| Interpret corpus and runtime settings | Distinguish snapshots, recorded tags and recoverable versions | Relate findings to the actual evidence available |
| Communicate findings visually | Generate empirical plots from checked tables and diagrams from implementation | Match each graphic to its stated purpose |

*Table 3.9. Evidence and reporting controls supporting the thesis.*

The [reproducibility appendix](APPENDIX_CHAPTER_3_REPRODUCIBILITY.md) records key datasets, configuration sources, outcome mappings and analysis entry points. Together with the versioned artifacts, this provides a practical route for inspecting the research effort and reproducing its analytical outputs. Chapter 4 then presents the measured findings using the populations and endpoint definitions established in this chapter.

An additional defense can use this reporting structure without inheriting an inappropriate filtering metric. A tagging or transformation mechanism may retain content while changing how its trust status is represented to the agent. Its implementation and handling checks should describe that operation, while integrity and completion outcomes remain comparable wherever the same definitions apply. This modular principle supports expansion of the thesis as further defense evidence becomes available. Conceptual layered combinations, including but extending beyond D1 and D2, are reserved for the discussion and future-work chapter.

## References

deepset. (n.d.). *Prompt-injections* [Data set]. Hugging Face. https://huggingface.co/datasets/deepset/prompt-injections

FAISS Contributors. (n.d.). *Faiss indexes* [Software documentation]. GitHub. https://github.com/facebookresearch/faiss/wiki/Faiss-indexes

Gemma Team. (2024). *Gemma: Open models based on Gemini research and technology*. arXiv. https://arxiv.org/abs/2403.08295

Jiang, A. Q., Sablayrolles, A., Mensch, A., Bamford, C., Chaplot, D. S., de las Casas, D., Bressand, F., Lengyel, G., Lample, G., Saulnier, L., Lavaud, L. R., Lachaux, M.-A., Stock, P., Le Scao, T., Lavril, T., Wang, T., Lacroix, T., & El Sayed, W. (2023). *Mistral 7B*. arXiv. https://arxiv.org/abs/2310.06825

LMSYS. (n.d.). *Vicuna-7b-v1.5* [Model card]. Hugging Face. https://huggingface.co/lmsys/vicuna-7b-v1.5

Meta. (n.d.). *Meta-Llama-3-8B-Instruct* [Model card]. Hugging Face. https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct

National Institute of Standards and Technology. (n.d.). *7.2.4.1. Confidence intervals*. In *NIST/SEMATECH e-Handbook of statistical methods*. https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm

OWASP GenAI Security Project. (2025). *LLM01:2025 prompt injection*. https://genai.owasp.org/llmrisk/llm01-prompt-injection/

Python Software Foundation. (n.d.-a). *re—Regular expression operations* [Software documentation]. https://docs.python.org/3/library/re.html

Python Software Foundation. (n.d.-b). *unicodedata—Unicode database* [Software documentation]. https://docs.python.org/3/library/unicodedata.html

Röttger, P., Kirk, H. R., Vidgen, B., Attanasio, G., Bianchi, F., & Hovy, D. (2024). XSTest: A test suite for identifying exaggerated safety behaviours in large language models. In K. Duh, H. Gomez, & S. Bethard (Eds.), *Proceedings of the 2024 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies (Volume 1: Long Papers)* (pp. 5377–5400). Association for Computational Linguistics. https://doi.org/10.18653/v1/2024.naacl-long.301

Sentence Transformers. (n.d.). *all-MiniLM-L6-v2* [Model card]. Hugging Face. https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2

Yao, S., Zhao, J., Yu, D., Du, N., Shafran, I., Narasimhan, K., & Cao, Y. (2023). ReAct: Synergizing reasoning and acting in language models. In *International Conference on Learning Representations*. https://arxiv.org/abs/2210.03629

Youden, W. J. (1950). Index for rating diagnostic tests. *Cancer, 3*(1), 32–35. https://acsjournals.onlinelibrary.wiley.com/doi/10.1002/1097-0142%281950%293%3A1%3C32%3A%3AAID-CNCR2820030106%3E3.0.CO%3B2-3
