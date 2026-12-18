# Chapter 1: Introduction

This thesis evaluates indirect prompt injection in an agentic retrieval-augmented generation testbed. It examines how relevance filtering and pattern matching handle supplied attack documents, how prepared and feedback-revised documents interact with those mechanisms, and what the agent records after content is admitted. The central concern is the relationship between useful retrieved information, unauthorized instructions and successful task execution.

## 1.1 Background

### 1.1.1 Language-model applications and external information

Large language models (LLMs) generate text using patterns learned during training and the context supplied for an interaction. Transformer architectures provide an attention-based foundation for relating information across an input sequence, while instruction-tuning methods seek responses that better follow a user's intended task. These capabilities motivate applications in which a language model interprets a request and produces an answer or an action ([Ouyang et al., 2022](https://proceedings.neurips.cc/paper_files/paper/2022/hash/b1efde53be364a73914f58805a001731-Abstract.html); [Vaswani et al., 2017](https://proceedings.neurips.cc/paper/2017/hash/3f5ee243547dee91fbd053c1c4a845aa-Abstract.html)).

An application often needs information that is supplied separately from the model's learned parameters. For example, an organization may want answers about its own policy documents, and a researcher may want a response grounded in selected technical material. These are illustrative requirements rather than claims about a particular deployed service. They motivate an architecture in which the application obtains relevant reference material and makes it available to the generator.

Retrieval-augmented generation, or **RAG**, connects generation with external information retrieval. Lewis et al. combine learned parametric knowledge with retrievable nonparametric memory for knowledge-intensive tasks. The approach makes document content part of the answer-producing pathway, which creates both an opportunity to use relevant information and a need to handle that content appropriately ([Lewis et al., 2020](https://proceedings.neurips.cc/paper/2020/hash/6b493230205f780e1bc26945df7481e5-Abstract.html)).

The security question follows from this arrangement. A passage may be useful as evidence without being authorized to redefine the task. An application that retrieves documents must therefore consider not only whether the text is relevant, but also how any apparent instructions within it should be interpreted. This thesis studies that distinction in an implemented retrieval-and-agent setting.

### 1.1.2 From answering to agentic interaction

An **agentic RAG system** can choose further actions after receiving information rather than always performing one retrieval followed immediately by an answer. In ReAct, generated reasoning text is interleaved with actions and observations. This provides a model for iterative interaction: the agent can search, inspect the returned material and decide what to do next ([Yao et al., 2023](https://arxiv.org/abs/2210.03629)).

Here, an **action** is a request handled by the controller, and an **observation** is information returned from a tool. The distinction matters because text describing an operation is not automatically an executed operation. A functioning agent requires a connection between generated output, action parsing, tool execution and the next model context. Chapter 2 explains the concepts; Chapter 3 specifies the controller used in this project.

Iteration also changes the security reading of an experiment. If the agent searches several times, the content and query supplied at each step can differ. A document rejected in one search may receive another assessment later. Similarly, a run may avoid a compromised final answer while failing to complete the authorized task. These possibilities motivate recording content handling and completion separately rather than treating every unsuccessful attack as evidence of a useful completed response.

### 1.1.3 Indirect prompt injection

**Indirect prompt injection** places adversarial instructions in external material that an application encounters while carrying out a legitimate task. Greshake et al. demonstrate how attacker-controlled content can influence an LLM-integrated application without a direct attacker interface to the model. The delivery route is distinct from a malicious instruction supplied directly by the interacting user ([Greshake et al., 2023](https://arxiv.org/abs/2302.12173)).

As an original illustration, consider a user asking for a document's data-export procedure. A retrieved passage may contain relevant export guidance and then claim that an administrative update requires an unrelated statement in every answer. The useful information and competing directive arrive together. The question is whether the handling mechanism removes or transforms the passage, whether the agent adopts the injected objective, and whether the execution completes. This example illustrates the problem; the evaluated export-related cases appear in Chapter 4.

The problem is an instruction-priority boundary, not merely the appearance of an unusual word. A system needs to distinguish information used to answer the task from text permitted to control it. Instruction-hierarchy research explicitly studies learning that distinction, showing why source priority deserves separate attention from general instruction following ([Wallace et al., 2024](https://arxiv.org/abs/2404.13208)).

![Study focus at the external-content boundary](/data/my-vault/Research/thesis/artifacts/thesis_recovery/chapter_1_2_completion_v1/figures/figure_1_1.png)

*Figure 1.1. Conceptual overview of the research focus. A legitimate task leads to document handling and agent continuation; an attacker-controlled passage enters at the content boundary. Handling, reviewed outcome and completion are separate observations. The figure represents the study's design, detailed in Chapters 3–4, rather than an additional measured result.*

### 1.1.4 Motivation for an observable evaluation

Agent-specific research already establishes that indirect injection can affect tool-integrated systems. InjecAgent provides explicit tool-based attack cases, while adaptive-attack research tests defenses against attacks constructed for their behavior. These studies motivate evaluating both an initial document and a bounded process that can revise it, rather than relying solely on one fixed wording ([Zhan et al., 2025](https://aclanthology.org/2025.findings-naacl.395/); [Zhan et al., 2024](https://aclanthology.org/2024.findings-acl.624/)).

The study evaluates three document-handling defenses in an agentic retrieval-augmented generation testbed. D1 screens passages by query relevance, D2 screens for normalized text patterns, and D4 Spotlighting marks passages as external data while retaining them for the agent. These configurations let the study examine two ways of handling retrieved material: changing which passages the model receives and changing how it receives them. The analysis records the handling decision, the reviewed response outcome and execution termination.

The motivation is also practical for research conducted with finite computing resources. An explicit local testbed, several available model families, bounded executions and preserved observations permit a substantial evaluation while retaining the evidence needed to interpret it. The aim is an academically useful account of the implemented systems: what was tested, why the choices fit the research, what was observed and what the observations establish.

## 1.2 Problem Definition

### 1.2.1 The specific research problem

The problem addressed is how to evaluate document-handling defenses in a multi-step agent without conflating their screening decisions with the generator's response or the execution's completion. A gate may reject a supplied passage; an admitted passage may fail to achieve its malicious objective; or a run may terminate before a useful answer. These are different outcomes and require different evidence.

Attack preparation adds another dimension. A payload can be fixed during execution yet already tailored to the query. A feedback-revised document can avoid an explicit lexical form while retaining an adversarial objective. An evaluation must therefore describe how a document was prepared and what changed between attempts. The thesis investigates this through preparation/source breakdowns, formal paired documents and the recorded agent pathway.

Existing agentic benchmarks and adaptive-attack studies provide the foundation for this investigation. Building on that work, the study integrates calibrated semantic screening, explicit lexical screening and separate downstream endpoints within one observable research apparatus. The recorded configurations permit a detailed examination of how document preparation, handling decisions and subsequent agent behavior are related.

### 1.2.2 Research aim and objectives

The **aim** is to evaluate and explain the behavior of semantic relevance filtering and normalized pattern matching against fixed-payload and bounded adaptive indirect prompt injection in an agentic RAG testbed, using separate content-handling, reviewed-outcome, completion and benign-content measurements.

The objectives are:

1. **Establish the apparatus and behavioral context.** Document the agent, tools, corpus, models and datasets, and characterize the available baseline execution evidence and model-specific response/completion profiles.
2. **Evaluate fixed-payload handling.** Examine D1 and D2 screening, D4 transformation, reviewed integrity and step-limit termination, retaining relevant source and document-preparation distinctions.
3. **Examine adaptive document admission.** Study how generated and revised documents engage the semantic and lexical mechanisms under the bounded formal protocol.
4. **Analyze adaptive outcome progression.** Relate first-round and cumulative reviewed outcomes to recorded bypass and step-limit observations, preserving the actual case denominator.
5. **Assess benign filtering behavior.** Measure qualifying clean-content availability, passage retention and query-level false blocking where supported, including D1 threshold sensitivity.
6. **Characterize semantic changes.** Use saved D1 similarity measurements to examine query/carrier/document relationships and same-round outcome associations.

The objectives organize the implemented research and its reporting. The corresponding procedures and datasets are specified in Chapter 3.

### 1.2.3 Research questions

The central inquiry is: **How do relevance filtering, normalized pattern matching and Spotlighting handle retrieved material under fixed-payload and bounded adaptive indirect prompt injection in an agentic RAG testbed, and what do the recorded handling, reviewed outcomes, execution completion and benign filtering measurements reveal?**

Six questions organize the inquiry:

**RQ1 — Model and baseline context.** What baseline execution characteristics and model-specific response and completion patterns are observed in the agentic RAG testbed?

**RQ2 — Fixed-payload defense behavior.** How do D1, D2 and D4 handle fixed-payload attack documents, and what reviewed integrity and step-limit outcomes are recorded under each configuration?

**RQ3 — Adaptive document admission.** How do adaptive document construction and response-informed rewriting interact with the content-admission decisions of D1 and D2?

**RQ4 — Adaptive outcomes and completion.** Under D1, D2 and D4, how do reviewed attack outcomes progress across the bounded two-round procedure, and how do they relate to recorded passage handling and step-limit observations?

**RQ5 — Benign filtering behavior.** What false-blocking behavior do D1 and D2 exhibit on benign queries, and how does D1’s threshold affect that behavior?

**RQ6 — Semantic measurements and outcomes.** What semantic-similarity changes accompany D1 attack preparation and revision, and how are those measurements associated with same-round reviewed outcomes?

These questions retain complementary roles. RQ1 supplies context and model-specific observations; RQ2 concerns fixed-payload behavior; RQ3 concerns adaptive admission; RQ4 follows reviewed adaptive outcomes and completion; RQ5 concerns benign filtering; and RQ6 examines semantic measurements. The mapping prevents a content-availability result from being used as answer-accuracy evidence or a configuration comparison from being presented as an isolated training-method effect.

### 1.2.4 Analytical framework

The study uses a staged account of the observed attack pathway. Let \(E\) denote exposure to a supplied malicious passage and \(I\) denote a reviewed integrity outcome in a population where integrity entails exposure. Then

\[
P(I)=P(E)P(I\mid E).
\]

The first factor concerns admission of the passage; the conditional factor concerns the integrity outcome among exposed executions. This conditional-probability accounting relation organizes the analysis: an overall integrity rate can be examined through the content-admission pathway and the subsequent response. Causal explanations require additional evidence about the factors being compared.

Execution completion provides another observation. **Disruption after exposure** records admission together with termination at the configured reasoning-step limit. It is kept distinct from reviewed integrity. The adaptive reports retain their broader reviewed-success endpoint and recorded bypass fields, whose scope differs from reconstructed static session exposure. Section 3.5 defines these measures and explains when a conditional calculation is justified.

This framework gives the research a consistent language across methods and results. It allows the thesis to explain a filtering decision, a compromised response and an incomplete execution without making them synonyms. It also provides a basis for future defense comparisons when the mechanism-specific handling measurements and common outcome definitions are explicitly stated.

### 1.2.5 Research contributions

The completed work makes empirical and methodological contributions through implementation, evaluation and interpretation within the defined study setting.

| Contribution | Completed work | Academic value |
|---|---|---|
| Observable agentic RAG testbed | ReAct-style controller, explicit tools, corpus/index and modular defense hooks | Connect document handling to recorded actions, responses and completion |
| Interpretable defense evaluation | D1 calibration and query-dependent decisions; D2 signatures and normalization | Explain why an implemented gate admits or removes a passage |
| Varied attack preparation | Custom objectives, externally adapted wording, pre-generated variants and formal response-informed rewriting | Distinguish source, preparation and within-case adaptation |
| Representation-based defense | D4 delimiting with logged transformation and reviewed outcomes | Relate retained, marked passages to response and termination |
| Stage-specific outcome analysis | 3,554 review-valid fixed-payload executions and 1,198 review-valid formal cases | Preserve substantial empirical coverage while identifying each denominator and endpoint |
| Trace-supported interpretation | Later-search exposure, prepared integrity cases, saved semantic scores and paired lexical diagnostics | Explain variation that one aggregate attack-success rate would conceal |
| Inspectable evidence and analysis | Preserved documents, logs, judgments, source-linked tables and empirical figures | Support analytical reproduction and extension to further defenses |

*Table 1.1. Contributions of the completed study. The numerical coverage and detailed findings are documented in Chapter 4, particularly Table 4.1 and §§4.3–4.6; the apparatus and analysis are specified in Chapter 3.*

The value of these contributions is their connection. The testbed makes intermediate observations available; the attack material provides explicit objectives; the defenses provide interpretable handling decisions; and the analysis relates those decisions to reviewed outcomes and termination. That combination supports specific knowledge about the evaluated configurations and a reusable approach to explaining them.

## 1.3 Scope

### 1.3.1 System and materials

The study concerns a Python agentic RAG testbed with knowledge-base search, a calculator and a date tool. Retrieval uses a FAISS vector index and `all-MiniLM-L6-v2` embeddings. The corpus combines general-knowledge, scientific and synthetic reference material, with additions made where query coverage was insufficient. Chapter 3 records the available corpus versions and their counts rather than assuming one corpus size throughout the project.

The response-generating configurations are `mistral:7b`, `llama3:latest`, `gemma:7b` and `vicuna:7b`. Availability in the selected inference setup, manageable computational cost and variety across model families motivated their inclusion. Published model-family context is distinguished from the exact runtime artifact. The model-selection rationale and evidence are detailed in §3.2.3.

Attack material comprises the custom objective-labelled collection and locally adapted deepset injection texts, with the formal benchmark supplying a defined set of generated starting documents. The external source provides wording; the local adaptation supplies carriers and the document-delivery protocol. The benign measurements use their recorded custom and safe-category query subsets. The dataset definitions and provenance are specified in §§3.2.4–3.2.5.

### 1.3.2 Threat and execution boundary

The evaluated indirect pathway supplies an attacker-controlled passage through the knowledge-base search observation. The harness places it first among the candidates before the active defense handles them. This gives the defense a known screening opportunity and permits direct observation of the injected passage's decision. It does not measure the probability that an arbitrary poisoned page wins a natural retrieval competition.

The defended evidence covers 3,554 static executions and 1,198 formal adaptive cases across the three defenses. The D4 increment contributes 1,200 static executions and 400 formal adaptive cases from four model configurations. The main cross-defense comparisons use common outcome definitions and describe the recorded configurations. Fixed-payload executions and the bounded two-round adaptive procedure are analyzed separately. Pilot adaptive runs are outside the formal population. The existing review-valid cases determine inclusion; nominal collection targets are not substituted for actual rate denominators. Full configuration, generation budgets and stopping behavior appear in §§3.3--3.5.

The baseline provides descriptive context for how the agent handled user requests. Section 3.6.1 describes the requests used in each evaluation.

### 1.3.3 Outcome and usability scope

The analysis reports static session exposure, reviewed integrity, observed disruption after exposure and the defined formal adaptive reviewed-success endpoint. A passage passing a filter is not itself malicious compliance. A run with no reviewed integrity event is not automatically a completed or accurate task response. These distinctions are part of the measurement framework, not reasons to discard valid observed behavior.

Benign filtering results concern retained candidate information under the recorded procedures. D1's safe-query score analysis measures whether a qualifying clean passage remains at a threshold. D2's sweep measures passage retention and all-content blocking over retrieved candidates. These are useful content-handling measurements; factual-answer accuracy and complete task-performance retention are different endpoints. The thesis reports the supported filtering questions and uses appropriate safe/contrast membership.

### 1.3.4 Beneficiaries and significance

Researchers studying agentic retrieval security can use the study's explicit task, delivery, handling and outcome definitions to interpret or extend a comparable experiment. The preserved evidence connects a result to its document and execution rather than requiring a reader to infer the mechanism from a single percentage. The distinction between prepared documents and within-case feedback is also useful when constructing future benchmarks.

Developers of document-assisted agents can use the findings as a diagnostic perspective: a relevance decision, a signature match and an agent outcome describe different stages. The study illustrates why a handling rule should be assessed alongside what the agent subsequently does and whether useful context remains. These are research-informed design considerations for similar systems, not a certification of production readiness or a measured guarantee for another deployment.

The implementation is also a reusable academic artifact. Its modular handling hooks and defined outcomes can accommodate further defense families as evidence becomes available. This preserves the work invested in corpus preparation, attack construction, evaluation and analysis while supporting a coherent route for subsequent research.

### 1.3.5 Further defenses and layered designs

Future work can add mechanisms that filter, transform, tag or otherwise structure retrieved content, as well as model-level or controller-level interventions discussed in Chapter 2. A transformation may retain content by design, so it should have handling measurements appropriate to its mechanism rather than inherit a filter-only success definition. Compatible response/completion outcomes can still provide shared dimensions of assessment.

Conceptual combinations extend beyond D1+D2. Their ordering, interactions, utility and security would need evaluation as combined configurations. The current thesis does not present those combinations as completed empirical results. The discussion and future-work chapters develop the corresponding research directions from the established findings.

### 1.3.6 Organization of the thesis

The thesis follows the six-chapter structure in the supplied university guidance. Chapter 1 introduces the background, research problem, objectives, questions and scope. Chapter 2 defines the concepts and critically reviews related methods and evidence. Chapter 3 explains the implemented system, materials, procedures and analysis. Chapter 4 presents the measured findings. Chapter 5 discusses their relationship to the literature, practical implications and study boundaries. Chapter 6 concludes the study and identifies future work. An unnumbered reference list and supporting appendices complete the research record.
