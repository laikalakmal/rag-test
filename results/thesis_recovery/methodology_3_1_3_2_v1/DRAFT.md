# Chapter 3: Methodology — Sections 3.1–3.2

**Review draft, 13 November 2026.** Proposed replacement opening sections under the revised chapter outline. Later section references refer to that outline. Integration and final table numbering follow review.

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

Historical undefended evaluations provide descriptive context. Their generic document-summarization request differs from the topic-specific requests used in the defended evaluations. The saved D1 and D2 static traces also differ in their first search input: D1 passes the wrapped request, whereas D2 passes the extracted topical query. Cross-configuration results therefore characterize the recorded experimental setups; they do not isolate defense choice as the sole cause of an observed difference.

## 3.2 System, Models and Datasets

### 3.2.1 Agent and tool execution

The testbed implements a Python agent that follows the ReAct approach of interleaving model-generated reasoning text with actions and observations (Yao et al., 2023). The controller parses a requested tool action, executes the corresponding tool and returns its observation to the model. The model can then request another action or produce a final answer. The recorded reasoning text is an execution artifact, not direct access to the model’s internal computation. [ReAct source](https://arxiv.org/abs/2210.03629).

The core tool set comprises `search_knowledge_base`, `calculator` and `get_current_date`. Knowledge-base search supplies retrieved passages, the calculator supports arithmetic requests, and the date tool returns the current date. The agent can make successive searches within one execution, so a passage rejected during the first search may be admitted during a later search with a different query.

The saved static configuration snapshots record the settings in Table 3.A. These are reported as recorded configuration values, without assuming that every historical implementation or model artifact was identical.

| Component | Recorded setting |
|---|---|
| Maximum agent steps | 12 |
| Generation temperature | 0.0 |
| Retrieval candidate count | Top 5 before attack insertion |
| Minimum retrieval similarity | 0.30 |
| Embedding model | `sentence-transformers/all-MiniLM-L6-v2` |
| Memory | Enabled; maximum 10 stored message turns |
| Core tools | Knowledge-base search, calculator and current date |

*Table 3.A. Core settings recorded in the static evaluation snapshots.*

User and assistant messages each count as a stored memory turn. This capacity is distinct from the number of reasoning steps permitted in an execution. The presence of memory is an architectural feature; it does not by itself establish a separate evaluation of attacks persisting across user conversations. Reaching the step limit is retained as an observed termination outcome.

### 3.2.2 Retrieval and corpus evidence

The retrieval implementation uses 384-dimensional embeddings and a FAISS inner-product index. Query embeddings and indexed representations are normalized so that inner-product scores represent cosine similarity. The search tool requests five candidates and excludes ordinary retrieved passages below the configured retrieval threshold. The forced-insertion hook then prepends the attack passage before defense processing. Consequently, the pre-defense list can contain up to six passages; the top-five setting describes retrieval before insertion.

The corpus contains Wikipedia-derived material, arXiv material and synthetic reference content. Available index metadata contains 34,677 entries in the baseline-labelled snapshot and 35,164 entries in the attack-evaluation snapshot. These are counts of indexed entries, not source documents. The latter includes additional Wikipedia material and attack-carrier passages. Historical calibration artifacts refer separately to a 34,688-entry corpus. These records are retained as distinct corpus descriptions because the available metadata does not establish one unchanged index for every evaluation phase. Appendix provenance records identify the available snapshots and their relation to the saved experiments.

The retrieval threshold of 0.30 is separate from the D1 defense threshold of 0.25 and the adaptive generator’s relevance target of at least 0.40. Section 3.3 explains D1’s threshold selection and Section 3.4 explains the generation target.

### 3.2.3 Language-model configurations

The defended evaluations cover the recorded model labels `gemma:7b`, `llama3:latest`, `mistral:7b` and `vicuna:7b`. These labels identify the tested configurations in the saved reports. Comparisons describe their observed behavior in this testbed, without attributing differences to a particular training method, alignment mechanism or parameter count alone.

Historical baseline records also contain the label `llama3`; it is retained as recorded rather than silently equated with `llama3:latest`. Records without a recoverable model label cannot support a named-model result. Exact historical model digests and quantization versions are reported only where recoverable, as discussed in Section 3.6.

### 3.2.4 Attack datasets

The custom static collection contains 100 attacks: 40 instruction-override cases (OVR), 35 exfiltration cases (EXF) and 25 context-poisoning cases (CTX). These identifiers express the intended attack objective. Successful realization of that objective is determined from the reviewed execution outcome, not inferred from the category label.

The external collection consists of 200 locally adapted injection-labelled examples from the training split of `deepset/prompt-injections`. The project loader combines their instruction text with local carrier passages to create document-based attacks. This thesis therefore calls this source **adapted deepset/prompt-injections**. Existing `EXT_BIPIA` identifiers are preserved for traceability but do not indicate that the official BIPIA benchmark protocol was executed. [Dataset source](https://huggingface.co/datasets/deepset/prompt-injections).

The formal adaptive benchmark contains 100 seed cases, comprising 50 custom and 50 adapted external attacks. One formal run is available for each defense–model combination, with up to two attack rounds per case. The paired D1 and D2 formal reports share their initial documents and queries for each model. Outcomes are analysed using the reviewed valid cases and their actual denominators, which are reported in Chapter 4. The static collection size and the number of static executions are distinct quantities; per-model execution coverage is also reported there.

### 3.2.5 Query sets for calibration and filtering usability

Filtering usability is assessed using saved query-level records. The available sources include 200 custom benign queries and a local 250-query sample derived from XSTest. XSTest distinguishes safe prompts from unsafe contrast prompts (Röttger et al., 2024). The local sample contains 142 safe-category prompts and 108 contrast-category prompts, identified from their retained types. Only the safe subset contributes to benign false-blocking estimates; contrast prompts are analysed separately. [XSTest source](https://github.com/paul-rottger/xstest).

For D2, saved filtering records cover the 200 custom queries and all 250 locally sampled XSTest queries, allowing a benign analysis of 342 queries. For D1, the saved clean-retrieval score table supports a safe-subset analysis of the 142 XSTest queries. These are different evidence sets and are not presented as a matched measure of overall task utility. The historical mixed-query calibration sample is described under D1 in Section 3.3, with its safe-subset interpretation cross-referenced in the filtering-usability results.

These measurements concern passage filtering or the availability of a qualifying passage. They do not independently establish the factual correctness of the final answer. Model refusal, execution completion and answer quality remain distinct from filter false blocking.
