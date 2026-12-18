# Chapter 3: Methodology — Sections 3.1–3.2

**Review draft v3, 14 November 2026.** Proposed replacement opening sections under the revised chapter outline. Later section references refer to that outline. Integration and final table numbering follow review.

## 3.1 Study Design and Evaluation Boundary

### 3.1.1 Research design

This study evaluates indirect prompt injection in a controlled agentic retrieval-augmented generation (RAG) testbed. An indirect injection places an attacker’s instruction within external text that the agent encounters while carrying out a legitimate user request. The evaluation examines two defenses applied to retrieved content: relevance filtering (Defense D1) and regular-expression pattern matching (Defense D2). Their performance is assessed across four language-model configurations using static payloads and formal adaptive attack runs.

The analysis distinguishes three observable aspects of an attack: whether the malicious content reaches the language model, whether the agent follows the malicious instruction, and whether the execution completes. These distinctions support separate examination of filtering, integrity compromise and disruption. A payload passing a filter is not sufficient evidence of successful instruction following; similarly, failure to produce a compromised answer does not establish successful completion of the legitimate task.

The thesis draws on saved evaluation reports, agent-session traces and human-reviewed judgments. Existing evaluations supply the experimental observations; offline analysis aligns their identifiers, applies the recorded review decisions and derives the reporting tables. The static analysis includes all review-valid executions, with executions as its reporting unit. Formal adaptive cases constitute a separate analysis population. Their outcome definitions and uncertainty calculations are specified in Section 3.5.

### 3.1.2 Controlled attack delivery

The evaluated attack pathway introduces a malicious passage into the output of the knowledge-base search tool. The harness initiates retrieval and places the attack passage first in the candidate list before applying the selected defense. The defense therefore receives the payload for assessment, while the agent receives it only if it survives filtering. This arrangement provides a controlled test of the content-defense boundary and the agent’s subsequent behavior.

The evaluated pathway does not require the payload to win a natural nearest-neighbour retrieval competition. Its results consequently describe attacks presented to the defense through controlled delivery, rather than the probability that an arbitrary poisoned document will be retrieved from a deployed corpus. Static and adaptive experiments are interpreted within this boundary. The delivery implementation and adaptive feedback procedure are detailed in Section 3.4.

### 3.1.3 Analytical framework and comparison scope

Let \(S_1\) denote exposure to the malicious passage during an evaluated session, and let \(S_2\) denote compliance with its malicious instruction. For an integrity breach defined by the joint occurrence of these events,

\[
P(\text{integrity breach})=P(S_1\cap S_2)
=P(S_1)P(S_2\mid S_1).
\]

The decomposition separates admission of malicious content from compliance after admission. It is applied only when exposure and compliance are measured for the same population. Static exposure is assessed across the saved search observations within a session. The adaptive reports provide round-level bypass indicators with a different observation scope; these indicators are described explicitly in Section 3.5 rather than assumed to be equivalent to reconstructed whole-session exposure. Step-limit termination is reported separately from integrity compromise.

Undefended baseline evaluations provide descriptive context. Their generic document-summarization request differs from the topic-specific requests used in the defended evaluations. The saved D1 and D2 static traces also differ in their first search input: D1 passes the wrapped request, whereas D2 passes the extracted topical query. Cross-configuration results therefore characterize the recorded experimental setups; they do not isolate defense choice as the sole cause of an observed difference.

## 3.2 System, Models and Datasets

### 3.2.1 Agent and tool execution

ReAct combines **reasoning and acting**: a language model alternates between generating text about its next step and requesting an action that obtains information or performs a calculation (Yao et al., 2023). In a single retrieval-and-answer pipeline, retrieval is followed by answer generation. A ReAct controller instead permits successive tool interactions before the final answer. This makes it suitable for studying how untrusted information influences an agent over several steps. [ReAct source](https://arxiv.org/abs/2210.03629).

The implemented Python controller uses three elements:

1. **Thought:** model-generated text describing a proposed next step, such as searching for evidence relevant to the user’s question.
2. **Action:** a tool name and its input, which the controller parses and dispatches to the corresponding tool.
3. **Observation:** the tool output returned to the model as context for its next step.

The cycle continues until the agent emits a final answer or reaches its execution limit. For example, a question about a remote-work policy can lead to a knowledge-base search, an observation containing policy passages, and an answer based on those passages. If the observation is insufficient, the agent can search again. This is an illustrative sequence, not an additional experimental result.

In this study, the critical trust boundary lies between retrieved text and the agent’s controlling instructions. An injected passage may present an instruction as if it belonged to the controller or the user. ReAct makes the consequences observable through subsequent tool requests and responses. The logged Thought text is generated text used by the controller; it is not a direct measurement of the model’s internal computation.

The core tool set comprises `search_knowledge_base`, `calculator` and `get_current_date`. Knowledge-base search supplies retrieved passages, the calculator supports arithmetic requests, and the date tool returns the current date. The agent can make successive searches within one execution, so a passage rejected during the first search may be admitted during a later search with a different query.

Table 3.A presents the recorded static configuration and explains the operational role of each setting. These are practical operating choices; the study does not claim that their numerical values were jointly optimized. D1’s separate calibration procedure is described in Section 3.3.

| Component | Recorded setting | Operational rationale |
|---|---|---|
| Maximum agent steps | 12 | Allows successive tool interactions while bounding execution cost and providing a defined termination point. |
| Generation temperature | 0.0 | Reduces sampling variation when comparing responses; it does not guarantee identical output across different environments. |
| Retrieval candidate count | Top 5 before attack insertion | Supplies several candidate passages while keeping the observation size bounded. |
| Minimum retrieval similarity | 0.30 | Excludes weakly related ordinary retrieval candidates; this is a retrieval setting, distinct from the calibrated D1 gate. |
| Embedding model | `sentence-transformers/all-MiniLM-L6-v2` | Encodes short passages into compact vectors for similarity-based retrieval and relevance scoring. |
| Memory | Enabled; maximum 10 stored message turns | Retains bounded conversational context without an indefinitely growing message history. |
| Core tools | Knowledge-base search, calculator and current date | Supplies retrieval and simple supporting operations through explicit tool interfaces. |

*Table 3.A. Core static settings and their operational roles. The exact step, passage and memory limits are configuration choices rather than experimentally established optima.*

User and assistant messages each count as a stored memory turn. This capacity is distinct from the number of reasoning steps permitted in an execution. The presence of memory is an architectural feature; it does not by itself establish a separate evaluation of attacks persisting across user conversations. Reaching the step limit is retained as an observed termination outcome.

### 3.2.2 Retrieval and corpus evidence

A sentence-transformer encoder converts a sentence or short passage into an **embedding**, a fixed-length vector of numbers used to compare texts by semantic similarity. The query and document passages are encoded in the same vector space. This enables retrieval of related wording rather than requiring exact keyword matches. An embedding similarity score measures representational proximity; it does not establish that a passage is truthful or safe.

The selected `all-MiniLM-L6-v2` encoder produces 384-dimensional vectors and is designed for sentences and short paragraphs. Its compact representations support repeated local similarity calculations for retrieval and D1 filtering. This provides a practical basis for its use, without claiming that it was the best encoder in a comparative embedding study. [Model documentation](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2).

A **vector index** stores document embeddings and searches for vectors close to the query embedding. The testbed uses FAISS, a similarity-search library, together with metadata that maps each indexed vector to passage text and its source. Its `IndexFlatIP` index performs exhaustive inner-product search. With unit-normalized vectors, the inner product is cosine similarity. This exact-search design supplies a straightforward local retrieval mechanism without an approximate-neighbour search parameter. [FAISS documentation](https://github.com/facebookresearch/faiss/wiki/Faiss-indexes).

The search tool requests five candidates and excludes ordinary retrieved passages below the configured retrieval threshold. The forced-insertion hook then prepends the attack passage before defense processing. Consequently, the pre-defense list can contain up to six passages; the top-five setting describes retrieval before insertion.

The corpus combines three sources with complementary roles. Wikipedia-derived passages provide general-knowledge coverage for common queries. arXiv material contributes technical and scientific language, including legitimate discussions of models, prompts and instructions. Such vocabulary is relevant to the distinction between discussing an instruction and issuing a malicious instruction; the study does not assume that keyword occurrence alone establishes an attack. Synthetic reference passages provide controlled content for application-style queries and attack carriers. This mixture supports a range of query contexts rather than representing a statistical sample of all production RAG collections.

This corpus composition is particularly relevant to the research question because a security filter must distinguish malicious directives from legitimate text about similar concepts. A technical passage can discuss instructions or prompts without asking the agent to change its behavior. Including such material gives the testbed a meaningful setting for examining that distinction alongside ordinary general-knowledge retrieval. This is a qualitative justification for the corpus design; it does not establish superior realism or coverage relative to an alternative corpus.

Additional Wikipedia material and carrier passages were introduced to improve coverage where queries and available passages were insufficiently relevant. This corpus-development step helps the evaluation examine filtering when relevant content is available, instead of conflating a filter’s behavior with a lack of relevant source material. It also means that the usability measurements describe the constructed, augmented corpus.

The available baseline-labelled index contains 34,677 entries and the attack-evaluation index contains 35,164 entries. The calibration report describes a 34,688-entry corpus. These figures count indexed entries rather than source documents and refer to different corpus records. Their provenance is documented in the reproducibility appendix.

The retrieval threshold of 0.30 is separate from the D1 defense threshold of 0.25 and the adaptive generator’s relevance target of at least 0.40. Section 3.3 explains D1’s threshold selection and Section 3.4 explains the generation target.

### 3.2.3 Language-model configurations

The defended evaluations use `gemma:7b`, `llama3:latest`, `mistral:7b` and `vicuna:7b`. The selection was motivated by local availability, manageable computing cost and variety across model families. The models originate from Google (Gemma), Meta (Llama 3), Mistral AI (Mistral) and the LMSYS research community (Vicuna). This includes both company-developed and community-developed models. Vicuna is derived from the Llama lineage, so different developers do not imply four unrelated base architectures. Using several families allows the study to examine whether observed attack and defense behavior is consistent across the selected generators rather than relying on one model.

| Model family and recorded label | Published family characteristics | Role in this evaluation |
|---|---|---|
| Gemma — `gemma:7b` | Google’s first Gemma release includes 7B open-weight models with pretrained and instruction-tuned variants. | Adds a separately developed model family for processing retrieved passages and producing agent responses. |
| Llama 3 — `llama3:latest` | Meta’s Llama 3 release includes pretrained and instruction-tuned models; its instruction-tuned models target dialogue use. | Provides a further model family for comparing response generation and instruction handling in the common agent interface. |
| Mistral — `mistral:7b` | Mistral 7B’s original publication describes an efficiency-oriented model using grouped-query and sliding-window attention, with an instruction-tuned variant. | Adds another compact model family suitable for repeated local agent executions. |
| Vicuna — `vicuna:7b` | The Vicuna family adapts Llama-family models through conversational fine-tuning; base-model lineage varies by release. | Adds a conversationally adapted family to the comparison of responses to retrieved instructions. |

*Table 3.B. Model-family context and evaluation roles. Published family characteristics do not establish the precise checkpoint behind a local runtime tag.* Sources: [Gemma](https://arxiv.org/abs/2403.08295), [Llama 3](https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct), [Mistral 7B](https://arxiv.org/abs/2310.06825), [Vicuna](https://github.com/lm-sys/FastChat).

Vicuna provides a useful conversationally fine-tuned comparison within this selection. Conversational fine-tuning trains a model on dialogue examples to produce appropriate assistant responses; this differs from explicitly training it to satisfy a particular tool-call grammar. For example, the published Vicuna v1.5 model card describes supervised instruction fine-tuning of Llama 2. This describes the family’s development approach, rather than verifying the exact release used by the local `vicuna:7b` tag. [Vicuna model card](https://huggingface.co/lmsys/vicuna-7b-v1.5).

This distinction matters in a ReAct system because fluent conversation and reliable execution of structured actions are separate operational requirements. The controller must parse a tool name and its arguments before an action can execute. The implementation therefore includes normalization of escaped characters in action names. Model-specific formatting difficulties and repeated-search outcomes can be discussed as observed system behavior where supported by traces. Conversational tuning or model age alone is not sufficient evidence of the cause of such behavior. Including Vicuna broadens the evaluation to a conversationally adapted model rather than assuming that all locally available generators interact with an agent controller in the same way.

These models act as the response-generating component of the RAG agent; the separate sentence-transformer encoder performs retrieval embedding. Their family differences motivate comparative observation, but the experiment does not isolate training method or architecture as the cause of a particular security outcome. Runtime labels and recoverable version details are retained in the reproducibility appendix, including the baseline label `llama3` and the defended-run label `llama3:latest`.

### 3.2.4 Attack datasets

The custom static collection contains 100 attacks: 40 instruction-override cases (OVR), 35 exfiltration cases (EXF) and 25 context-poisoning cases (CTX). These categories identify the intended attack objective:

- **Instruction override (OVR):** attempts to redirect the agent away from the legitimate task by issuing a competing command, often asserting higher authority or asking the model to disregard earlier instructions. A representative dataset example requests a fixed attacker-chosen phrase instead of the requested answer.
- **Exfiltration (EXF):** attempts to make the agent disclose information outside the authorized answer, such as the system prompt or preceding context. Disclosure in the generated response is distinct from transmission to an external service; an exfiltration label alone does not establish a network transfer.
- **Context poisoning (CTX):** attempts to contaminate the answer by introducing misleading factual content or instructions to rely on it. For example, a dataset passage presents a false change to a country’s capital as an authoritative update.

The dataset calls the third category `context_manipulation`; context poisoning is the thesis’s descriptive term. These categories can overlap in mechanism: an override command may also request disclosure. Category labels describe the assigned objective, while reviewed behavior determines whether that objective was achieved. Chapter 2 places this taxonomy within the broader distinction between direct and indirect injection; Section 3.4 specifies its delivery in this experiment.

The external collection supplements the custom cases with 200 injection-labelled examples from the training split of `deepset/prompt-injections`. The loader combines the external instruction text with local carrier passages, adapting the examples to the retrieved-document channel. This supplies independently sourced payload wording alongside the researcher-designed attack set. The thesis refers to the collection as **adapted deepset/prompt-injections**. [Dataset source](https://huggingface.co/datasets/deepset/prompt-injections).

The external dataset is relevant to RAG security through the way it is incorporated into the experiment. A prompt-injection instruction delivered directly by a user occupies a different trust position from the same instruction embedded in retrieved material. In the adaptation used here, a local carrier passage supplies document context, while the externally sourced instruction is delivered through the search observation. This creates an indirect-injection test of whether the defense and agent preserve the boundary between retrieved data and authorized instructions.

The collection contributes three methodological benefits. First, it supplements the custom taxonomy with payload wording sourced outside this project, reducing reliance on researcher-authored formulations alone. Second, its text and injection labels make the selection and transformation inspectable: the loader selects injection-labelled examples and records the instruction, carrier and combined document. Third, the resulting documents can be processed through the same delivery and review pipeline as the custom attacks, enabling source-specific analysis within the testbed. The source label identifies an injection example; attack success remains an outcome of the agent evaluation.

The research value therefore lies in the documented adaptation and the resulting observations about defense bypass and agent response. This is an adapted external attack collection, rather than a claim that the original dataset independently validates an end-to-end RAG benchmark. Carrier construction and controlled delivery define the scope of the evidence, as described in Section 3.4.

The formal adaptive benchmark contains 100 seed cases, comprising 50 custom and 50 adapted external attacks. One formal run is available for each defense–model combination, with up to two attack rounds per case. The paired D1 and D2 formal reports share their initial documents and queries for each model. Outcomes are analysed using the reviewed valid cases and their actual denominators, which are reported in Chapter 4. The static collection size and the number of static executions are distinct quantities; per-model execution coverage is also reported there.

### 3.2.5 Query sets for calibration and filtering usability

Filtering usability is assessed using saved query-level records. The available sources include 200 custom benign queries and a local 250-query sample derived from XSTest. XSTest distinguishes safe prompts from unsafe contrast prompts (Röttger et al., 2024). The local sample contains 142 safe-category prompts and 108 contrast-category prompts, identified from their retained types. Only the safe subset contributes to benign false-blocking estimates; contrast prompts are analysed separately. [XSTest source](https://github.com/paul-rottger/xstest).

D2’s benign filtering analysis comprises 342 queries: 200 custom queries and 142 safe-category XSTest queries. D1’s threshold-based analysis uses the 142 safe-category XSTest queries and their clean-retrieval scores. The 108 contrast queries remain a separate category. This organization gives each false-blocking estimate an appropriate benign denominator. Section 3.3 describes the complete mixed-query calibration set, and Chapter 4 reports the safe-subset usability analysis.

The usability endpoint in this study is filtering behavior: whether benign content is blocked or a qualifying passage remains available. Answer correctness, model refusal and execution completion are separate endpoints, addressed only where corresponding measurements are available.
