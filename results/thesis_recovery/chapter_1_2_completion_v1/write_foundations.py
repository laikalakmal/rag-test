"""C12-04 foundations for the critical narrative review."""
from workflow import P,mark
(P/'chapter2_parts').mkdir(exist_ok=True)
text=r'''# Chapter 2: Related Research

This chapter establishes the concepts needed to understand the experiments and positions the study within research on retrieval, language-model agents and indirect prompt injection. It examines what earlier methods do, the evidence used to assess them and the relationship between their assumptions and the present testbed. The review progresses from foundations to attacks, defenses, evaluation and comparative synthesis.

## 2.1 Review Approach and Terminology

### 2.1.1 Organization and selection of literature

The chapter uses a targeted critical narrative review. Foundational publications explain language models, retrieval and agent execution. Security studies establish attack capabilities and defense mechanisms. Benchmark and evaluation papers clarify what different outcome measures mean. Original publications, proceedings and official model, dataset and software documentation provide the cited evidence. Recent preprints are identified in the references rather than presented as established standards.

The organizing question is how each source helps explain the pathway from external document content to agent behavior. For an attack, this requires identifying the controlled input, targeted behavior and available feedback. For a defense, it requires identifying what is inspected or changed and how protection is measured. For an evaluation, it requires identifying the task, denominator, judge and utility endpoint. This common reading structure supports comparison without treating unlike headline percentages as directly interchangeable.

The review does not claim an exhaustive systematic search or a meta-analysis. Its contribution is a source-linked synthesis relevant to the implemented research questions. The comparison tables distinguish published findings from the present study's design and results. Detailed implementation and evidence provenance belong to Chapter 3; the actual D1/D2 measurements belong to Chapter 4.

### 2.1.2 Working vocabulary

Terms have specific roles in this thesis. A **task** is the authorized objective; an **instruction** requests behavior; **reference content** supplies information for interpretation. A **passage** or **chunk** is a unit of document text. An **attack payload** is adversarial content; its **carrier** is the surrounding delivery material. These working distinctions separate the legitimate objective, supplied data and attacker-desired result @cite{openprompt}.

An **agent** in this thesis is a model-driven system operating through a controller and tools, not an assertion of unrestricted autonomy. **Exposure** means that the relevant supplied content becomes available in the observed model interaction; **compliance** concerns the response to an injected objective. **Completion** concerns the execution's termination. Chapter 3 gives their operational definitions. The literature motivates separating these concepts because tool-mediated attacks and ordinary task execution can have different outcomes @cite{agentdojo}.

## 2.2 Language Models and Retrieval Foundations

### 2.2.1 Language models, context and instruction following

A language model assigns probabilities to text continuations. A **large language model (LLM)** applies language modeling at a scale that supports varied language tasks. Its **parameters** are numerical values learned during training; the **context** is the input supplied for a particular generation. The trained model provides learned patterns, while the context supplies the immediate task and information. The Transformer introduced by Vaswani et al. uses attention to relate sequence positions. That architecture provides a foundation for later models, but attention alone does not specify which application's text should have authority @cite{vaswani}.

Instruction following is also a learned behavior. Ouyang et al. combine supervised demonstrations with human preferences and reinforcement learning to improve responses to users' instructions. **Supervised fine-tuning** learns from examples of desired input–output behavior. **Reinforcement learning from human feedback**, or RLHF, uses preference information to guide further optimization. Their InstructGPT study demonstrates improved human preference and related behavior under its evaluation; it does not establish a universal defense against instructions embedded in external data @cite{rlhf}.

**Direct preference optimization**, or DPO, is another way to learn from preferred and dispreferred responses. Rafailov et al. formulate a direct objective that avoids the separate reinforcement-learning procedure used in conventional RLHF. The distinction matters when discussing how model behavior is shaped, but it cannot be assigned to a local runtime name without evidence about that model artifact. In the present study, published family characteristics motivate comparative observation; the experiments do not manipulate the training procedure as an independent variable @cite{dpo}.

This separation prevents a common interpretive shortcut. A model that performs well in ordinary dialogue may still fail to follow a controller's action grammar, and an instruction-tuned model can still encounter conflicting instructions from a document. Training descriptions provide context for hypotheses; the recorded actions, answers and termination supply the evidence used in this thesis.

### 2.2.2 Retrieval-augmented generation

Retrieval-augmented generation combines a generator with information retrieved from an external collection. Lewis et al. formulate RAG using parametric and nonparametric memory: the model's learned parameters and a retrievable store of passages. Their experiments improve knowledge-intensive question answering and generation relative to their baselines. The important distinction for this thesis is that a response can depend on supplied document content as well as the generator's training. Retrieval can support knowledge access and provenance; it does not make every retrieved statement trustworthy @cite{lewis}.

In a practical retrieval pipeline, source documents are divided into passages, represented for search, stored with metadata and selected for a query. The selected text becomes part of the material used to generate an answer. These stages introduce different questions: whether an appropriate passage is selected, whether its information is reliable and whether the answer uses it appropriately. RAGAs explicitly separates context relevance, faithful use and generated-response quality in its evaluation framework @cite{ragas}.

The thesis uses “RAG” for this retrieval-supported application pattern. It does not claim to reproduce every training and marginalization detail of the original Lewis et al. model. Its implementation combines a local vector index, a search tool and a response-generating agent. This distinction allows foundational RAG research to explain the design while Chapter 3 specifies the actual apparatus.

### 2.2.3 Dense retrieval, embeddings and passages

An **embedding** represents text as a fixed-length vector. A **dense retriever** compares learned query and passage representations to find related material. Karpukhin et al.'s Dense Passage Retrieval uses separate encoders for questions and passages and evaluates retrieval for open-domain question answering. Its central contribution is evidence that learned dense representations can support effective passage selection. A relevance score produced for that purpose is not a classifier of whether a passage's instructions are authorized @cite{dpr}.

Sentence-BERT provides another relevant foundation. Reimers and Gurevych train sentence representations using Siamese/triplet network structures so that sentences can be embedded and compared efficiently. “Siamese” here refers to related network branches used to learn comparable representations. This avoids requiring every possible sentence pair to be processed jointly when performing similarity search. The resulting geometry is useful for semantic comparison; its intended role is not to assign instruction priority @cite{sbert}.

The MiniLM work of Wang et al. addresses model compression through self-attention distillation. A smaller **student** learns from a larger **teacher**, providing a route to compact representations. The specific `all-MiniLM-L6-v2` sentence-transformer used by the testbed is documented separately as a 384-dimensional encoder for sentences and short paragraphs. The compression paper explains the model family, while the model card identifies the particular representation used in this project @cite{minilm} @cite{minilmcard}.

For nonzero vectors \(u\) and \(v\), cosine similarity is

\[
s(u,v)=\frac{u^\top v}{\lVert u\rVert_2\lVert v\rVert_2}.
\]

The numerator is their dot product, and the denominator removes the effect of vector length. When vectors are normalized to unit length, the dot product equals cosine similarity. This is the relationship used by normalized inner-product retrieval in the testbed. The FAISS index documentation explicitly identifies `IndexFlatIP` as exhaustive inner-product search, including its use for cosine comparisons after normalization @cite{faissdocs}.

### 2.2.4 Vector indexes and the meaning of relevance

A vector index supplies the data structure and algorithms for similarity search. Johnson et al. investigate efficient high-dimensional nearest-neighbor search, including exact and approximate settings. Their work explains why specialized indexing matters for searching large collections. It does not imply that this thesis uses the same hardware, achieves their throughput or executes their billion-vector benchmark @cite{faisspaper}.

The distinction between a vector and its passage is operationally important. A search returns candidate positions and scores; application metadata supplies the text, source and title that the agent reads. A **top-\(k\)** result is a bounded list of candidates ranked by the chosen similarity measure. A threshold imposes an additional admission condition. These are selection operations, while the task's security depends on what the application and generator subsequently do with the selected text. Chapter 3 identifies the actual five-candidate retrieval and forced-insertion sequence.

This produces a central conceptual distinction for the research. A passage can be related to a question while containing a misleading statement or a competing command. Relevance answers “is this text associated with the topic?”; authorization answers “should this part of the text control the task?” The D1 evaluation investigates their relationship in the implemented setting. The distinction is an analytical reason to examine both screening decisions and downstream behavior rather than assuming that successful retrieval establishes secure instruction handling.

## 2.3 Agents, Tools and Trust Boundaries

### 2.3.1 From retrieval-supported answering to tool interaction

A language model can use an external tool to obtain information or perform an operation beyond text generation. An **application programming interface (API)** specifies how software requests an operation and receives its result. Toolformer trains models to decide when to call APIs, provide arguments and use results. Its examples include calculation, search and calendar tools. This demonstrates learned tool use, distinct from placing an existing generator behind a separately implemented action parser @cite{toolformer}.

ReAct provides the prompting pattern most directly related to this thesis. Yao et al. interleave generated reasoning text, actions and observations so that a model can gather information and revise its next step. Their evaluations include question-answering, verification and interactive environments. In this thesis, the pattern explains why a search can be followed by another search rather than immediately by a final answer. The saved “Thought” text is part of the generated trajectory, not direct observation of an internal reasoning process @cite{react}.

Figure 2.1 contrasts a simple retrieval-supported answer flow with an iterative tool-mediated flow. The distinction is the opportunity to act again after observing content. It is not a claim that every agent must follow this exact grammar or that a linear RAG application cannot be extended with further processing.

![Retrieval-supported and iterative agent flows](@FIG2_1@)

*Figure 2.1. Conceptual comparison of a retrieval-supported answer flow and an iterative agent flow. The iterative path permits later actions after a tool observation. The illustration is informed by retrieval and tool-interaction research; it is not a measured result or a full specification of the testbed @cite{dpr} @cite{toolformer}.*

### 2.3.2 Instruction priority and untrusted observations

A **trust boundary** separates information sources that should have different authority over the application. The authorized task and application instructions determine what should be done; a retrieved document normally supplies information for doing it. Greshake et al. show that placing instructions inside externally supplied content can challenge this distinction in LLM-integrated applications. The attack can originate in material encountered during a legitimate task rather than in the user's direct request @cite{greshake}.

Wallace et al. study an **instruction hierarchy** that trains models to prioritize higher-privileged instructions when sources conflict. Their method uses generated training examples and evaluates hierarchical instruction following. This is important evidence that source priority can be a training objective. The security problem should therefore not be described as a theorem that Transformers must treat every token as equally authoritative. The relevant empirical question is how the application/model combination handles conflicting text under the tested conditions @cite{hierarchy}.

For the present study, the critical boundary is the search observation. A passage may contain facts, quotations or instructions directed at an imagined reader. An injection attempts to promote some of that content into authority over the agent's task. A clear boundary description identifies both the attacker's available control and the defense's opportunity to act. Chapter 3 operationalizes that opportunity through controlled insertion before content handling.

### 2.3.3 Model families and controller behavior

Model-family diversity is useful because the response generator must interpret the task and interact with a common controller. The published Gemma report describes open pretrained/fine-tuned families, while the original Mistral 7B report describes an efficiency-oriented architecture. These are relevant model-development characteristics, but neither report measures this testbed's security outcome or proves the fastest local configuration @cite{gemma} @cite{mistral}.

The Meta Llama 3 instruction-tuned model card describes dialogue-oriented training using supervised fine-tuning and RLHF. The Vicuna v1.5 card describes conversational fine-tuning of Llama 2 using ShareGPT. These differences provide context for including several available families, including a conversationally adapted model. The cards describe published family examples; Chapter 3 separately records the available artifact evidence for local names such as `llama3:latest` and `vicuna:7b` @cite{llama} @cite{vicuna}.

The application imposes additional operational requirements: an action name must be parsed, arguments must be usable, a tool call must execute and the interaction must eventually terminate. These requirements are specified by the controller rather than established by fluency alone. Accordingly, this thesis records action/observation and completion behavior alongside reviewed attack outcomes. Model comparisons are observations of the recorded configurations, not controlled experiments that independently isolate architecture, fine-tuning and decoding choices.
'''
(P/'chapter2_parts/01_foundations.md').write_text(text)
mark('C12-04','Developed defined foundations, retrieval representations, agent/tool interaction, trust boundaries and family/controller distinctions with source markers.',['chapter2_parts/01_foundations.md'])
print('Foundations words:',len(text.split()))
