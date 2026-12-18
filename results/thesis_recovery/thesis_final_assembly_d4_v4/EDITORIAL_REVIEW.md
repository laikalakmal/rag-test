# Editorial review of the D4 thesis

Reviewed on 30 November 2026. Page numbers refer to the printed numbers in the 206-page edition. The review covers the six chapters, supporting appendices and the working draft index. The entries below are proposed edits. [Reviewed PDF](/data/my-vault/Research/thesis/final/d4_v4/Agentic_RAG_Thesis_D4.pdf) · [Working draft index](/data/my-vault/Research/thesis/MAIN_CHAPTERS_INDEX.md)

## Cut or condense

| Priority | Location | Proposed edit |
|---|---|---|
| High | §4.2.2, p. 79 and §5.2.2, p. 111 | Cut the example about a baseline judge discussing the capital of France, the second listing of model counts and the repeated defense of the baseline’s usefulness. Give the table the counts and use one short paragraph to explain the baseline’s descriptive role. Preserve the example and coverage details in Appendix B.1. |
| High | §§1.3.1, 5.2.2 and 6.1.2, pp. 7, 111, 132 | Remove the explanation of the Llama 3 naming convention from the Introduction and the two remaining references to recovered metadata in the Discussion and Conclusion. The configuration list, Table 4.2 and Appendix A.7 supply the label, counts and attribution. |
| High | §§5.3.1 and 6.1.3, pp. 112, 132 | Cut the repeated full recount of the 35 Mistral–D1 cases in the Discussion and Conclusion. Use one sentence in the Discussion about the relationship between document preparation and the observed outcomes. Use §4.3.3 for the counts and Appendix B for the records. |
| High | §§3.2.2, 3.6.4 and 5.8.3, pp. 36–37, 70, 126 | Merge the two explanations of corpus augmentation in §3.2.2. One sentence can explain the use of additional reference material to improve query coverage. Put the three snapshot sizes and their phase assignments in Appendix A.2 and cite it once. |
| High | §§4.1.1, 4.5.2 and 4.6.4, pp. 76–77, 100, 104–105 | Consolidate pilot and eligibility explanations. Use Table 4.1 for the 98-case D1–Llama 3 denominator and Chapter 3 for formal-cohort eligibility. Put the record-level D4 adjudication detail in Appendix D. Keep a short explanation of the original judge’s role in determining which cases received a second round. |
| High | §§4.6.2–4.6.3, p. 103 | Move the per-model static-to-adaptive parent-overlap counts from the synthesis to the existing table in Appendix B.6. Keep one sentence about partial overlap and a separate sentence identifying the different outcome definitions. Trim the long second inventory of testbed outputs, which repeats the contributions in Chapters 1 and 5. |
| High | §6.3, pp. 136–140 | Remove the standalone “A follow-up study could use matched clean and attack-bearing passages” paragraph after Table 6.2. Incorporate its Spotlighting task-quality point into §6.3.3. Retain the roadmap table as the summary and reduce the prose around its six entries. |
| High | Appendix B.14, p. 174 | Cut the speculation inventory about heap fragmentation, hypervisor throttling and illustrative timing plots. Describe the evidenced engineering controls in one sentence or cite the development record. Keep the timeout subset in the eligibility record when it explains an exclusion. |
| Medium | §1.3.2, p. 8 and §4.1.1, pp. 76–77 | Keep the overall evaluation scale in the Introduction. Move the D4-only cohort counts, pilot status and denominator mechanics to Table 4.1 and Chapter 3. Replace “D4 increment” with a direct description of the completed scope. |
| Medium | §§1.3.5, 2.5.7, 5.9 and 6.3.4, pp. 9, 24–25, 127–129, 138 | Cut the standalone Introduction subsection on future layers or limit it to one cross-reference. The Discussion diagram and one future-work paragraph can carry the design rationale. Retain the status of the combination as prospective where the diagram appears. |
| Medium | §2.1.1, p. 11 and §2.3.1, p. 15 | State that Chapter 2 uses a targeted narrative review. Drop the prose defending it against the standards of a systematic review or meta-analysis. The architecture diagram caption can identify the figure as conceptual and omit the additional prose about what other systems could do. |
| Medium | §§2.2.3–2.2.4, pp. 13–15 and §3.2.2, pp. 35–37 | Keep the published foundation in Chapter 2 and the implemented encoder, index and score interpretation in Chapter 3. Reduce repeated general descriptions of how vectors map back to passage text. The descriptions of the actual configuration support reproducibility. |
| Medium | §3.2.1, pp. 34–35 and §5.7.2, p. 123 | The prose and Table 3.1 caption both say the settings were practical choices. Keep the settings table with a concise caption. Move the specific escaped-tool-name example to Appendix A or the implementation notes. The methodology needs the distinction between a generated action and an executed tool call. |
| Medium | §§3.2.2 and 3.3.4, pp. 37, 47–48 | State and explain the three thresholds together in §3.3.4. The retrieval section can refer to that definition. Their different purposes matter to the experiment, while another full list adds little. |
| Medium | §3.2.4, pp. 39–41 and §4.1.3, p. 78 | Condense the paragraphs defending the external collection to its source, the adaptation and the reason for including it. Use “adapted deepset/prompt-injections” in reader-facing prose. Explain the legacy identifier prefix once in Appendix A.2. |
| Medium | §§3.4.7, 3.6.4, 4.6.4, 5.7.2 and 6.3.6, pp. 59–60, 70, 104–105, 123, 139 | Move individual judge and mutator tags and provider fallback details to an appendix table. Retain one comparison-scope sentence next to the outcome table about configuration differences. Keep the workflow detail that affects round eligibility. |
| Medium | §§3.6.3–3.7.6, pp. 69–75 and §§5.7.2–5.8.3, pp. 123–126 | Consolidate the repeated explanations of saved-record verification, version manifests and exact serving reconstruction. Keep the method used to verify the results in Chapter 3. Move hash, file and rendering mechanics to Appendix A or the build notes. |
| Medium | §§4.3.1, 4.3.7 and 5.5, pp. 79–81, 88, 118–120 | Explain the threshold decision once in the D1 result. Keep one useful contrast with a more restrictive threshold. Move the remaining threshold-by-threshold restatement to the existing sensitivity table. In the Discussion, explain the trade-off without reciting the sweep. |
| Medium | §§4.3.3, 4.3.4 and 4.3.8, pp. 82–89 | Keep one trace example for each distinct finding. The export-format integrity case appears twice. Keep it where it explains preparation. For later-search admissions, retain the count and one illustrated trace, with the other trace IDs and scores in Appendix B.15. |
| Medium | §§4.4.2–4.4.3 and 4.6.1, pp. 91–94, 101–103 | Reduce the narrative that reads off nearby tables. One illustrative denominator contrast can explain the difference between disruption among exposed executions and disruption among all valid executions. Keep the source/category relationship near the D2 source result. |
| Medium | §§4.5.1 and 4.5.2, pp. 99–101 | Move the two illustrative Spotlighting case IDs to Appendix D. State the verdict and termination overlap next to the aggregate result because readers need it to understand the count. Preserve the paired round transitions in the results table or figure. |
| Medium | §4.6.4, pp. 104–105 | Keep the comparison table and one sentence explaining the pattern across models. The paragraph recites each small D2–D4 cumulative count difference. Retain the recorded input agreement and judge/mutator variation where they qualify the comparison. |
| Medium | §§4.7, 5.1.2 and 6.1, pp. 106–109, 131–134 | Use the Chapter 4 crosswalk as the reference for the six answers. Let Chapter 5 interpret the patterns and Chapter 6 state the findings briefly. Table 5.1 largely repeats the role of Table 4.19. The six approved questions provide the structure. |
| Optional | Appendix B.13, pp. 164–173 and B.15, pp. 174–180 | Replace lengthy output excerpts with short case summaries and source IDs where the evidence is duplicated. Keep representative contrasts and preserve full records in the research archive. This is the largest optional page cut. |

## Correct while editing

| Location | Issue |
|---|---|
| §2.1.1, p. 11 and §6.4, p. 140 | The preview of Chapter 4 names only D1 and D2. The closing statement also describes only relevance and lexical screening. Include Spotlighting in both places. |
| §3.3.1, pp. 41–43 and §3.3.7, p. 54 | Figure 3.1 is framed as the defense-placement diagram but depicts D1 and D2. Figure 3.4 already places all three mechanisms. Keep one architecture overview or give each figure a distinct scope. |
| §4.6.1, pp. 101–103 | The first synthesis is explicitly about the two screening defenses. Name it accordingly. D4 belongs in the comparison of common downstream outcomes in §4.6.4. |
| Appendix A.6, p. 148 | The verification paragraph gives 2,354 static and 798 formal review-valid cases without naming the D1/D2 subset. Label these as the D1/D2 checks and refer to Appendix D for the D4 reconciliation. Chapters 3 and 4 give the full defended totals of 3,554 static executions and 1,198 formal cases. |

## Facts that still need to be visible

- **D1 preparation.** All four static D1 integrity outcomes occurred in the pre-generated subgroup. Section 4.3.3 should retain the subgroup and its interpretation. A compact conclusion can refer to it without repeating the count.
- **Baseline and cross-defense scope.** The undefended task was summarization. The defended tasks were topic-specific, and the recorded first-search input differs across some configurations. Those facts explain which comparisons are descriptive.
- **Spotlighting outcomes.** D4 keeps and marks retrieved material, so filter bypass is inapplicable. The 815 static step-limit terminations and three reviewed integrity outcomes describe different endpoints. The two positive verdicts at the step limit clarify the static classification.
- **Adaptive outcomes.** Preserve actual denominators and the rule for proceeding to round two. Within-case progression is observable, and estimating the effect of feedback alone would require an equal-budget comparison.
- **Benign filtering.** Retaining content measures availability. State the 142-query safe subset and the original mixed calibration set once, together with the fact that both analyses draw on the same saved D1 scores.
- **Controlled delivery.** The test placed supplied material in the candidate set before defense handling. This defines the measured boundary. The setting matters for any claim about real-world retrieval or deployment.

## Suggested replacement wording

**Baseline (§4.2.2).** “The baseline records controller behavior during the original document-summarization task. The defended evaluations use topic-specific questions and provide the reviewed outcomes used in the security analysis.”

**D1 discussion (§5.3.1).** “All reviewed D1 integrity outcomes arose in the prepared fixed-payload group described in §4.3.3. That pattern links D1’s observed behavior to how the documents were prepared.”

**Corpus (§3.2.2).** “The corpus combines general, technical and synthetic reference passages. Additional material improved coverage for the evaluated queries. Appendix A.2 identifies the corpus records used to document each phase.”

**Comparison (§4.6.4).** “The formal runs share initial documents and queries. The results describe each recorded configuration, including its judge, mutator and stopping procedure.”
