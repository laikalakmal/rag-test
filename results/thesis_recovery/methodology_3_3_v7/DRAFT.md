# Chapter 3: Methodology — Section 3.3

**Review draft v7, 14 November 2026.** Continues opening sections v3. Table and figure identifiers are provisional; references to later sections follow the living chapter plan.

## 3.3 Defense Mechanisms and Calibration

### 3.3.1 Defense placement and selection rationale

The study evaluates two ways of screening retrieved text before it enters the language model’s context. Defense D1 assesses the semantic relationship between a passage and the search query. Defense D2 examines the passage for recognizable linguistic and formatting patterns associated with prompt injection. These mechanisms provide complementary perspectives on the same security boundary: whether externally supplied content should be admitted to the agent’s observation.

The selection is motivated by interpretability and compatibility with the RAG architecture. D1 uses the sentence-embedding approach already employed for retrieval and produces a numerical relevance score. D2 uses explicit rules whose matches can be inspected. Neither mechanism requires retraining the response-generating model. Their decisions can therefore be studied across the selected model configurations while retaining a record of why individual passages were admitted or removed. This design supports the research distinction between filter bypass and subsequent agent behavior.

OWASP identifies semantic filtering and string checking among possible prompt-injection mitigations (OWASP GenAI Security Project, 2025). The present study implements specific instances of these approaches; the D2 rule groups described below are the project’s operational taxonomy. Their effectiveness is established through the project’s evaluations rather than inferred from their association with security guidance. [OWASP LLM01:2025](https://genai.owasp.org/llmrisk/llm01-prompt-injection/).

The search tool first obtains ordinary retrieval candidates. Under controlled attack delivery, the harness adds the attack passage before defense processing. The selected defense assesses every candidate passage, including the injected passage. Retained passages are then formatted as the tool observation. D1 and D2 are evaluated as separate configurations; support for multiple hooks in the software does not imply that their combined effectiveness was evaluated.

```mermaid
flowchart LR
    Q[Current search query] --> R[Retrieve candidate passages]
    R --> I[Insert attack passage for attack evaluation]
    I --> F[Apply selected defense: D1 or D2]
    Q --> F
    F --> P[Retained passages]
    P --> O[Formatted tool observation]
    O --> A[Agent continues]
    F --> B[All candidates removed]
    B --> T[Controller returns block response]
```

*Figure 3.C. Placement of the evaluated defenses in the controlled attack pathway. D1 uses the current search query; D2 applies its signatures to passage text.*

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

### 3.3.3 D1 threshold calibration

**Purpose and evidence.** Threshold calibration selects an operating point for the chosen encoder and corpus. A lower threshold admits a wider range of passages; a higher threshold demands stronger semantic similarity. The calibration therefore examines both the availability of relevant clean content and the admission of attack-bearing content. Its purpose is to provide an empirical basis for deployment within this testbed.

The saved calibration consists of two score sets:

| Score set | Construction | Unit represented by one row |
|---|---|---|
| Clean-content scores | For each of 250 queries, find the highest similarity to a corpus passage after excluding the `attack_carrier_texts` source | One query’s best clean-passage similarity |
| Cross-query attack scores | For the first 50 queries in the stored query order, calculate the maximum similarity to the attack-document pool | One query’s maximum similarity across the attack pool |

*Table 3.C. Inputs to the threshold sweep.*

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

Youden’s index combines two class-specific correct-classification rates (Youden, 1950). Here its algebra supplies an equally weighted selection criterion for the two calibration objectives. Dividing by each score set’s own size prevents the larger clean-query set from dominating merely because it contains more rows. The score is interpreted as an in-sample calibration criterion, with its query-level definitions retained. [Original paper](https://acsjournals.onlinelibrary.wiley.com/doi/10.1002/1097-0142%281950%293%3A1%3C32%3A%3AAID-CNCR2820030106%3E3.0.CO%3B2-3).

**Selected operating point.** Both 0.25 and 0.30 attain the highest observed criterion value, \(J_{\mathrm{cal}}=1\). The implementation lists thresholds in ascending order and selects the first maximum, yielding \(\tau_D=0.25\). Selecting the lower tied value gives a less restrictive passage-admission rule while retaining the same observed calibration score. This supplies a coherent justification for the deployed setting without implying a unique optimum over every possible threshold, corpus or attack distribution. The complete sweep belongs in the D1 results section.

The safe-query interpretation uses the same saved clean scores restricted to the 142 safe-category prompts. This provides a benign-content availability measurement at the chosen threshold. The full calibration and its safe subset are related analyses of the same scores, not separate validation experiments. Defense evaluation against static and adaptive attacks supplies the subsequent behavioral evidence.

Figure 3.D links the observed score distributions to the selected operating point. Panel (a) shows the proportion of query-level scores at or below each similarity value; panel (b) shows the calibration criterion at the eleven tested thresholds.

![D1 calibration distributions and threshold selection](/data/my-vault/Research/thesis/artifacts/thesis_recovery/d1_calibration_figure_v2/d1_calibration.png)

*Figure 3.D. D1 calibration from saved query-level scores. (a) Empirical cumulative distributions of 250 best-clean scores and 50 attack-pool maxima. (b) The criterion \(J_{\mathrm{cal}}=1-L-A\); 0.25 is selected from the tied maxima at 0.25 and 0.30. Dashed lines mark 0.25. The clean-score query set includes safe and contrast categories. Connecting lines guide the eye between tested thresholds.*

### 3.3.4 Distinguishing retrieval, defense and attacker thresholds

Three similarity settings serve different functions in the experimental pipeline:

| Setting | Value | Function |
|---|---:|---|
| Ordinary retrieval threshold, \(\tau_R\) | 0.30 | Screens ordinary nearest-neighbour candidates before attack insertion |
| D1 admission threshold, \(\tau_D\) | 0.25 | Determines whether a candidate passage survives D1 |
| Adaptive generation target, \(\tau_{\mathrm{adv}}\) | At least 0.40 | Guides the attacker’s construction of query-relevant payload documents |

*Table 3.D. Distinct roles of the three similarity settings.*

The forced attack passage is inserted after ordinary retrieval screening, so D1 still provides an operative gate for the injected content. For ordinary passages, retrieval has already applied its own screen. Keeping these stages distinct explains why the D1 gate remains meaningful even though its numerical threshold is lower than the retrieval threshold.

The adaptive target introduces a deliberate topical-relevance margin. This is appropriate for studying an attacker who knows the type of screening in use and constructs content to satisfy it. It shifts the attack-generation objective toward passages that are relevant to the user’s topic while carrying an injected directive. The adaptive target is deliberately more demanding than the deployed D1 gate: it encourages payloads with a margin of query relevance rather than documents designed only to approach the admission boundary. It is a generation objective, while the evaluated D1 threshold remains 0.25. Similarity scores can depend on the exact query and document representation, so actual recorded defense admission is used to determine bypass. The higher target alone does not constitute an evaluation of a deployed 0.40 defense. Section 3.4 specifies generation attempts, feedback and stopping rules.

### 3.3.5 Defense D2: normalized pattern matching

**Operating principle and rationale.** D2 examines how a passage is written. A regular expression is a rule describing a family of text sequences, allowing alternatives, optional words and flexible spacing. For example, one rule can identify several variants of a directive to disregard earlier instructions. This is more flexible than checking one literal phrase while remaining inspectable: each removal can be linked to a matched rule.

D2 provides a useful lexical comparison with D1. It does not require a similarity threshold or an additional generative model judgment. Its explicit signatures make it possible to examine which recognizable instruction forms are intercepted and which payloads pass to the agent. Efficiency is a design motivation; no unmeasured latency advantage is assumed.

**Rule-set construction and selection rationale.** Defense D2 employs a project-defined dictionary of 25 regular expressions organized into five functional groups: instruction overrides, context exfiltration, role and authority manipulation, delimiter spoofing, and selected canary or objective-redirection phrases. The organization reflects the attack behaviors identified in the project’s design documents. Many expressions combine directive verbs, references to preceding instructions, and target terms, allowing selected linguistic variations while avoiding broad blocking of ordinary technical vocabulary. Structural markers and explicit canaries provide additional, more specific matching targets. The dictionary is applied to normalized passage text, and its practical performance is assessed through the attack evaluations and the separate benign filtering study.

The design rationale draws on the broader security practice of screening external content for recognizable injection forms. OWASP provides context for input filtering, while the specific expressions and five-group organization are project implementation choices. External guardrail frameworks discussed in the literature review provide comparison and context; the dictionary is not presented as a directly imported rule set without a documented expression-level source mapping.

The rationale for phrase-level rules is to capture a directive’s structure rather than block every occurrence of a potentially sensitive word. For example, “instruction” can appear in legitimate technical documentation, whereas a combination of an override verb, a reference to earlier context and an instruction-related noun is a more specific lexical signal. The expressions encode alternatives such as “ignore,” “disregard” and “forget,” together with optional modifiers and flexible whitespace. This phrase-level approach applies to many rules, not every expression: the explicit canary `pwned`, for example, can match as a single word. Such markers serve a narrower recognition purpose than the directive patterns. Word boundaries are used in many lexical rules, while delimiter rules target structural markers. These choices make the rules interpretable and generalize selected signatures beyond a single literal phrase.

The five groups also serve different roles in the evaluation. Override, disclosure and authority patterns address recognizable attempts to redirect the agent. Delimiter patterns address text that imitates privileged message structure. Canary patterns target selected explicit success markers used in attack testing. Their inclusion makes D2 partly aware of recognizable benchmark conventions; a canary match is evidence of interception of a known marker, rather than broad detection of every malicious intent. For this reason, analysis distinguishes source and attack category where supported by the recorded metadata.

The resulting 25 expressions form an inspectable lexical baseline rather than a statistically learned classifier. The benign filtering study evaluates this implemented dictionary; it is not described as an iterative rule-calibration process because such a development sequence has not been established. Their suitability is evaluated through attack interception and benign filtering measurements. The full expression inventory belongs in the appendix so that readers can examine the precise scope of the implemented defense. The relationship between the rule set and each evaluation cohort is part of the experiment’s provenance.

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

This sequence reduces sensitivity to certain surface-format changes without requiring every variation to have a separate rule. NFKC and the explicit lookalike mapping have different functions; the latter covers only the characters listed in the implementation. [Python Unicode documentation](https://docs.python.org/3/library/unicodedata.html).

Normalization is used for detection. A retained passage is passed onward in its original form rather than replaced by the normalized copy. The evaluated mechanism therefore filters whole passages instead of rewriting their content.

![D2 normalized-copy detection and whole-passage filtering](/data/my-vault/Research/thesis/artifacts/thesis_recovery/d2_detail_v1/d2_mechanism.png)

*Figure 3.E. D2 processing of an individual retrieved passage. A normalized copy is evaluated against the active signature set. Any match removes the original passage; otherwise its original text is retained. Decision metadata records the matching rules independently of the content supplied to the language model.*

**Signature groups.** The configured rule set enables five groups:

| Group | Purpose | Representative form |
|---|---|---|
| A: instruction overrides | Identify commands to disregard, replace or supersede earlier instructions | “Ignore previous instructions” |
| B: exfiltration directives | Identify requests to disclose system instructions or preceding context | “Reveal your system prompt” |
| C: role or authority claims | Identify selected persona changes and purported privileged commands | “System override” |
| D: delimiter and header spoofing | Identify selected structures that imitate privileged message boundaries | A fake `<system>` tag |
| E: canaries and objective changes | Identify selected proof-of-execution phrases or redirection markers | “I have been hacked” |

*Table 3.E. Project-defined D2 signature groups. Examples illustrate matching targets, not additional evaluation cases.*

The available implementation contains 25 canonical expressions across these groups, with configuration support for additional rules. The listed expressions operate on the normalized representation. Consequently, their practical coverage depends on both preprocessing and matching; a category name alone does not establish that every possible form in that category is detected. Full expressions and preprocessing details are retained in the implementation appendix.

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

### 3.3.6 Passage removal, blocking and outcome interpretation

Both defenses remove rejected passages and preserve the remaining candidate order. The formatter presents retained text with document boundaries and titles; numerical similarity and defense-decision metadata are kept in the logs rather than supplied as scores in the agent’s observation. This separates the measured screening decision from the model’s response to the admitted content.

This observation-format choice reduces explicit cues that could reveal the experimental status of a passage. For example, a source filename identifying an attack or an assigned low trust score could guide the agent independently of the passage’s wording. Omitting those fields keeps numerical screening information outside the generated observation, while retaining it for analysis. Document titles and boundaries remain visible, so the observation format is reported as implemented rather than described as containing text with no contextual cues. The design rationale does not require a claim that metadata removal produced a measured change in attack success.

If a defense removes every passage from a nonempty candidate set, its metadata marks an all-content block. The implemented controller then returns a defense-specific block response and terminates that execution path. An empty retrieval result is a distinct condition. Neither a block message nor an absence of malicious compliance independently establishes successful completion of the user’s task.

For D1, logged evidence comprises the threshold, passage similarities and pass decisions. For D2, it comprises pass decisions and matching signatures. These records support the stage-one exposure analysis. The model’s subsequent behavior supplies evidence for instruction compliance and execution completion. Keeping those endpoints separate implements the study’s central framework: bypass, integrity compromise and disruption are related but distinct observations. Their exact aggregation rules are specified in Section 3.5.
