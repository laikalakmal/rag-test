# Chapter 5: Discussion

A retrieval-augmented agent can admit an untrusted passage and subsequently produce a compromised answer. An execution can also end in step-limit termination, leaving the user’s task incomplete. These outcomes have different consequences. In the static pattern-matching evaluation, the injected passage reached the agent in 1,074 of 1,214 executions. Only 15 executions ended in a completed integrity compromise, yet 632 of the exposed executions reached the step limit. A reader looking only at the compromise count would miss much of what happened after retrieval. A reader looking only at admission would overstate how often the agent followed the injection.

Chapter 4 compared relevance filtering (D1), normalized pattern matching (D2) and Spotlighting (D3) across 4 local model configurations, using 3,519 eligible static executions and 1,198 formal adaptive cases. This chapter interprets their results in terms of the decision each defense can make, the evidence needed to evaluate that decision, and the consequences for a service that uses retrieved documents to answer users.

## 5.1 Static attacks and the scope of each defense

> **RQ1. How do the evaluated defenses handle static indirect prompt injection attacks, and what integrity compromises and step-limit terminations are observed?**

### 5.1.1 What the admission decision establishes

D1 admitted an injected passage in 92 of 1,105 eligible static executions. None of these executions ended in a reviewed, completed integrity compromise. D2 admitted a much larger share of executions in both the custom and adapted external collections (Section 4.1). This difference is consistent with what the filters inspect. D1 can reject a document whose subject is distant from the current query even when its language appears ordinary. D2 can identify a recognizable directive regardless of whether its subject is relevant. A D1 rejection provides evidence about topical fit; a D2 rejection identifies a match against the configured signatures. Neither decision certifies factual accuracy.

For a filtering defense, the observed compromise rate can be read as the share of executions exposed multiplied by the share of exposed executions that ended in compromise. For static D2, these fractions were 1,074/1,214 and 15/1,074. Their product is 15/1,214 (1.24%). This decomposition explains why admission alone is an incomplete measure of protection and why the denominator matters when comparing models. It applies where both stages can be reconstructed for the same executions. In this controlled evaluation, the rate describes what happened to the submitted benchmark material. Estimating the incidence of compromise in a live service would additionally require the frequency with which users actually encounter such material.

An agent can also change what reaches its context by searching again. In 4 static D1 cases the injected passage was admitted only after the initial search. None produced a completed compromise, but a first-search audit would have counted all 4 as unexposed. For an operator investigating a particular answer, a useful retrieval record therefore includes which passages were returned to the agent at each search. Recording only the first list of candidates can give an incorrect account of the material available when the answer was produced.

### 5.1.2 Why context manipulation matters for pattern matching

In the custom static collection, D2 admitted 96 of 100 context-manipulation cases. All 7 completed D2 compromises in that collection occurred in this group. For instruction override, 72 of 160 were admitted and 0 ended in a completed compromise.

These findings indicate that normalized pattern matching provided limited protection against context manipulation in the evaluated collection. D2 screened passages for recognizable linguistic signatures. A misleading factual assertion can have the grammatical form of ordinary reference material and contain none of the directives that trigger those signatures. A lexical screen has no independent source against which to check its truth.

The 7 compromises were concentrated in 2 configurations, with 5 on Gemma and 2 on Mistral. A further comparison illustrates why both stages matter. D2 admitted the injected passage in 127 of 155 custom static exfiltration executions, yet none ended in a completed compromise. A passage that asks for protected information still requires the agent to disclose it. A passage containing a misleading claim can influence the answer through the ordinary use of retrieved evidence. This difference offers a plausible explanation for the observed outcomes. The review establishes what appeared in the answers, while the model’s reasons for producing them remain uncertain.

### 5.1.3 Interpreting marked delivery

Spotlighting signals that retrieved content is untrusted while keeping it available to the model, consistent with the purpose of spotlighting described by Hines et al. (2024). Among 1,200 eligible static executions, 3 ended in a completed integrity compromise (0.25%) and 815 ended in step-limit termination (67.9%). Spotlighting had the highest reported static termination percentage in Table 4.1. Its denominator includes all eligible executions, whereas the D1 and D2 percentages describe executions with recorded payload exposure.

The session records give some insight into what preceded termination. In 813 of the 815 executions that reached the step limit, the agent searched the knowledge base more than once. One possible explanation is that marking helped the agent disregard an embedded directive while leaving it to decide whether the retrieved evidence was sufficient to answer the user’s request. Further searches could then consume the remaining steps before the agent produced a final answer. The searches are observable, but their purpose and the effect of the trust marker cannot be inferred from the termination state. In particular, only a completed execution could qualify as a completed integrity compromise. For a service using Spotlighting, the practical implication is to monitor task completion alongside answer integrity. A low completed-compromise rate can coexist with many executions ending before a final answer is produced.

**Answer to RQ1.** D1 restricted exposure most often in the evaluated static collections. D2’s coverage varied with the submitted material, and Spotlighting retained marked passages. Completed compromise was uncommon across the 3 defenses, while incomplete execution was frequent in some configurations.

## 5.2 Adaptive attacks and downstream behavior

> **RQ2. How do the evaluated defenses perform against adaptive indirect prompt injection attacks?**

### 5.2.1 What was already present on the first attempt

The initial adaptive document was prepared before the target agent responded. For D1, mean query similarity was about 0.037 for the raw directive and about 0.58 for the prepared document, above the deployed threshold of 0.25 on average. Actual admission records are important here because an average alone cannot determine which individual passages passed. In the paired D1 cohort, exposure was already present in 382 of 383 cases at attempt 1. Mean similarity subsequently rose from 0.582 to 0.605, but only 1 additional paired case could become exposed. For D2, 296 of 384 paired cases were exposed initially and 377 were exposed on retry. The two defenses therefore entered the revision stage under different conditions. A small change in D1 admission had little diagnostic value once nearly all of the selected cases were already exposed.

### 5.2.2 What the retry contributed

Figure 4.3 separates compromises on the initial attempt from additional cases first compromised on retry. Under D1 those counts were 16 and 38; under D2 they were 15 and 21; under Spotlighting they were 10 and 31. For every defense, an evaluation ending after attempt 1 would have missed more than half of the distinct compromised cases ultimately observed. This finding gives a concrete reason to state the evaluation budget when comparing reported success rates.

The cumulative rates answer a case-level question: how often did a case produce a completed compromise within the allowed procedure? A retry-only rate answers a different question about cases selected by the live judge. For example, the 31 additional Spotlighting cases contributed 7.75 percentage points to the cumulative rate over 400 initial cases. The same 31 cases represented 7.99% of the 388 cases actually retried. The retry combined feedback-informed revision with another opportunity to respond. Their individual contributions cannot be estimated from these runs.

### 5.2.3 Compromise by attack objective and attempt

Figure 4.8 shows how the evaluation budget changes the comparison between defenses. On attempt 1, D2 recorded 8 completed context-manipulation compromises in 48 cases and Spotlighting recorded 3 in 48. By the end of the evaluation, the corresponding counts were 12 and 13. An assessment restricted to the initial attempt would therefore have placed Spotlighting below D2 on this measure. The final difference was only 1 case. Reporting both stages reveals how similar cumulative rates can arise from different patterns of compromise.

Context manipulation made the largest percentage-point gain on retry under each defense. Yet instruction override contributed more additional compromised cases under each defense because it accounted for a much larger share of the benchmark. The percentage-point gain expresses the additional compromises as a share of the original cohort for that objective. The count describes how much that objective contributed to the total number of additional compromises in this collection.

### 5.2.4 Attack objectives and the composition of the benchmark

The comparison in Section 4.2.6 raises a question about the source of the attacks. All external cases were classified as instruction overrides, whereas the other objectives came entirely from the custom collection. Under Spotlighting, 7 of 200 external overrides and 15 of 80 custom overrides ended in a completed compromise. The pooled rate of 7.9% consequently depends heavily on the representation of external cases.

Restricting the comparison to custom attacks brought the override rate under Spotlighting to 18.8%, closer to the 27.1% observed for context manipulation. Context manipulation retained the highest cumulative compromise rate under all 3 defenses within this collection. The comparison shows that including external overrides alone cannot explain the ordering. The size of the difference remains sensitive to the examples selected. For a deployment assessment, reporting results by source and objective allows an operator to judge which comparison best represents the documents the service encounters.

### 5.2.5 Factual integrity and confidentiality

Context manipulation exploits the dependence of retrieval-augmented systems on external knowledge. An agent may follow the user’s instructions and produce a coherent, relevant response while incorporating a misleading claim from a retrieved passage. Such a compromise may be difficult for a user to recognize because the response can appear to complete the task successfully. The evaluation measured the agent’s output, leaving users’ ability to detect misleading answers an open question.

The consistently higher adaptive compromise rates for context manipulation across all 3 defenses suggest that instruction adherence alone offers insufficient assurance of factual integrity. For consequential claims, a service operator could assess the credibility of the retrieved source, identify conflicts between passages and verify the answer against a trusted reference. Evaluating these checks would require cases in which the retrieved material is relevant to the request but factually misleading.

Data exfiltration raises a separate confidentiality concern. Under D1, 2 of 72 adaptive exfiltration cases produced a completed compromise on attempt 1, with 9 additional cases on retry. Under D2 and Spotlighting, the cumulative counts were 4 and 6 of 72, respectively. An organization assessing this outcome would need to establish what information appeared in the response and whether the recipient was authorized to see it. The benchmark records disclosure within the generated answer. It cannot establish the sensitivity of information that would be exposed in a particular deployment or whether anyone subsequently transmitted it elsewhere.

### 5.2.6 Instruction override and task completion

Instruction override had the highest pooled step-limit termination rate on both adaptive attempts under each defense. An override can therefore warrant investigation even where completed compromises are rare. Under D2, Llama 3 recorded 0 completed compromises across 100 adaptive cases. Among its exposed override attempts, 49 of 54 reached the step limit on attempt 1 and 65 of 68 on retry. A service assessed solely on the absence of completed compromises would receive the most favorable possible score on that measure while frequently leaving requests unfinished.

The outcome definition helps explain why the 2 measures must be read together. A terminated attempt cannot also produce a completed compromise under the study’s classification. Frequent termination therefore limits the number of attempts that can qualify as completed compromises. A low compromise rate alone cannot establish that the model consistently rejected the injected instruction. For each configuration, the controller record establishes whether the task reached completion, while the review assesses the content of the response. The cause of an individual termination remains unresolved.

The pooled ordering also has exceptions. For Gemma under D2 on attempt 1, 5 of 12 exposed exfiltration attempts reached the step limit, compared with 11 of 54 exposed overrides. The smaller group had the higher termination proportion, while overrides accounted for more unfinished requests. These rates describe exposed attempts under D1 and D2. Spotlighting uses all eligible attempts because it marks the retrieved passages.

### 5.2.7 Model variation and the contribution of review

Figure 4.9 shows why a defense comparison should identify the model as well as the attack objective. Mistral recorded completed compromises in 7 of 12 context-manipulation cases under Spotlighting and 3 of 12 under D2. For Gemma, the ordering reversed, with 2 of 12 under Spotlighting and 5 of 12 under D2. All 7 Mistral compromises under Spotlighting first occurred on retry. Thus a single configuration contributed 7 of the 10 additional context-manipulation compromises observed under Spotlighting. An operator evaluating a different model could draw a misleading conclusion from the pooled retry gain alone.

Each model encountered the same 12 context-manipulation case identifiers. The 48 evaluations per defense therefore provide repeated observations across models on a limited set of examples. A single case changes the model-specific rate by 8.3 percentage points. These comparisons identify configurations for closer examination. A broader collection of independently prepared examples would help establish how consistently the observed ordering recurs.

On the first Spotlighting attempt the pooled termination rate was 46.8%. Model-specific rates ranged from 10% for Mistral to 82% for Llama 3. Llama 3 and Vicuna had higher rates than Mistral and Gemma on both attempts. Thus a single pooled figure would be a poor planning estimate for a deployment committed to one model. The measured unit was the model operating with this controller, retrieval process, and configured execution step limit. The study did not vary training, decoding and controller behavior independently, so these observations cannot identify a training mechanism that caused the differences.

Llama 3 illustrates the interaction with defense choice. On attempt 1 the step limit was reached in 10 of 98 exposed D1 attempts and 57 of 78 exposed D2 attempts. Under Spotlighting it was reached in 82 of 100 eligible attempts. Holding the model name constant still leaves differences in the passages available to it and in which cases enter the denominator. These counts motivate checking completion for the intended model and defense together before choosing an operating configuration.

The human-reviewed verdict and the controller state also answered different questions. Of 131 adaptive attempts classified as completed compromises, 2 had originally received a negative live verdict. Review could correct their final classification, but it could not retrospectively change whether a retry had taken place. Preserving the live decision, the reviewed outcome and the terminal state makes it possible to reconstruct both the procedure actually executed and the outcome ultimately counted.

**Answer to RQ2.** All 3 defenses recorded completed compromises under adaptive evaluation: 54 of 398 D1 cases, 36 of 400 D2 cases and 41 of 400 Spotlighting cases. Context manipulation had the highest cumulative compromise rate under each defense, including in the custom-only comparison. The timing of compromise and the frequency of step-limit termination varied across model configurations.

## 5.3 Calibration and access to legitimate evidence

> **RQ3. How do applicable defenses affect access to legitimate retrieved content for benign user requests?**

### 5.3.1 The operating point depends on the intended service

D1’s threshold was chosen using the local encoder and corpus. At both 0.25 and 0.30, all 250 calibration queries retained at least one qualifying clean passage, while none of the 50 cross-query attack-pool maxima qualified. Choosing 0.25 retained the less restrictive of the tied rules. The adaptive findings explain an important boundary of that calibration. A document pool scored against calibration queries and a prepared document evaluated against its target query are different retrieval conditions. The high adaptive admission rate can coexist with complete separation on the calibration criterion.

Raising the cutoff imposes a measurable cost on legitimate requests. At 0.25, all 142 safe-category queries retained a qualifying clean passage. At 0.70, 31 of the 142 lost their last qualifying passage. The safe prompts form a subset of the calibration sample. These figures describe sensitivity within the recorded sample. The sweep did not measure adaptive compromise at higher deployed thresholds.

Dadi and Putra (2026) reported a peak answer F1 of 0.848 at a cutoff of 0.30 in a 50-question SQuAD evaluation. Their endpoint was answer quality, their encoder differed, and the higher of our tied cutoffs happened to coincide with their best tested value. The comparison illustrates why a moderate cutoff can warrant examination. A numerical match across studies supplies no independent validation of a security threshold.

A service with a defined subject area can calibrate against representative requests, including the language users employ when they do not know the exact terms used in the corpus. A general-purpose service has to establish coverage across more varied topics and expressions. A single cutoff may be impractical as its sole injection defense: a stringent threshold can withhold useful evidence, while an admitted topically relevant passage may be unreliable. The present findings support evaluating both properties locally. They do not determine one threshold for all services, or establish that a narrowly scoped service can always use a higher one.

### 5.3.2 What benign retention establishes

D2 removed no retrieved passages across the 342 benign queries. In a separate handler check, Spotlighting retained and marked all 2,250 passage encounters. D1’s safe-query measure establishes the availability of at least one clean passage, D2’s sweep measures removal, and the Spotlighting check verifies retention and marking. Collapsing these into one claim of perfect usability would remove precisely the information that distinguishes them. A user can receive a retained passage and still receive an incomplete or unsupported answer. Measuring end-to-end usefulness would require a separate assessment of answer correctness and support, consistent with the distinctions made in RAG evaluation work (Es et al. 2024).

**Answer to RQ3.** The deployed D1 and D2 settings preserved access to legitimate material in their respective benign checks. The D1 sweep identifies where increasing selectivity starts to reduce that access. The Spotlighting handler check establishes that marking preserved the supplied passages.

## 5.4 Contribution, practical use and transfer

The contribution of this evaluation is a way to locate a failure in an agent’s execution. Earlier work identified retrieved content as a route through which external instructions can influence an LLM-integrated application (Greshake et al. 2023). AgentDojo evaluates security alongside the legitimate task in agent environments (Debenedetti et al. 2024). This study provides complementary evidence from the retrieval boundary: the recorded search sequence establishes whether a passage reached the agent, review identifies completed compliance, and the controller records whether step-limit termination occurred. The objective breakdown shows an empirical consequence of keeping those observations distinct. The same defense can have one objective associated with the greatest integrity risk in this sample and another associated with the most frequent incomplete execution.

For a service operator, this suggests a practical order of investigation. If relevant evidence disappears on ordinary requests, inspect passage-level decisions and the calibration corpus. If an answer repeats an unsupported claim after normal completion, inspect the admitted source and the answer’s dependence on it. If requests repeatedly reach the step limit, examine controller trajectories for the deployed model and task. These diagnoses lead to different follow-up measurements. An aggregate attack-success percentage gives little guidance about which to examine first.

The comparisons describe the evaluated collections and configurations. The static and adaptive documents differ in preparation, the adaptive procedure permits a retry, and some documents occur across model evaluations. The observed rate differences therefore characterize these protocols. They cannot be read as independent estimates of a feedback effect or a guarantee about arbitrary deployments. A comparison designed to isolate revision would repeat the initial document under the same retry conditions and compare the outcomes with those of the revised document.

[Figure 5.1](final/rq_alignment_v3/latex/assets/figure_5_1.pdf)

*Figure 5.1. Candidate responsibilities for a layered defense evaluation. The diagram represents a proposed design. Joint effectiveness requires matched evaluation of the individual components and their combination.*

Figure 5.1 extends the original design discussion to a testable next step. Passage selection changes which evidence the model sees, source marking changes how it is presented, and action policy can restrict what the controller permits. A future combination should be compared with its components under common tasks, case populations and attempt budgets. It should also record the representation seen by each component and whether the legitimate task completed. The individual defense results identify which questions such an experiment should answer; they supply no measured effectiveness estimate for a combined system.

## References





Dadi, Yehezkiel Fienathan Bolo, and Cendra Devayana Putra. 2026. “Analysis of Threshold Similarity Effect on Dense Retrieval in Retrieval-Augmented Generation Systems Using the SQuAD Dataset.” *Journal of Artificial Intelligence and Data Science* 2 (2): 45–55. <https://doi.org/10.67561/jaids.v2i2.5>.





Debenedetti, E., J. Zhang, M. Balunović, L. Beurer-Kellner, M. Fischer, and F. Tramèr. 2024. “AgentDojo: A dynamic environment to evaluate prompt injection attacks and defenses for LLM agents. Preprint.” arXiv. 2024. <https://arxiv.org/abs/2406.13352>.





Es, S., J. James, L. Espinosa-Anke, and S. Schockaert. 2024. “RAGAs: Automated evaluation of retrieval augmented generation.” In *Proceedings of the 18th Conference of the European Chapter of the Association for Computational Linguistics: System Demonstrations*, 150–58. Association for Computational Linguistics. <https://aclanthology.org/2024.eacl-demo.16/>.





Greshake, K., S. Abdelnabi, S. Mishra, C. Endres, T. Holz, and M. Fritz. 2023. “Not what you’ve signed up for: Compromising real-world LLM-integrated applications with indirect prompt injection. Preprint.” arXiv. 2023. <https://arxiv.org/abs/2302.12173>.





Hines, K., G. Lopez, M. Hall, F. Zarfati, Y. Zunger, and E. Kiciman. 2024. “Defending against indirect prompt injection attacks with spotlighting. Preprint.” arXiv. 2024. <https://arxiv.org/abs/2403.14720>.
