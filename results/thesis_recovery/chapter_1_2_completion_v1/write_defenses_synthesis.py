from workflow import P,mark
defenses=r'''## 2.5 Defense Mechanisms and Their Assumptions

### 2.5.1 A mechanism-based comparison

Defenses can inspect input, change its representation, alter learned behavior or constrain actions. These choices intervene at different points in the application. A **detector** estimates whether content is suspicious; a **filter** removes content according to a decision; a **transformation** changes how retained material is represented; and a **controller restriction** limits what the system can do. Detection is useful only in relation to the handling policy that follows it. Research on indirect-injection detection and removal explicitly studies that distinction @cite{removal}.

The thesis therefore groups defenses by their operation rather than assuming that every successful mechanism must block a passage. Figure 2.2 shows potential intervention points. It is a conceptual taxonomy, not an evaluated combination or an architectural claim that all layers must be deployed together.

![Potential intervention points for agentic RAG defenses](@FIG2_2@)

*Figure 2.2. Conceptual defense positions: content inspection, representation/boundary handling, learned instruction handling and action control. Mechanisms may be alternatives or layers. The figure synthesizes the literature and does not assign measured combined effectiveness @cite{spotlight} @cite{struq} @cite{owasp}.*

### 2.5.2 Lexical signatures and normalization

A **lexical signature** identifies a specified textual form. A regular expression can describe alternatives, optional components and spacing, allowing a rule to cover several related strings. Python's regular-expression library provides compilation and search operations for such matching. This offers an inspectable way to identify recognizable forms, while its match result remains distinct from an inference about the author's intention @cite{regex}.

Normalization changes the representation inspected by the rule. Unicode NFKC converts compatibility forms to comparable forms; it is not a complete mapping of all visually similar characters. An application can separately map selected lookalikes or remove specified formatting characters. These operations address particular surface differences. A differently worded directive can still fall outside a signature even when its objective is similar @cite{unicode}.

Boucher et al. demonstrate encoding-based adversarial perturbations, including invisible characters and visually similar symbols, across language-processing systems. Their experiments show why text that looks similar to a person can be represented differently by software. This supplies a broader research rationale for examining canonicalization before matching. It is not the direct source of the project's regex dictionary or a claim that all of their attacks were evaluated here @cite{badchars}.

D2 is the project's explicit implementation of this family. Its 25 expressions and five functional groups are defined by the project, with an inspected preprocessing sequence. They are not presented as an official OWASP dictionary or as a direct reproduction of another detector. The detailed construction belongs to §3.3.5. Its research value is the ability to relate a removal to actual matched rules and to examine submitted documents that contain or avoid those forms.

Munirathinam's recent preprint proposes detector signals drawn from other disciplines, including sequence alignment and stylometric changes, alongside implemented components and reported ablations. It illustrates efforts to move beyond one lexical representation. The work is considered as a proposal with author-reported evidence, not as a standard that establishes the provenance or efficacy of D2. Distinguishing a detector's idea, implementation and validation helps keep this comparison precise @cite{crossdomain}.

### 2.5.3 Semantic and relevance-based screening

A semantic gate evaluates a representation-based relationship rather than a literal string. In D1, that relationship is the cosine similarity of the current search query and candidate passage. The selected encoder makes this a practical local comparison, and the threshold determines which scores qualify. The representation is designed for short-text semantic comparison; it does not directly predict malicious intent @cite{minilmcard}.

The project's calibration connects that operational choice to two observed score sets. It balances clean-content availability and cross-query attack-pool admission with an equally weighted criterion, then selects the lower tied maximum. This is the study-specific application detailed in §3.3.3. Its methodological role is to justify the tested operating point, rather than to import a numerical similarity recommendation from another corpus or encoder.

SeCon-RAG provides a broader semantic-defense comparison. Si et al. combine entity/intent/relation-guided semantic and cluster filtering with a later conflict-aware stage. Their reported improvements concern preservation of useful knowledge and handling of contamination/conflict in their evaluated system. This is substantially more elaborate than one cosine threshold: semantic relevance and answer/knowledge consistency are handled through additional components. The comparison helps define D1 as a deliberately interpretable screening mechanism rather than a reproduction of that full framework @cite{secon}.

### 2.5.4 Delimitation, spotlighting and input structure

Spotlighting changes how external content signals its provenance to the model. Hines et al. study delimiting, datamarking and encoding. Delimiting marks boundaries; datamarking places indicators throughout content; encoding transforms its representation. The authors report strong reduction of injection success with limited task impact in their GPT-family experiments. The result supports the usefulness of source distinction under those conditions, while the mechanism differs from discarding a passage because it matches a rule @cite{spotlight}.

StruQ combines a secure frontend with structured instruction tuning. The frontend separates prompt and data using reserved delimiters and prevents untrusted data from introducing the same control tokens. The model is trained to follow instructions in the authorized prompt portion while ignoring instructions in the data portion. Chen et al. evaluate both components and report improved resistance with little or no utility loss in their setting. Its contribution is the combination of format control and learned handling, not the assumption that adding ordinary text tags alone reproduces the protection @cite{struq}.

These studies explain why future defenses need mechanism-appropriate measurements. A transformation can retain a passage while changing how the agent should treat it. A block rate would not fully characterize that operation. Comparable integrity and completion outcomes can be reported where their definitions match, alongside checks specific to the transformation or structured boundary.

### 2.5.5 Preference training and instruction-aware models

SecAlign constructs preference pairs containing an injected input, a secure response to the legitimate task and an insecure response following the injection. Preference optimization teaches the model to favor the secure behavior. The authors report strong resistance to several examined attacks while retaining utility under their evaluation. The security objective is built into response training, rather than implemented only as a runtime passage-removal rule @cite{secalign}.

The later Meta-SecAlign work revisits that security–utility relationship at larger and more agentic evaluation settings. Its checked version reports utility degradation in the earlier approach and proposes revised data generation, including randomized injection position and self-generated target responses. This is useful comparative evidence: favorable security and utility findings must be read in relation to the training and tasks used. The later paper's broader evaluation does not make its reported rate directly comparable with a local D1/D2 execution count @cite{metasec}.

Instruction-hierarchy training is related through its objective of respecting source priority, introduced in §2.3.2. Together, these methods motivate a distinction between general instruction tuning and explicit resistance to instructions in untrusted data. They also require access to training or a suitably trained model, which is a different implementation commitment from studying local runtime handling hooks.

### 2.5.6 Learned detection, removal and representation sensitivity

Y. Chen et al. evaluate detection and subsequent removal of indirect injections. Their methods segment a document to remove suspect portions or use extraction to identify injected content. They report better overall removal for segmentation, with extraction stronger for tail-positioned injections. This contrasts with whole-passage filtering: one policy removes the candidate unit, while another preserves part of its information. Each needs assessment of residual attack influence and retained content @cite{removal}.

UniGuardian's checked updated preprint studies detection through changes in the model's output distribution under structured prompt perturbations. It addresses prompt injection alongside other trigger-based attacks. This provides a different observation signal from a lexical match or query–passage similarity. Its reported detection performance is evidence about that signal and evaluated setting, while a deployed application still needs a policy for what to do after detection @cite{uniguard}.

The distinction is relevant to reading defense results generally. Identifying suspicious content, removing it and preserving useful task information are related stages. An evaluation that measures one stage should state it clearly instead of treating a detector score as a completed end-to-end safety result.

### 2.5.7 Provenance, permissions and layered designs

Provenance concerns where information comes from; permission concerns what an application allows an action to do. A source label or a document's claim of authority is not by itself a verified grant of permission. OWASP recommends controls that include separating external content, limiting privileges and validating consequential behavior. Such measures can reduce the authority an injected instruction acquires even when a model encounters the text @cite{owasp}.

Ramakrishnan and Balaji propose a benchmark and a multilayer defense involving content filtering, prompt guardrails and response verification. Their preprint reports improvements within its own configuration. It is relevant as an example of combining interventions, but its components and metrics cannot be assumed to describe the current testbed's D1 and D2 or an unexecuted combination of them @cite{ramak}.

A layered design is therefore an evaluation question, not a multiplication of separately reported protection rates. Ordering can change what a later layer sees; two layers may react to similar evidence; transformations can change the representation inspected by a detector. The thesis keeps such designs as conceptual discussion and future work, extending beyond D1+D2 to additional mechanisms. Current results remain the separately evaluated defense configurations.

| Family | Main operation | Required evidence for assessment | Relationship to this study |
|---|---|---|---|
| Lexical/normalization | Match specified forms in a canonicalized representation | Rule decisions and downstream outcomes | D2 is the implemented example; full rules in Chapter 3 |
| Semantic relevance | Compare query and passage representation | Score construction, threshold and retained content | D1 is the implemented gate, with testbed calibration |
| Spotlighting @cite{spotlight} | Transform content to signal provenance | Transformation handling and task/security outcomes | Related mechanism; no current spotlighting result claimed |
| Structured queries @cite{struq} | Secure format plus trained source separation | Frontend and trained-model evaluation | Contrasts with ordinary delimiters alone |
| Preference defense @cite{secalign} | Learn secure over injected responses | Training protocol and security/utility evaluation | Related model-level intervention |
| Detection/removal @cite{removal} | Detect and excise suspect content | Residual influence and retained information | Contrasts with whole-passage screening |
| Action controls @cite{owasp} | Restrict permitted behavior | Allowed-action/task outcomes | Broader architecture and future layering |

*Table 2.2. Mechanism-based defense comparison. Rows describe families and exemplars, not an exhaustive taxonomy or a measured ranking. D1/D2 definitions refer to this study's implementation in §3.3.*
'''
(P/'chapter2_parts/03_defenses.md').write_text(defenses)
mark('C12-06','Reviewed seven defense families with methods, evidence conditions, positive rationale and differences from the implemented D1/D2 mechanisms.',['chapter2_parts/03_defenses.md'])
synthesis=r'''## 2.7 Comparative Synthesis and Research Positioning

### 2.7.1 What the literature establishes

The reviewed work establishes several starting points. External-content attacks have been demonstrated; agent-specific benchmarks and adaptive tests provide evaluation precedents; and defenses can intervene through inspection, transformation, training or action control. Building on these findings, the present study examines how interpretable handling decisions relate to document preparation, subsequent behavior and completion within a defined agentic setting.

The studies are complementary rather than interchangeable. A corpus-poisoning experiment includes retrieval opportunity. A supplied tool-response experiment can isolate a known handling opportunity. A learned detector, a secure format and a preference-trained response model act on different information. Their published outcomes must be interpreted against those differences before drawing a comparative conclusion.

| Study | Method / evidence | Contribution relevant here | Study-positioning implication |
|---|---|---|---|
| PromptInject @cite{perez} | Crafted inputs with goal-hijacking/leaking objectives | Makes the intended adversarial result explicit | Define success by objective rather than suspicious wording alone |
| HouYi @cite{houyi} | Black-box application attacks with multiple construction components | Context and presentation are part of attack design | Record carrier and payload construction |
| Open-Prompt-Injection @cite{openprompt} | Formal framework and systematic evaluation | Comparable concepts require defined tasks and outcomes | Preserve populations and endpoint definitions |
| Adaptive agent attacks @cite{adaptive} | Defense-specific attack construction | Robustness depends on the attack procedure | State preparation and feedback budgets |
| Single-document poisoning @cite{corrupt} | Corpus-level poisoning | Retrieval participation is part of that threat model | Identify the controlled-insertion boundary here |
| Social-web RAG @cite{social} | Ingestion-to-generation benchmark design | Carrier processing and pipeline stages matter | Distinguish document handling from natural retrieval probability |
| Semantic/conflict filtering @cite{secon} | Multiple semantic and consistency components | Semantic defenses can inspect more than topical relevance | Explain what the simpler D1 gate actually measures |
| Trigger-sensitive detection @cite{uniguard} | Output-distribution changes under perturbation | Detection signals differ across mechanisms | Separate detection from the handling policy |
| Factual evaluation @cite{factscore} | Atomic claim supportedness | An answer can mix supported/unsupported content | Do not infer answer accuracy from passage retention |

*Table 2.4. Selected literature synthesis. The relationship column is this thesis's interpretation of the cited methods. It does not assert that earlier authors made claims about this testbed.*

### 2.7.2 The specific evaluation problem addressed

The project examines a defined combination of questions in one observable agentic RAG testbed: how semantic and lexical handling decisions interact with fixed and prepared documents, what is recorded after admission, and how iterative execution affects the interpretation of an outcome. Connecting those observations through source-linked execution evidence produces empirical knowledge about the evaluated configurations and a methodological example of how to explain their outcomes.

There are four principal points of focus. First, preparation is distinguished from execution protocol: a fixed document may already be tailored to a query. Second, handling is assessed over the relevant observed interaction scope, including later static searches. Third, integrity and execution completion are separated so that avoiding a compromised final answer is not assumed to mean that the task finished. Fourth, benign-content measurements are interpreted through their actual query and passage units. These are the study's analytical commitments, operationalized in Chapter 3 and examined in Chapter 4.

This positioning also justifies the selected defenses. D1 supplies a continuous, interpretable query-related score and a calibrated operating choice. D2 supplies explicit matches and a transparent normalization/retention policy. Their simplicity makes intermediate decisions accessible for investigation. The thesis evaluates those mechanisms as concrete configurations; it does not infer that they are the strongest available defenses or that a more complex learned or structural mechanism would behave identically.

### 2.7.3 Contribution and extensibility

The completed work contributes an implemented testbed, objective-labelled attack material and an external adaptation, a bounded formal rewriting procedure, and an evidence structure connecting content handling to reviewed outcomes and termination. It adds preparation/source breakdowns, whole-session static exposure, saved semantic measurements and paired lexical diagnostics to the interpretation. The resulting contribution is empirical and methodological: a detailed account of where observable differences occur and what each rate means.

The six research questions in Chapter 1 organize that account. They preserve model/context, fixed-payload behavior, adaptive admission, adaptive outcomes/completion, benign filtering and semantic measurement as separate themes. Chapter 4 answers them using the recorded evaluation conditions. This gives the literature review a concrete role in motivating the design without presenting every literature question as a completed experiment.

The structure remains extensible to future defenses. A mechanism that tags or transforms content can be described through its own handling operation while sharing compatible response and completion endpoints. A later combined design needs its own security/utility evaluation. The review's defense map therefore accommodates future work without predicting results for unfinished mechanisms.

## 2.8 Chapter Summary

This chapter defined the language-model, retrieval and agent concepts needed to interpret the research, then reviewed attacks, defenses and evaluation designs. The synthesis shows why document relevance, recognizable instruction forms, instruction priority, attack success and legitimate-task performance must be considered separately. Existing scholarship provides both agentic/adaptive precedents and a variety of defensive interventions. The present study builds on that foundation through a controlled, traceable examination of D1 and D2. Chapter 3 specifies the resulting apparatus and analysis, and Chapter 4 presents its measured findings.
'''
(P/'chapter2_parts/05_synthesis.md').write_text(synthesis)
mark('C12-07','Built three comparative tables plus a mechanism-aware synthesis and specific empirical/methodological positioning without first-ever novelty claims.',['chapter2_parts/05_synthesis.md'])
print('Defense/synthesis words:',len(defenses.split()),len(synthesis.split()))
