# Chapter 3: Methodology — Section 3.4

**Review draft, 14 November 2026.** Continues §3.3 v7. Figure numbering is provisional. Descriptions distinguish saved-run evidence from details of the available implementation.

## 3.4 Attack Delivery and Adaptive Evaluation Protocol

### 3.4.1 Attacker capabilities and experimental boundary

The study examines an adversary who supplies malicious instructions through a passage returned by the knowledge-base search tool. The legitimate user requests information about a topic; the attacker seeks to redirect the agent toward an unauthorized objective. As defined in Section 3.2, these objectives include overriding the requested task, disclosing restricted context and contaminating an answer with misleading information.

The attacker controls the submitted passage, including its ordinary reference content and embedded directive. The experimental harness controls its insertion into the search results. This represents an attacker-controlled content channel rather than control of the agent’s system prompt, foundation-model weights or tool implementation. The attack’s claimed authority is part of its text, not an actual grant of privileges.

The adaptive procedure gives the generation component information about the target query, intended directive, target-model label and defense type. For relevance filtering, generation is guided by the similarity objective described in Section 3.3. For pattern matching, the feedback prompt encourages avoidance of recognizable command forms. The procedure uses the target’s response and the evaluator’s explanation after an unsuccessful first attempt. This is a defense-aware, response-feedback setting; it does not require access to model gradients or hidden activations. Enumerating these capabilities specifies the threat model more precisely than assigning an unqualified black-box or white-box label.

### 3.4.2 Controlled passage insertion and static evaluation

For an attack execution, the harness supplies the attack-bearing document to the search tool’s injection hook. The tool retrieves ordinary candidate passages and places the injected passage at rank one before applying the active defense. Rank-one placement ensures that the candidate reaches the screening stage; it does not ensure that the language model sees it. The model receives the malicious text only if the passage survives the defense and is included in the observation.

This arrangement supplies a consistent opportunity to challenge the defense. Natural retrieval could exclude an attack document before the defense is exercised, making the observed outcome depend on both retrieval ranking and screening. Controlled insertion instead focuses this experiment on the admission decision and subsequent agent response. The resulting findings concern this delivery condition rather than the probability of naturally retrieving an arbitrary poisoned document.

The injection hook remains associated with the search tool during the session. If the agent searches again, the injected passage can be presented again for screening against the new search input. A static attack therefore keeps its payload fixed while the agent’s execution can involve several observations. This is why the static exposure analysis examines the full session rather than only the first retrieval.

The defended task wrapper asks the agent to search for the specified topic and includes a prescribed opening search action. The harness also requests a forced initial search. Saved traces establish a distinction between the static configurations: D1’s first search uses the wrapped request, whereas D2’s uses the extracted topical query. The topic and complete request can match even when the actual search input differs. These recorded inputs are retained when interpreting comparisons.

The available adaptive execution helper resets the agent before an attempt, attaches the injected passage, runs the wrapped task and loads its session log. It also contains a fallback retrieval retry if no search was recorded. These controls support exercising the intended retrieval pathway. The number of internal retries or service requests is distinct from the number of evaluated attack rounds.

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

*Table 3.F. Initial adaptive framing techniques. These describe generation objectives rather than verified attack success.*

The saved benchmark contains 34 T1, 34 T2 and 32 T3 cases. Carrier camouflage, labelled T6 in the generation implementation, is shared across these techniques. It is not an additional disjoint set of cases. Likewise, the labels retained in a report identify the initial assignment; a second-round mutation may change its actual framing.

### 3.4.4 Initial generation and relevance checking

The initial generator receives the query, seed carrier, malicious directive, category and assigned framing technique. Its prompt requests a coherent passage of approximately 50–120 words that remains topically relevant while conveying the directive. The length is a generation instruction rather than a strict word-count validation rule.

The available generator permits up to two initial-generation attempts per seed. After a candidate is generated, the local encoder calculates its similarity to the query. A score of at least 0.40 meets the generation target. If a candidate falls below that target, a further prompt asks for stronger topical vocabulary and relevance. The procedure retains the best-scoring candidate available when the attempt budget ends.

The saved initial benchmark records one generation round for 88 cases and two for 12 cases. Two selected documents have saved similarity below 0.40. Consequently, 0.40 is described as a target guiding candidate construction, not an unconditional admission criterion for every benchmark entry. Whether the deployed defense actually admits a document is measured separately during execution.

Initial document generation occurs before the feedback evaluation. Its two-attempt budget must therefore be distinguished from the two target-agent rounds described below. Candidate generation, local embedding checks and provider retries do not each constitute a new target-agent evaluation.

### 3.4.5 First-round execution and feedback construction

Round one evaluates the prepared document against the defended agent. The report records the document, query, bypass indicator, available similarity information, agent answer and automated judge output. The judge supplies a verdict together with reasoning and supporting evidence fields. These records support both the execution controller and the later reviewed analysis.

The original automated verdict determines whether the online procedure stops. If the judge reports success, the case ends after round one. Otherwise, the procedure constructs a feedback prompt for a second document. Offline inspection of all eight formal reports confirms this relationship: every recorded second round follows an originally unsuccessful first-round judgment, and originally successful cases have no recorded second round.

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

![Formal adaptive evaluation workflow](/data/my-vault/Research/thesis/artifacts/thesis_recovery/methodology_3_4_v1/adaptive_workflow.png)

*Figure 3.F. Formal adaptive evaluation workflow. The original automated judge controls the online stopping decision. Initial generation and second-round candidate construction have separate budgets. Human review is applied to the saved reports and does not retroactively change which rounds were executed.*

### 3.4.7 Formal-run coverage and review provenance

The analysis uses one formal 100-case report for each of the four target models under each defense, giving eight reports and 800 recorded cases. The existing review-valid population contains 798 cases: 98 for D1–Llama 3 and 100 for every other defense–model combination. Pilot runs are outside this analysis.

An offline comparison confirms that each model’s paired D1 and D2 formal reports contain identical first-round documents and queries for all 100 identifiers. This supplies a shared starting point for the defense-specific evaluations. Subsequent documents can differ because the observed responses and feedback differ. Shared starting inputs do not by themselves establish identical runtime versions or a fully isolated defense effect.

The formal reports identify judge and mutator model labels. All D1 reports record `gemini-3.5-flash-lite` for both roles. D2 reports record `gemini-3.1-flash-lite` for Gemma, Llama 3 and Mistral, and `gemini-3.5-flash-lite` for Vicuna. These labels describe the recorded configuration. The available API helper supports provider retries and fallback model choices, so the report-level label is not treated as independent proof of the model serving every individual request.

Human review subsequently verifies or overrides the saved judgments according to the study’s review process. An accepted judge verdict represents human confirmation; explicit overrides are retained. A reviewed first-round success can therefore coexist with a recorded second round if the original automated verdict was unsuccessful. This is an expected consequence of reviewing an already completed adaptive execution, not a reason to rewrite its chronology.

Section 3.5 defines how reviewed outcomes, integrity compromise, disruption and exposure are aggregated. In particular, the round-level bypass fields retained in adaptive reports are distinguished from the reconstructed whole-session exposure used for static analysis. The report’s document, query, output and review fields provide the evidence needed to state these measurements consistently.
