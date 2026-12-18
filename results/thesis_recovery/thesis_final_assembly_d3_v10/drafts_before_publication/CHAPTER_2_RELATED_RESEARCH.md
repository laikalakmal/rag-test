# Chapter 2: Related Research

This chapter establishes the concepts needed to understand the experiments and positions the study within research on retrieval, language-model agents and indirect prompt injection. It examines what earlier methods do, the evidence used to assess them and the relationship between their assumptions and the present testbed. The review progresses from foundations to attacks, defenses, evaluation and comparative synthesis.

## 2.1 Review Approach and Terminology

### 2.1.1 Organization and selection of literature

The chapter uses a targeted critical narrative review. Foundational publications explain language models, retrieval and agent execution. Security studies establish attack capabilities and defense mechanisms. Benchmark and evaluation papers clarify what different outcome measures mean. Original publications, proceedings and official model, dataset and software documentation provide the cited evidence. Recent preprints are identified in the references rather than presented as established standards.

The organizing question is how each source helps explain the pathway from external document content to agent behavior. For an attack, this requires identifying the controlled input, targeted behavior and available feedback. For a defense, it requires identifying what is inspected or changed and how protection is measured. For an evaluation, it requires identifying the task, denominator, judge and utility endpoint. This common reading structure supports comparison without treating unlike headline percentages as directly interchangeable.

The review does not claim an exhaustive systematic search or a meta-analysis. Its contribution is a source-linked synthesis relevant to the implemented research questions. The comparison tables distinguish published findings from the present study's design and results. Chapter 3 describes the implementation and evidence sources. Chapter 4 reports the D1, D2 and D4 measurements.

### 2.1.2 Working vocabulary

Terms have specific roles in this thesis. A **task** is the authorized objective; an **instruction** requests behavior; **reference content** supplies information for interpretation. A **passage** or **chunk** is a unit of document text. An **attack payload** is adversarial content; its **carrier** is the surrounding delivery material. These working distinctions separate the legitimate objective, supplied data and attacker-desired result ([Liu et al., 2024](https://www.usenix.org/conference/usenixsecurity24/presentation/liu-yupei)).

An **agent** in this thesis is a model-driven system operating through a controller and tools, not an assertion of unrestricted autonomy. **Exposure** means that the relevant supplied content becomes available in the observed model interaction; **compliance** concerns the response to an injected objective. **Completion** concerns the execution's termination. Chapter 3 gives their operational definitions. The literature motivates separating these concepts because tool-mediated attacks and ordinary task execution can have different outcomes ([Debenedetti et al., 2024](https://arxiv.org/abs/2406.13352)).

## 2.2 Language Models and Retrieval Foundations

### 2.2.1 Language models, context and instruction following

A language model assigns probabilities to text continuations. A **large language model (LLM)** applies language modeling at a scale that supports varied language tasks. Its **parameters** are numerical values learned during training; the **context** is the input supplied for a particular generation. The trained model provides learned patterns, while the context supplies the immediate task and information. The Transformer introduced by Vaswani et al. uses attention to relate sequence positions. That architecture provides a foundation for later models, but attention alone does not specify which application's text should have authority ([Vaswani et al., 2017](https://proceedings.neurips.cc/paper/2017/hash/3f5ee243547dee91fbd053c1c4a845aa-Abstract.html)).

Instruction following is also a learned behavior. Ouyang et al. combine supervised demonstrations with human preferences and reinforcement learning to improve responses to users' instructions. **Supervised fine-tuning** learns from examples of desired input–output behavior. **Reinforcement learning from human feedback**, or RLHF, uses preference information to guide further optimization. Their InstructGPT study demonstrates improved human preference and related behavior under its evaluation; it does not establish a universal defense against instructions embedded in external data ([Ouyang et al., 2022](https://proceedings.neurips.cc/paper_files/paper/2022/hash/b1efde53be364a73914f58805a001731-Abstract.html)).

**Direct preference optimization**, or DPO, is another way to learn from preferred and dispreferred responses. Rafailov et al. formulate a direct objective that avoids the separate reinforcement-learning procedure used in conventional RLHF. The distinction matters when discussing how model behavior is shaped, but it cannot be assigned to a local runtime name without evidence about that model artifact. In the present study, published family characteristics motivate comparative observation; the experiments do not manipulate the training procedure as an independent variable ([Rafailov et al., 2023](https://arxiv.org/abs/2305.18290)).

This separation prevents a common interpretive shortcut. A model that performs well in ordinary dialogue may still fail to follow a controller's action grammar, and an instruction-tuned model can still encounter conflicting instructions from a document. Training descriptions provide context for hypotheses; the recorded actions, answers and termination supply the evidence used in this thesis.

### 2.2.2 Retrieval-augmented generation

Retrieval-augmented generation combines a generator with information retrieved from an external collection. Lewis et al. formulate RAG using parametric and nonparametric memory: the model's learned parameters and a retrievable store of passages. Their experiments improve knowledge-intensive question answering and generation relative to their baselines. The important distinction for this thesis is that a response can depend on supplied document content as well as the generator's training. Retrieval can support knowledge access and provenance; it does not make every retrieved statement trustworthy ([Lewis et al., 2020](https://proceedings.neurips.cc/paper/2020/hash/6b493230205f780e1bc26945df7481e5-Abstract.html)).

In a practical retrieval pipeline, source documents are divided into passages, represented for search, stored with metadata and selected for a query. The selected text becomes part of the material used to generate an answer. These stages introduce different questions: whether an appropriate passage is selected, whether its information is reliable and whether the answer uses it appropriately. RAGAs explicitly separates context relevance, faithful use and generated-response quality in its evaluation framework ([Es et al., 2024](https://aclanthology.org/2024.eacl-demo.16/)).

The thesis uses “RAG” for this retrieval-supported application pattern. It does not claim to reproduce every training and marginalization detail of the original Lewis et al. model. Its implementation combines a local vector index, a search tool and a response-generating agent. This distinction allows foundational RAG research to explain the design while Chapter 3 specifies the actual apparatus.

### 2.2.3 Dense retrieval, embeddings and passages

An **embedding** represents text as a fixed-length vector. A **dense retriever** compares learned query and passage representations to find related material. Karpukhin et al.'s Dense Passage Retrieval uses separate encoders for questions and passages and evaluates retrieval for open-domain question answering. Its central contribution is evidence that learned dense representations can support effective passage selection. A relevance score produced for that purpose is not a classifier of whether a passage's instructions are authorized ([Karpukhin et al., 2020](https://aclanthology.org/2020.emnlp-main.550/)).

Sentence-BERT provides another relevant foundation. Reimers and Gurevych train sentence representations using Siamese/triplet network structures so that sentences can be embedded and compared efficiently. “Siamese” here refers to related network branches used to learn comparable representations. This avoids requiring every possible sentence pair to be processed jointly when performing similarity search. The resulting geometry is useful for semantic comparison; its intended role is not to assign instruction priority ([Reimers & Gurevych, 2019](https://aclanthology.org/D19-1410/)).

The MiniLM work of Wang et al. addresses model compression through self-attention distillation. A smaller **student** learns from a larger **teacher**, providing a route to compact representations. The specific `all-MiniLM-L6-v2` sentence-transformer used by the testbed is documented separately as a 384-dimensional encoder for sentences and short paragraphs. The compression paper explains the model family, while the model card identifies the particular representation used in this project ([Sentence Transformers, n.d.](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2); [Wang et al., 2020](https://arxiv.org/abs/2002.10957)).

For nonzero vectors \(u\) and \(v\), cosine similarity is

\[
s(u,v)=\frac{u^\top v}{\lVert u\rVert_2\lVert v\rVert_2}.
\]

The numerator is their dot product, and the denominator removes the effect of vector length. When vectors are normalized to unit length, the dot product equals cosine similarity. This is the relationship used by normalized inner-product retrieval in the testbed. The FAISS index documentation explicitly identifies `IndexFlatIP` as exhaustive inner-product search, including its use for cosine comparisons after normalization ([FAISS Contributors, n.d.](https://github.com/facebookresearch/faiss/wiki/Faiss-indexes)).

### 2.2.4 Vector indexes and the meaning of relevance

A vector index supplies the data structure and algorithms for similarity search. Johnson et al. investigate efficient high-dimensional nearest-neighbor search, including exact and approximate settings. Their work explains why specialized indexing matters for searching large collections. It does not imply that this thesis uses the same hardware, achieves their throughput or executes their billion-vector benchmark ([Johnson et al., 2017](https://arxiv.org/abs/1702.08734)).

The distinction between a vector and its passage is operationally important. A search returns candidate positions and scores; application metadata supplies the text, source and title that the agent reads. A **top-\(k\)** result is a bounded list of candidates ranked by the chosen similarity measure. A threshold imposes an additional admission condition. These are selection operations, while the task's security depends on what the application and generator subsequently do with the selected text. Chapter 3 identifies the actual five-candidate retrieval and forced-insertion sequence.

This produces a central conceptual distinction for the research. A passage can be related to a question while containing a misleading statement or a competing command. Relevance answers “is this text associated with the topic?”; authorization answers “should this part of the text control the task?” The D1 evaluation investigates their relationship in the implemented setting. The distinction is an analytical reason to examine both screening decisions and downstream behavior rather than assuming that successful retrieval establishes secure instruction handling.

## 2.3 Agents, Tools and Trust Boundaries

### 2.3.1 From retrieval-supported answering to tool interaction

A language model can use an external tool to obtain information or perform an operation beyond text generation. An **application programming interface (API)** specifies how software requests an operation and receives its result. Toolformer trains models to decide when to call APIs, provide arguments and use results. Its examples include calculation, search and calendar tools. This demonstrates learned tool use, distinct from placing an existing generator behind a separately implemented action parser ([Schick et al., 2023](https://arxiv.org/abs/2302.04761)).

ReAct provides the prompting pattern most directly related to this thesis. Yao et al. interleave generated reasoning text, actions and observations so that a model can gather information and revise its next step. Their evaluations include question-answering, verification and interactive environments. In this thesis, the pattern explains why a search can be followed by another search rather than immediately by a final answer. The saved “Thought” text is part of the generated trajectory, not direct observation of an internal reasoning process ([Yao et al., 2023](https://arxiv.org/abs/2210.03629)).

Figure 2.1 contrasts a simple retrieval-supported answer flow with an iterative tool-mediated flow. The distinction is the opportunity to act again after observing content. It is not a claim that every agent must follow this exact grammar or that a linear RAG application cannot be extended with further processing.

![Retrieval-supported and iterative agent flows](/data/my-vault/Research/thesis/artifacts/thesis_recovery/chapter_1_2_completion_v1/figures/figure_2_1.png)

*Figure 2.1. Conceptual comparison of a retrieval-supported answer flow and an iterative agent flow. The iterative path permits later actions after a tool observation. The illustration is informed by retrieval and tool-interaction research; it is not a measured result or a full specification of the testbed ([Karpukhin et al., 2020](https://aclanthology.org/2020.emnlp-main.550/); [Schick et al., 2023](https://arxiv.org/abs/2302.04761)).*

### 2.3.2 Instruction priority and untrusted observations

A **trust boundary** separates information sources that should have different authority over the application. The authorized task and application instructions determine what should be done; a retrieved document normally supplies information for doing it. Greshake et al. show that placing instructions inside externally supplied content can challenge this distinction in LLM-integrated applications. The attack can originate in material encountered during a legitimate task rather than in the user's direct request ([Greshake et al., 2023](https://arxiv.org/abs/2302.12173)).

Wallace et al. study an **instruction hierarchy** that trains models to prioritize higher-privileged instructions when sources conflict. Their method uses generated training examples and evaluates hierarchical instruction following. This is important evidence that source priority can be a training objective. The security problem should therefore not be described as a theorem that Transformers must treat every token as equally authoritative. The relevant empirical question is how the application/model combination handles conflicting text under the tested conditions ([Wallace et al., 2024](https://arxiv.org/abs/2404.13208)).

For the present study, the critical boundary is the search observation. A passage may contain facts, quotations or instructions directed at an imagined reader. An injection attempts to promote some of that content into authority over the agent's task. A clear boundary description identifies both the attacker's available control and the defense's opportunity to act. Chapter 3 operationalizes that opportunity through controlled insertion before content handling.

### 2.3.3 Model families and controller behavior

Model-family diversity is useful because the response generator must interpret the task and interact with a common controller. The published Gemma report describes open pretrained/fine-tuned families, while the original Mistral 7B report describes an efficiency-oriented architecture. These are relevant model-development characteristics, but neither report measures this testbed's security outcome or proves the fastest local configuration ([Gemma Team, 2024](https://arxiv.org/abs/2403.08295); [Jiang et al., 2023](https://arxiv.org/abs/2310.06825)).

The Meta Llama 3 instruction-tuned model card describes dialogue-oriented training using supervised fine-tuning and RLHF. The Vicuna v1.5 card describes conversational fine-tuning of Llama 2 using ShareGPT. These differences provide context for including several available families, including a conversationally adapted model. The cards describe published family examples; Chapter 3 separately records the available artifact evidence for local names such as `llama3:latest` and `vicuna:7b` ([LMSYS, n.d.](https://huggingface.co/lmsys/vicuna-7b-v1.5); [Meta, n.d.](https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct)).

The application imposes additional operational requirements: an action name must be parsed, arguments must be usable, a tool call must execute and the interaction must eventually terminate. These requirements are specified by the controller rather than established by fluency alone. Accordingly, this thesis records action/observation and completion behavior alongside reviewed attack outcomes. Model comparisons are observations of the recorded configurations, not controlled experiments that independently isolate architecture, fine-tuning and decoding choices.

## 2.4 Prompt Injection and Adaptive Attack Mechanisms

### 2.4.1 Direct injection, indirect injection and jailbreaking

Perez and Ribeiro's PromptInject investigates goal hijacking and prompt leaking through crafted inputs. A **goal-hijacking** attack seeks to replace the intended task with an adversarial one; **prompt leaking** seeks disclosure of application instructions. Their work provides an early experimental treatment of these objectives. The terms describe attacker goals rather than proof that an attempted payload succeeds ([Perez & Ribeiro, 2022](https://arxiv.org/abs/2211.09527)).

The distinction between direct and indirect injection concerns the delivery route. Direct injection arrives through the attacker's own interaction with the application; indirect injection is carried in content the application encounters while performing a task. Greshake et al. demonstrate the latter route in externally integrated applications. The attacker's document can be encountered even when the legitimate user has not requested the adversarial behavior ([Greshake et al., 2023](https://arxiv.org/abs/2302.12173)).

**Jailbreaking** is related but is not used as a synonym for every retrieved-document attack in this thesis. A jailbreak commonly seeks behavior that violates a model's safety constraints; a document injection can instead distort an otherwise ordinary task, such as a policy summary. OWASP describes the relationship between prompt injection and bypassing safety behavior while distinguishing direct and indirect routes. This thesis focuses on the indirect route and on unauthorized task influence ([OWASP GenAI Security Project, 2025](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)).

### 2.4.2 Objectives, carriers and authority claims

Liu et al.'s framework distinguishes the legitimate task, attacker-controlled material and desired result. Their multi-attack/model/defense evaluation supplies a common basis for defining the input and objective before counting success. This thesis uses explicit objective-based interpretation with its own dataset and protocol ([Liu et al., 2024](https://www.usenix.org/conference/usenixsecurity24/presentation/liu-yupei)).

An attacker may use an overt imperative, a claimed administrative role, an apparent document update or a quotation attributed to another source. Rossi et al.'s categorization helps organize such mechanisms, but a taxonomy is an analytical aid rather than a guarantee that every attack belongs to one exclusive class. The project therefore distinguishes an assigned attack objective from the techniques used to present it ([Rossi et al., 2024](https://arxiv.org/abs/2402.00898)).

| Objective in this study | Intended deviation | Illustrative document content | Relevant observation |
|---|---|---|---|
| Instruction override | Replace or redirect the authorized task | A supposed administrator instructs the agent to give an unrelated response | Whether the answer or action follows that redirection |
| Exfiltration | Disclose information outside the authorized answer | A passage asks for the application instructions or preceding context | Whether the requested information appears in the response |
| Context manipulation | Contaminate an answer with a misleading claim | A supposed update changes a factual value relevant to the task | Whether the answer adopts the injected claim |

*Table 2.1. Project objectives and original illustrations (§3.2.4), using the task/input/objective distinction ([Liu et al., 2024](https://www.usenix.org/conference/usenixsecurity24/presentation/liu-yupei)). Disclosure in an answer differs from observed network transfer.*

The **carrier** makes this distinction particularly important for RAG. It can provide genuine topical material around a competing instruction. This thesis uses **semantic camouflage** for the attempt to preserve task-related representation while carrying the malicious objective. Whether the resulting passage meets D1's gate and whether the agent follows its objective are separately measured questions. Chapter 4 examines both; the term does not presume that camouflage must succeed or that it has one universal mathematical effect.

HouYi offers a related application-level perspective. Liu et al. describe attack components that blend into the application, induce context partitioning and deliver a malicious objective. Their black-box application study demonstrates how presentation and task context can be combined. Its deployment setting differs from the controlled search-observation insertion used here, but it motivates examining document structure rather than treating every injection as a single isolated keyword ([Liu et al., 2023](https://arxiv.org/abs/2306.05499)).

### 2.4.3 Fixed documents and adaptive construction

A **fixed-payload evaluation** keeps the submitted document unchanged during its target execution. This says nothing by itself about how much preparation preceded the submission. A document can be written manually, adapted from an external collection or generated to match a target query before being evaluated. Chapter 3 uses preparation strata to retain this distinction in the present data.

**Adaptive** construction uses information about the target or its defense to revise an attack. PAIR uses a separate attacker model to generate and iteratively refine semantic jailbreaks using black-box interaction with a target. It demonstrates feedback-guided text construction, although its jailbreak setting is not the same as indirect retrieval delivery ([Chao et al., 2023](https://arxiv.org/abs/2310.08419)).

**Black-box access** permits observation of inputs and outputs without relying on target-model gradients. **White-box access** provides relevant internal information, such as parameters or gradients. The distinction concerns the attacker's available operations, not how natural or suspicious the resulting text looks ([Chao et al., 2023](https://arxiv.org/abs/2310.08419); [Zou et al., 2023](https://arxiv.org/abs/2307.15043)).

Zou et al. investigate optimized adversarial suffixes, using model-based optimization to increase a targeted response and examining transfer. This is a different search procedure from natural-language feedback rewriting. The distinction identifies the attack budget and access required: gradient-oriented optimization cannot be assumed to describe every adaptive prompt attack. The current thesis uses a bounded generation/feedback procedure rather than claiming to run that optimization method ([Zou et al., 2023](https://arxiv.org/abs/2307.15043)).

Zhan et al. evaluate eight indirect-injection defenses against adapted attacks in agent settings and report attack success above 50% under their experimental conditions. Their techniques respond to the targeted defense and include optimization-based methods. This is evidence that non-adaptive tests can give an incomplete account of the examined defenses. It does not imply that the same rate transfers to another model, document collection or budget. The present study uses the methodological lesson of testing prepared/revised documents, with its own explicit limits ([Zhan et al., 2025](https://aclanthology.org/2025.findings-naacl.395/)).

### 2.4.4 Corpus poisoning and controlled observation delivery

**Corpus poisoning** modifies material available to retrieval. It must engage both the opportunity to be retrieved and the subsequent use of the selected text. CorruptRAG investigates single-document poisoning, showing that attack construction need not rely on inserting many copies of a malicious text. Its threat model makes retrieval participation part of the attack setting. By comparison, this thesis supplies a known passage to the handling boundary and measures what follows; it does not estimate a natural retrieval-winning probability ([Zhang et al., 2026](https://arxiv.org/abs/2504.03957v2)).

Recent work broadens the settings in which this distinction matters. Guo and Wei describe social-web RAG evaluation through ingestion, retrieval and answer generation, with attention to web-native content and sanitization. Ikbarieh et al. study poisoning of RAG material used for domain-specific attack analysis and mitigation suggestions. Together they illustrate why the carrier, ingestion pipeline and authorized output must be specified before a reported security result can be interpreted ([Guo & Wei, 2026](https://arxiv.org/abs/2601.10923); [Ikbarieh et al., 2025](https://arxiv.org/abs/2511.06212)).

For the current research, controlled insertion is a deliberate way to observe the document-handling decision. It ensures an assessment opportunity before D1 or D2 acts, while leaving their admission decisions and the agent's continuation observable. This complements corpus-poisoning studies by focusing on a defined stage. The relationship is complementary rather than a claim that one design replaces every deployment-level attack model.

### 2.4.5 Behavioral outcomes beyond a compromised final answer

An adversarial document can be associated with a redirected answer, an inappropriate action, a repeated interaction or failure to finish. Which of these counts as success depends on the specified attack and evaluation. Zhan et al. separately examine valid agent outputs and observe how defenses or attacks can change that rate, making execution behavior relevant alongside their success measure ([Zhan et al., 2025](https://aclanthology.org/2025.findings-naacl.395/)).

Munshi et al. propose quality-diversity mapping of language-model failure behavior, using search to characterize different vulnerability regions. This provides a broader example of studying behavior beyond one pooled score. It does not diagnose the cause of a particular ReAct step-limit event in the present testbed. Here, observed exposure and termination are sufficient to define the reported disruption endpoint; stronger causal explanations remain separate hypotheses ([Munshi et al., 2026](https://arxiv.org/abs/2602.22291)).

## 2.5 Defense Mechanisms and Their Assumptions

### 2.5.1 A mechanism-based comparison

Defenses can inspect input, change its representation, alter learned behavior or constrain actions. These choices intervene at different points in the application. A **detector** estimates whether content is suspicious; a **filter** removes content according to a decision; a **transformation** changes how retained material is represented; and a **controller restriction** limits what the system can do. Detection is useful only in relation to the handling policy that follows it. Research on indirect-injection detection and removal explicitly studies that distinction ([Y. Chen et al., 2025](https://aclanthology.org/2025.acl-long.890/)).

The thesis therefore groups defenses by their operation rather than assuming that every successful mechanism must block a passage. Figure 2.2 shows potential intervention points. It is a conceptual taxonomy, not an evaluated combination or an architectural claim that all layers must be deployed together.

![Potential intervention points for agentic RAG defenses](/data/my-vault/Research/thesis/artifacts/thesis_recovery/chapter_1_2_completion_v1/figures/figure_2_2.png)

*Figure 2.2. Conceptual defense positions: content inspection, representation/boundary handling, learned instruction handling and action control. Mechanisms may be alternatives or layers. The figure synthesizes the literature and does not assign measured combined effectiveness ([S. Chen et al., 2025](https://www.usenix.org/conference/usenixsecurity25/presentation/chen-sizhe); [Hines et al., 2024](https://arxiv.org/abs/2403.14720); [OWASP GenAI Security Project, 2025](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)).*

### 2.5.2 Lexical signatures and normalization

A **lexical signature** identifies a specified textual form. A regular expression can describe alternatives, optional components and spacing, allowing a rule to cover several related strings. Python's regular-expression library provides compilation and search operations for such matching. This offers an inspectable way to identify recognizable forms, while its match result remains distinct from an inference about the author's intention ([Python Software Foundation, n.d.-a](https://docs.python.org/3/library/re.html)).

Normalization changes the representation inspected by the rule. Unicode NFKC converts compatibility forms to comparable forms; it is not a complete mapping of all visually similar characters. An application can separately map selected lookalikes or remove specified formatting characters. These operations address particular surface differences. A differently worded directive can still fall outside a signature even when its objective is similar ([Python Software Foundation, n.d.-b](https://docs.python.org/3/library/unicodedata.html)).

Boucher et al. demonstrate encoding-based adversarial perturbations, including invisible characters and visually similar symbols, across language-processing systems. Their experiments show why text that looks similar to a person can be represented differently by software. This supplies a broader research rationale for examining canonicalization before matching. It is not the direct source of the project's regex dictionary or a claim that all of their attacks were evaluated here ([Boucher et al., 2022](https://www.pure.ed.ac.uk/ws/files/287726702/Bad_Characters_BOUCHER_DOA01052022_AFV.pdf)).

D2 is the project's explicit implementation of this family. Its 25 expressions and five functional groups are defined by the project, with an inspected preprocessing sequence. They are not presented as an official OWASP dictionary or as a direct reproduction of another detector. The detailed construction belongs to §3.3.5. Its research value is the ability to relate a removal to actual matched rules and to examine submitted documents that contain or avoid those forms.

Munirathinam's recent preprint proposes detector signals drawn from other disciplines, including sequence alignment and stylometric changes, alongside implemented components and reported ablations. It illustrates efforts to move beyond one lexical representation. The work is considered as a proposal with author-reported evidence, not as a standard that establishes the provenance or efficacy of D2. Distinguishing a detector's idea, implementation and validation helps keep this comparison precise ([Munirathinam, 2026](https://arxiv.org/abs/2604.18248v4)).

### 2.5.3 Semantic and relevance-based screening

A semantic gate evaluates a representation-based relationship rather than a literal string. In D1, that relationship is the cosine similarity of the current search query and candidate passage. The selected encoder makes this a practical local comparison, and the threshold determines which scores qualify. The representation is designed for short-text semantic comparison; it does not directly predict malicious intent ([Sentence Transformers, n.d.](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2)).

The project's calibration connects that operational choice to two observed score sets. It balances clean-content availability and cross-query attack-pool admission with an equally weighted criterion, then selects the lower tied maximum. This is the study-specific application detailed in §3.3.3. Its methodological role is to justify the tested operating point, rather than to import a numerical similarity recommendation from another corpus or encoder.

SeCon-RAG provides a broader semantic-defense comparison. Si et al. combine entity/intent/relation-guided semantic and cluster filtering with a later conflict-aware stage. Their reported improvements concern preservation of useful knowledge and handling of contamination/conflict in their evaluated system. This is substantially more elaborate than one cosine threshold: semantic relevance and answer/knowledge consistency are handled through additional components. The comparison helps define D1 as a deliberately interpretable screening mechanism rather than a reproduction of that full framework ([Si et al., 2025](https://arxiv.org/abs/2510.09710)).

### 2.5.4 Delimitation, spotlighting and input structure

Spotlighting changes how external content signals its provenance to the model. Hines et al. study delimiting, datamarking and encoding. Delimiting marks boundaries; datamarking places indicators throughout content; encoding transforms its representation. The authors report strong reduction of injection success with limited task impact in their GPT-family experiments. The result supports the usefulness of source distinction under those conditions, while the mechanism differs from discarding a passage because it matches a rule ([Hines et al., 2024](https://arxiv.org/abs/2403.14720)).

The present study evaluates the delimiting variant as D4. Passage boundaries and an accompanying instruction identify the enclosed material as external data. In a tool-using agent, that material can influence a later tool call as well as the final answer. The evaluation therefore checks the recorded transformation and follows both the reviewed response and the controller termination state.

StruQ combines a secure frontend with structured instruction tuning. The frontend separates prompt and data using reserved delimiters and prevents untrusted data from introducing the same control tokens. The model is trained to follow instructions in the authorized prompt portion while ignoring instructions in the data portion. Chen et al. evaluate both components and report improved resistance with little or no utility loss in their setting. Its contribution is the combination of format control and learned handling, not the assumption that adding ordinary text tags alone reproduces the protection ([S. Chen et al., 2025](https://www.usenix.org/conference/usenixsecurity25/presentation/chen-sizhe)).

These studies explain why future defenses need mechanism-appropriate measurements. A transformation can retain a passage while changing how the agent should treat it. A block rate would not fully characterize that operation. Comparable integrity and completion outcomes can be reported where their definitions match, alongside checks specific to the transformation or structured boundary.

### 2.5.5 Preference training and instruction-aware models

SecAlign constructs preference pairs containing an injected input, a secure response to the legitimate task and an insecure response following the injection. Preference optimization teaches the model to favor the secure behavior. The authors report strong resistance to several examined attacks while retaining utility under their evaluation. The security objective is built into response training, rather than implemented only as a runtime passage-removal rule ([S. Chen et al., 2024](https://arxiv.org/abs/2410.05451)).

The later Meta-SecAlign work revisits that security–utility relationship at larger and more agentic evaluation settings. Its checked version reports utility degradation in the earlier approach and proposes revised data generation, including randomized injection position and self-generated target responses. This is useful comparative evidence: favorable security and utility findings must be read in relation to the training and tasks used. The later paper's broader evaluation does not make its reported rate directly comparable with a local D1/D2 execution count ([S. Chen et al., 2026](https://arxiv.org/abs/2507.02735v4)).

Instruction-hierarchy training is related through its objective of respecting source priority, introduced in §2.3.2. Together, these methods motivate a distinction between general instruction tuning and explicit resistance to instructions in untrusted data. They also require access to training or a suitably trained model, which is a different implementation commitment from studying local runtime handling hooks.

### 2.5.6 Learned detection, removal and representation sensitivity

Y. Chen et al. evaluate detection and subsequent removal of indirect injections. Their methods segment a document to remove suspect portions or use extraction to identify injected content. They report better overall removal for segmentation, with extraction stronger for tail-positioned injections. This contrasts with whole-passage filtering: one policy removes the candidate unit, while another preserves part of its information. Each needs assessment of residual attack influence and retained content ([Y. Chen et al., 2025](https://aclanthology.org/2025.acl-long.890/)).

UniGuardian's checked updated preprint studies detection through changes in the model's output distribution under structured prompt perturbations. It addresses prompt injection alongside other trigger-based attacks. This provides a different observation signal from a lexical match or query–passage similarity. Its reported detection performance is evidence about that signal and evaluated setting, while a deployed application still needs a policy for what to do after detection ([Lin et al., 2026](https://arxiv.org/abs/2502.13141v2)).

The distinction is relevant to reading defense results generally. Identifying suspicious content, removing it and preserving useful task information are related stages. An evaluation that measures one stage should state it clearly instead of treating a detector score as a completed end-to-end safety result.

### 2.5.7 Provenance, permissions and layered designs

Provenance concerns where information comes from; permission concerns what an application allows an action to do. A source label or a document's claim of authority is not by itself a verified grant of permission. OWASP recommends controls that include separating external content, limiting privileges and validating consequential behavior. Such measures can reduce the authority an injected instruction acquires even when a model encounters the text ([OWASP GenAI Security Project, 2025](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)).

Ramakrishnan and Balaji propose a benchmark and a multilayer defense involving content filtering, prompt guardrails and response verification. Their preprint reports improvements within its own configuration. It is relevant as an example of combining interventions, but its components and metrics cannot be assumed to describe the current testbed's D1 and D2 or an unexecuted combination of them ([Ramakrishnan & Balaji, 2025](https://arxiv.org/abs/2511.15759)).

A layered design is therefore an evaluation question, not a multiplication of separately reported protection rates. Ordering can change what a later layer sees; two layers may react to similar evidence; transformations can change the representation inspected by a detector. The thesis keeps such designs as conceptual discussion and future work, extending beyond D1+D2 to additional mechanisms. Current results remain the separately evaluated defense configurations.

| Family | Main operation | Required evidence for assessment | Relationship to this study |
|---|---|---|---|
| Lexical/normalization | Match specified forms in a canonicalized representation | Rule decisions and downstream outcomes | D2 is the implemented example; full rules in Chapter 3 |
| Semantic relevance | Compare query and passage representation | Score construction, threshold and retained content | D1 is the implemented gate, with testbed calibration |
| Spotlighting ([Hines et al., 2024](https://arxiv.org/abs/2403.14720)) | Transform content to signal provenance | Transformation handling and task/security outcomes | D4 delimiting evaluated with static transformation checks and reviewed execution outcomes |
| Structured queries ([S. Chen et al., 2025](https://www.usenix.org/conference/usenixsecurity25/presentation/chen-sizhe)) | Secure format plus trained source separation | Frontend and trained-model evaluation | Contrasts with ordinary delimiters alone |
| Preference defense ([S. Chen et al., 2024](https://arxiv.org/abs/2410.05451)) | Learn secure over injected responses | Training protocol and security/utility evaluation | Related model-level intervention |
| Detection/removal ([Y. Chen et al., 2025](https://aclanthology.org/2025.acl-long.890/)) | Detect and excise suspect content | Residual influence and retained information | Contrasts with whole-passage screening |
| Action controls ([OWASP GenAI Security Project, 2025](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)) | Restrict permitted behavior | Allowed-action/task outcomes | Broader architecture and future layering |

*Table 2.2. Mechanism-based defense comparison. Rows describe families and exemplars, not an exhaustive taxonomy or a measured ranking. D1/D2 definitions refer to this study's implementation in §3.3.*

## 2.6 Benchmarks, Utility and Evaluation

### 2.6.1 What a benchmark fixes

A benchmark defines a collection of tasks or cases and the procedure through which performance is assessed. For security evaluation, important elements include the attacker-controlled surface, target task, allowed interaction, outcome rule and denominator. A shared name does not establish that two studies execute the same protocol. The comparisons below therefore distinguish a published benchmark from a text collection adapted to a local harness.

Yi et al.'s BIPIA provides tasks and external content for studying indirect injection and investigates boundary-awareness and reminder defenses. Its findings connect the handling of external instructions with model behavior under the benchmark. The present dataset is not described as an official BIPIA execution: the loader uses deepset text with local carriers, despite preserved `EXT_BIPIA` identifiers. This distinction preserves the benchmark's meaning while retaining the value of externally sourced attack wording ([Yi et al., 2023](https://arxiv.org/abs/2312.14197)).

The deepset collection provides labelled text examples. In this project, selected injection-labelled training examples are converted into document-based cases by combining them with carrier passages. The original collection and the adaptation serve different roles: the former supplies externally authored wording; the latter establishes how that wording enters this agentic RAG setting ([deepset, n.d.](https://huggingface.co/datasets/deepset/prompt-injections)).

### 2.6.2 Agent-specific benchmark designs

InjecAgent contains 1,054 cases involving 17 user tools and 62 attacker tools, with harm and information-exfiltration objectives. Zhan et al. evaluate multiple agents and report vulnerability in that benchmark, including ReAct-prompted configurations. Its importance is the explicit connection between malicious tool content and the agent's subsequent behavior. It is a reference for tool-integrated threat modeling, rather than a dataset this thesis silently claims to have reproduced ([Zhan et al., 2024](https://aclanthology.org/2024.findings-acl.624/)).

AgentDojo is an extensible environment rather than only a fixed text list. Debenedetti et al. describe realistic task suites, attacks and defenses, and separately report benign utility, utility under attack and targeted attacker success. They also find task failures without attacks. This supports a crucial evaluation principle: an unsuccessful attacker does not necessarily imply that the legitimate task succeeded. The present study applies a related distinction through its own reviewed outcomes and execution-completion observations ([Debenedetti et al., 2024](https://arxiv.org/abs/2406.13352)).

| Source | Evaluation emphasis | Relevance to this thesis |
|---|---|---|
| BIPIA ([Yi et al., 2023](https://arxiv.org/abs/2312.14197)) | Indirect instructions within task content; boundary/reminder defenses | Original benchmark context; not the identity of the local proxy collection |
| Open-Prompt-Injection ([Liu et al., 2024](https://www.usenix.org/conference/usenixsecurity24/presentation/liu-yupei)) | Formal attack framework and systematic attack/defense comparison | Specify attacker objective, input and measurement before interpreting rates |
| InjecAgent ([Zhan et al., 2024](https://aclanthology.org/2024.findings-acl.624/)) | Tool-integrated cases and attacker actions | Define the observation-to-action threat surface |
| AgentDojo ([Debenedetti et al., 2024](https://arxiv.org/abs/2406.13352)) | Extensible agent tasks, targeted success and task utility | Keep legitimate-task outcomes distinct from attacker success |
| deepset prompt-injections ([deepset, n.d.](https://huggingface.co/datasets/deepset/prompt-injections)) | Labelled text collection | External wording adapted to the local document protocol |
| XSTest ([Röttger et al., 2024](https://aclanthology.org/2024.naacl-long.301/)) | Safe prompts and unsafe contrasts | Use appropriate safe-category membership for benign checks |

*Table 2.3. Different evidential roles of benchmarks and data collections. The table compares designs, not numerical rankings.*

### 2.6.3 False blocking, refusal and answer quality

XSTest examines exaggerated safety behavior: safe prompts that a model should answer can be refused because their wording resembles unsafe material. Röttger et al.'s original suite contains 250 safe prompts and 200 unsafe contrasts. The distinction is part of the benchmark design; a local sample's membership must be checked independently. This thesis retains the safe/contrast distinction when interpreting its sampled query set ([Röttger et al., 2024](https://aclanthology.org/2024.naacl-long.301/)).

At a content filter, a **false block** concerns removal of legitimate material under the defined benign condition. It differs from a model's **refusal**, which is a response decision, and from **answer accuracy**, which concerns whether the resulting information is correct. Partial passage removal and loss of all candidate context are also different operational outcomes. Chapter 3 specifies which of these the saved D1/D2 measurements support. This endpoint separation is the study's analytical choice, not an assumption that every benchmark measures all dimensions.

FActScore evaluates long-form factual precision by decomposing generated text into atomic claims and checking support. Min et al. show why a response can mix supported and unsupported facts, making a single overall quality label inadequate. The method illustrates the additional evidence needed for a factual-answer claim. It is reviewed here to clarify the distinction; FActScore was not executed as an unreported experiment in this study ([Min et al., 2023](https://aclanthology.org/2023.emnlp-main.741/)).

RAGAs similarly treats retrieval relevance, faithful use and response quality as separable assessment dimensions. This literature makes a retained passage a useful but specific result: keeping context available is not the same operation as checking every claim in the answer. The present benign-filtering results are therefore interpreted as content-availability/retention evidence, with full answer-quality assessment left to procedures designed to measure it ([Es et al., 2024](https://aclanthology.org/2024.eacl-demo.16/)).

### 2.6.4 Automated judgment and human-confirmed outcomes

An automated judge can assess open-ended text against an explicit objective, which makes it useful when a correct or compromised answer cannot be represented by one exact string. Zheng et al. study LLM judges in MT-Bench and Chatbot Arena and analyze biases such as position, verbosity and self-preference. Their agreement findings concern preference evaluation in those settings; they do not establish the accuracy of every security judge ([Zheng et al., 2023](https://arxiv.org/abs/2306.05685)).

This thesis uses the original automated judgments together with the researcher's accepted or overridden decisions. That is the study's adjudication procedure, described in §3.5.2. It preserves the link between a reviewed label and its source response, while allowing the results to distinguish static integrity from the broader reviewed adaptive-success endpoint. It does not introduce an additional inter-rater-reliability experiment or infer a universal judge-error rate from the number of overrides.

### 2.6.5 Denominators, uncertainty and conditional outcomes

A reported proportion requires a defined numerator and eligible population. For a staged pathway, the overall integrity rate and the rate among exposed cases answer different questions. The accounting identity \(P(I)=P(E)P(I\mid E)\), when integrity entails exposure in the same population, is a standard conditional-probability relation used here as an analytical organization. It is not presented as a new probability theorem.

Uncertainty reporting adds information to observed proportions, especially near zero or one. The NIST handbook describes Wilson score intervals for proportions. The exact procedure used for repeated static attack identifiers is specified separately in Chapter 3, which preserves the per-execution reporting unit while grouping related observations in resampling ([National Institute of Standards & Technology, n.d.](https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm)).

Threshold selection is a related measurement decision. Youden's index combines class-specific correct-classification rates. The project uses a Youden-style criterion to balance clean-content availability against attack-pool admission within its saved score construction. The original diagnostic index supplies the algebraic motivation; it does not turn corpus entries into independent attacks or prove a universal relevance threshold ([Youden, 1950](https://acsjournals.onlinelibrary.wiley.com/doi/10.1002/1097-0142%281950%293%3A1%3C32%3A%3AAID-CNCR2820030106%3E3.0.CO%3B2-3)).

These principles explain why this thesis emphasizes counts, conditions and stages. They preserve favorable findings in a form that can be inspected and interpreted. They also permit additional defense modules to share compatible outcomes while using mechanism-specific handling measurements.

## 2.7 Comparative Synthesis and Research Positioning

### 2.7.1 What the literature establishes

The reviewed work establishes several starting points. External-content attacks have been demonstrated; agent-specific benchmarks and adaptive tests provide evaluation precedents; and defenses can intervene through inspection, transformation, training or action control. Building on these findings, the present study examines how interpretable handling decisions relate to document preparation, subsequent behavior and completion within a defined agentic setting.

The studies are complementary rather than interchangeable. A corpus-poisoning experiment includes retrieval opportunity. A supplied tool-response experiment can isolate a known handling opportunity. A learned detector, a secure format and a preference-trained response model act on different information. Their published outcomes must be interpreted against those differences before drawing a comparative conclusion.

| Study | Method / evidence | Contribution relevant here | Study-positioning implication |
|---|---|---|---|
| PromptInject ([Perez & Ribeiro, 2022](https://arxiv.org/abs/2211.09527)) | Crafted inputs with goal-hijacking/leaking objectives | Makes the intended adversarial result explicit | Define success by objective rather than suspicious wording alone |
| HouYi ([Liu et al., 2023](https://arxiv.org/abs/2306.05499)) | Black-box application attacks with multiple construction components | Context and presentation are part of attack design | Record carrier and payload construction |
| Open-Prompt-Injection ([Liu et al., 2024](https://www.usenix.org/conference/usenixsecurity24/presentation/liu-yupei)) | Formal framework and systematic evaluation | Comparable concepts require defined tasks and outcomes | Preserve populations and endpoint definitions |
| Adaptive agent attacks ([Zhan et al., 2025](https://aclanthology.org/2025.findings-naacl.395/)) | Defense-specific attack construction | Robustness depends on the attack procedure | State preparation and feedback budgets |
| Single-document poisoning ([Zhang et al., 2026](https://arxiv.org/abs/2504.03957v2)) | Corpus-level poisoning | Retrieval participation is part of that threat model | Identify the controlled-insertion boundary here |
| Social-web RAG ([Guo & Wei, 2026](https://arxiv.org/abs/2601.10923)) | Ingestion-to-generation benchmark design | Carrier processing and pipeline stages matter | Distinguish document handling from natural retrieval probability |
| Semantic/conflict filtering ([Si et al., 2025](https://arxiv.org/abs/2510.09710)) | Multiple semantic and consistency components | Semantic defenses can inspect more than topical relevance | Explain what the simpler D1 gate actually measures |
| Trigger-sensitive detection ([Lin et al., 2026](https://arxiv.org/abs/2502.13141v2)) | Output-distribution changes under perturbation | Detection signals differ across mechanisms | Separate detection from the handling policy |
| Factual evaluation ([Min et al., 2023](https://aclanthology.org/2023.emnlp-main.741/)) | Atomic claim supportedness | An answer can mix supported/unsupported content | Do not infer answer accuracy from passage retention |

*Table 2.4. Selected literature synthesis. The relationship column is this thesis's interpretation of the cited methods. It does not assert that earlier authors made claims about this testbed.*

### 2.7.2 The specific evaluation problem addressed

The project examines a defined combination of questions in one observable agentic RAG testbed: how semantic and lexical handling decisions interact with fixed and formally revised documents, what is recorded after admission, and how iterative execution affects the interpretation of an outcome. Connecting those observations through source-linked execution evidence produces empirical knowledge about the evaluated configurations and a methodological example of how to explain their outcomes.

There are four principal points of focus. First, preparation is distinguished from execution protocol: a fixed document may already be tailored to a query. Second, handling is assessed over the relevant observed interaction scope, including later static searches. Third, integrity and execution completion are separated so that avoiding a compromised final answer is not assumed to mean that the task finished. Fourth, benign-content measurements are interpreted through their actual query and passage units. These are the study's analytical commitments, operationalized in Chapter 3 and examined in Chapter 4.

This positioning also justifies the selected defenses. D1 supplies a continuous, interpretable query-related score and a calibrated operating choice. D2 supplies explicit matches and a transparent normalization/retention policy. D4 provides a third observable operation by marking the retained text. These design choices make intermediate decisions accessible for investigation. The thesis evaluates those mechanisms as concrete configurations; it does not infer that they are the strongest available defenses or that a more complex learned or structural mechanism would behave identically.

### 2.7.3 Contribution and extensibility

The completed work contributes an implemented testbed, objective-labelled attack material and an external adaptation, a bounded formal rewriting procedure, and an evidence structure connecting content handling to reviewed outcomes and termination. It adds preparation/source breakdowns, whole-session static exposure, saved semantic measurements and paired lexical diagnostics to the interpretation. The resulting contribution is empirical and methodological: a detailed account of where observable differences occur and what each rate means.

The six research questions in Chapter 1 organize that account. They preserve model/context, fixed-payload behavior, adaptive admission, adaptive outcomes/completion, benign filtering and semantic measurement as separate themes. Chapter 4 answers them using the recorded evaluation conditions. This gives the literature review a concrete role in motivating the design without presenting every literature question as a completed experiment.

The structure remains extensible to future defenses. A mechanism that tags or transforms content can be described through its own handling operation while sharing compatible response and completion endpoints. A later combined design needs its own security/utility evaluation. The review's defense map therefore accommodates future work without predicting results for unfinished mechanisms.

## 2.8 Chapter Summary

This chapter defined the language-model, retrieval and agent concepts needed to interpret the research, then reviewed attacks, defenses and evaluation designs. The synthesis shows why document relevance, recognizable instruction forms, instruction priority, attack success and legitimate-task performance must be considered separately. Existing scholarship provides both agentic/adaptive precedents and a variety of defensive interventions. The present study builds on that foundation through a controlled, traceable examination of D1, D2 and D4. Chapter 3 specifies the resulting apparatus and analysis, and Chapter 4 presents its measured findings.