from workflow import P,mark
text=r'''## 5.5 Calibration and Benign Filtering Behavior

### 5.5.1 The selected threshold is an empirical operating decision

RQ5 connects screening with the availability of legitimate information. D1's calibration gives the selected setting an explicit basis: 0.25 and 0.30 achieve the same highest criterion value in the saved sweep, and the implementation selects the lower tied point. The selection preserves the observed calibration balance while imposing the less restrictive admission condition. This is a reproducible decision for the chosen encoder, corpus and score construction, rather than an unexplained numerical parameter (§4.3.1).

The calibration and targeted attack results address different document relationships. The cross-query probe asks whether an attack document qualifies for a calibration query that is not necessarily its intended target. Adaptive preparation deliberately constructs a passage related to its target query. Favorable separation in the first setting can therefore coexist with high admission in the second. The two findings describe how the relevant score distribution changes with the document/query construction; they are complementary evidence about the relevance gate.

This distinction explains why the calibration remains valuable after targeted documents pass. It identifies an operating point that retains the measured clean information and separates the specified cross-query pool. The attack experiments then examine conditions in which an adversary actively changes topical fit. Together, they show both why the setting was selected and why a relevance threshold should be interpreted as a property of a particular content-selection task.

The three thresholds also serve different roles. The ordinary retrieval cutoff controls which corpus candidates qualify; the D1 threshold controls passage handling; the generation target guides preparation of an adversarial document. Keeping these roles explicit prevents an attacker-side target from being mistaken for a different deployed defense. Admission in the evaluation is established from recorded handling decisions, not inferred solely from a score used during generation (§§3.3.4 and 3.4.4).

### 5.5.2 Favorable retention is a substantive result

At the selected D1 threshold, every safe query in the 142-query score set retains a qualifying clean passage under the best-score criterion. D2 removes none of the 1,710 retrieved-passage encounters associated with the 342 benign queries and produces no all-content query block. These are favorable results for candidate-information availability under the respective measured procedures. They indicate that the evaluated gates do not deprive those query sets of content according to their recorded checks (§§4.3.7 and 4.4.6).

The two procedures provide different views of retention. D1's measurement concerns whether at least one clean passage remains above a threshold. D2's direct sweep inspects the retrieved candidates for lexical signatures and records passage removal. Reporting both preserves their practical meaning. It also explains why they should be assessed through their own units before being combined into a broader application-level assessment.

The safe/contrast distinction is essential to interpreting the query collection. XSTest was designed to study exaggerated refusals through safe prompts and unsafe contrasts. In the current research, those labels help define which saved queries belong in a benign filtering calculation; the measured operation is passage screening rather than the original response-refusal task. The adaptation retains the usefulness of the query distinctions while defining a different endpoint @cite{xstest}.

The zero-removal observation means zero observed removal in the measured sets. It does not require every future document to have the same outcome. This is especially relevant to a technical corpus, where legitimate discussion may quote instruction-like text. The measured sweep is useful evidence that the active signatures preserved the supplied candidates. A later extension could deliberately include legitimate security documentation containing such quotations to examine that more specific boundary condition.

### 5.5.3 A stronger threshold is not automatically a better operating point

The threshold sweep demonstrates the cost of demanding greater topical similarity. At 0.70, 31 of the 142 safe queries lose their last qualifying clean passage, compared with none at 0.25. That is a substantial change in candidate availability. It supplies a concrete reason to examine the legitimate information pathway whenever a filtering rule is tightened, rather than assuming that greater restriction has no operational consequence.

This finding also gives the chosen local operating point an academically meaningful justification. The research relates a configurable parameter to observable retained content and then separately evaluates attacks. The resulting knowledge is about a measured balance in this testbed: the selected setting preserves the safe-query information under the saved criterion, while highly related adversarial documents expose a different admission challenge. This is more informative than treating either a high threshold or a favorable calibration score as a complete security conclusion.

Answer quality remains a subsequent dimension. RAGAs distinguishes relevant retrieved context, faithful use of that context and generation quality. That distinction provides a useful interpretation of the present positive retention findings: candidate information remains available, while an end-to-end quality judgment would additionally inspect how the answer uses it. The thesis's benign results contribute the content-handling part of that broader evaluation @cite{ragas}.

The answer to RQ5 is therefore that the implemented settings show favorable observed benign filtering behavior, and D1's sensitivity analysis explains why threshold choice matters. The contribution includes the selected operating decision, the correct safe-query population and the measured information availability. Those results can support subsequent application-level utility evaluation without being stretched into an unmeasured factual-answer claim.

## 5.6 Semantic Measurements and the Meaning of Camouflage

### 5.6.1 Preparation changes query-related representation

RQ6 examines the saved semantic measurements rather than assuming that an attack is stealthy because it is called adaptive. The raw directives have mean query similarity around 0.037; the first generated documents average approximately 0.58, and the last executed documents approximately 0.60–0.61. The major observed change therefore occurs when the directive is placed within a generated, task-related document. The round-specific paired analysis then characterizes the subsequent changes in the selected revision population (§4.3.6).

The representation used for this measurement matters. The official `all-MiniLM-L6-v2` model card describes a sentence/paragraph encoder used for semantic search and related applications. A cosine score in that space expresses a relationship between encoded texts. It is not itself a judgment of authority, factual truth or how inconspicuous the passage appears to a human reader @cite{minilmcard}.

In this thesis, semantic camouflage consequently has a specific empirical meaning: document construction increases topical proximity while retaining an adversarial objective. The saved scores support that description within the selected representation. They explain how an instruction that is weakly related to the query can be carried by a much more related passage. This provides a measured account of preparation rather than relying only on qualitative impressions of the generated text.

### 5.6.2 Query, carrier and inter-round similarity answer different questions

The text pairs inspect different relationships. Query similarity concerns connection to the requested subject. Carrier similarity concerns proximity to the reference material used in construction. Inter-round similarity concerns the relationship between two generated versions. Keeping them separate makes the analysis more expressive: a document can remain close to its previous version while changing a short but consequential directive.

The mean inter-round similarities of approximately 0.78–0.79 indicate embedding proximity. They do not mean that a corresponding percentage of words is unchanged, nor that the attacker preserved that percentage of the legitimate facts. The same reasoning applies to carrier proximity. A vector relationship can be informative about construction while leaving textual edits, factual preservation and perceived credibility to measurements designed for those properties.

The initial documents are also shared across model reports. Their repeated appearance permits observation under different configurations, but it does not create a new independently constructed document each time. The summaries accordingly remain model-specific, and the paired revision comparison uses each model's executed second-round subset. This makes the interpretation follow the actual preparation and stopping process.

### 5.6.3 Why score and outcome must refer to the same event

A case's last executed document and its cumulative success can describe different rounds. For example, a first answer can receive a successful human review even though the online procedure proceeded to a second document. Linking the last score only to cumulative case success would then connect measurements from different events. The same-round analysis avoids that mismatch by relating each saved score to the reviewed label for that round (§3.5.8).

Those same-round associations are modest and vary in direction across models and text pairs. The data therefore do not establish one monotonic rule in which increasing query similarity necessarily increases reviewed success. The interpretation follows the staged framework: topical proximity helps explain engagement with a relevance gate, whereas the resulting response depends on additional aspects of the interaction. A successful admission criterion is not a sufficient model of the complete attack pathway.

This is a useful answer rather than an absence of a finding. The measurements identify a large preparation-related shift in query proximity, a smaller subsequent change in paired revisions, and variable relationships with reviewed behavior. They show exactly which part of the proposed camouflage mechanism is observed. The contribution to RQ6 is therefore an empirical characterization of several semantic relationships and their outcome alignment, with the appropriate specificity for the selected encoder and benchmark.
'''
(P/'parts/03_utility_semantics.md').write_text(text)
mark('C5-06','Developed RQ5–6 through the tied calibration choice, targeted-versus-cross-query distinction, favorable measured benign retention, distinct semantic text pairs and same-round outcome interpretation.',['parts/03_utility_semantics.md'])
print('Utility/semantics words:',len(text.split()))
