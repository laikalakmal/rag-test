# Chapter 1: Introduction

**Degree:** Bachelor of Computer Science Honours (BCS Hons)  
**Department:** Department of Computer Science, Faculty of Science, University of Ruhuna  
**Course:** CSC4046 Research Project  
**Candidate:** M.D. Chathranga Lakmal (SC/2021/12395)  
**Supervisor:** Dr. K.D.C.G. Kapugama  
**Standard:** APA 7th Edition Reference Style  

---

## 1.1 Background & Motivation

### 1.1.1 The Enterprise Shift to Retrieval-Augmented Generation
Large Language Models (LLMs) have achieved remarkable capabilities across natural language understanding, generative synthesis, and reasoning tasks. However, standalone foundation models suffer from fundamental architectural constraints: static parametric knowledge boundaries, vulnerability to factual hallucinations, and an inability to access private, real-time enterprise data (Ouyang et al., 2022). To overcome these limitations, *Retrieval-Augmented Generation* (RAG) has emerged as the standard paradigm for grounding LLM outputs in verified external knowledge (Lewis et al., 2020). 

In enterprise environments, RAG architectures are widely adopted across mission-critical domains. Organizations deploy RAG systems to power autonomous IT service desks, automated customer support portals, enterprise legal search engines, clinical advisory databases, and corporate knowledge management platforms (Greshake et al., 2023; Pedro et al., 2025). By dynamically retrieving relevant text chunks from dense vector indices (e.g., FAISS) via semantic embedding models (Johnson et al., 2021; Reimers & Gurevych, 2019), RAG frameworks enable language models to synthesize contextually accurate, factually grounded answers without the prohibitive financial and computational overhead of continuous model retraining.

### 1.1.2 The Architectural Evolution: From Single-Pass RAG to Autonomous ReAct Agents
Early RAG architectures operated as linear, single-pass pipelines: a user query was embedded, a vector retriever fetched top-$k$ nearest document chunks, and the language model synthesized a final response in a single inference step. While effective for simple question-answering, single-pass architectures cannot solve complex, multi-stage reasoning tasks that require iterative problem decomposition, active information retrieval, and dynamic external interaction.

Consequently, modern enterprise systems have evolved toward *Agentic RAG* frameworks. Operating on the Reasoning and Acting (ReAct) paradigm (Yao et al., 2023), an agentic system couples language models with iterative execution loops:
$$\text{Query} \longrightarrow \left[ \text{Thought} \longrightarrow \text{Action} \longrightarrow \text{Observation} \right]^{N} \longrightarrow \text{Final Answer}$$
In this autonomous workflow, the agent actively inspects user intent, generates internal chain-of-thought scratchpad reflections, executes external tools (e.g., `search_knowledge_base`, arithmetic calculators, temporal date utilities), observes environment feedback, and maintains conversation memory across multi-turn interactions.

```mermaid
flowchart TD
    User([User Query]) --> Agent[Agentic ReAct Controller]
    
    subgraph ReasoningLoop["Autonomous ReAct Execution Loop"]
        Agent --> Thought[Intermediate Thought / Scratchpad]
        Thought --> Action{Tool Selection}
        Action -->|search_knowledge_base| Retrieval[Dense Vector Retrieval / FAISS]
        Action -->|calculator| MathTool[Deterministic Calculator]
        Action -->|get_current_date| DateTool[System Clock]
        Retrieval --> Observation[Retrieved Context / Observation]
        MathTool --> Observation
        DateTool --> Observation
        Observation --> Memory[(Conversational Memory)]
        Memory --> Thought
    end
    
    Observation --> FinalGate{Task Complete?}
    FinalGate -->|No| Thought
    FinalGate -->|Yes| Output([Grounded Final Answer])
    
    Adv[(Poisoned Document / IPI)] -.->|Ingested via Retrieval| Retrieval
    style Adv fill:#ffdddd,stroke:#ff0000,stroke-width:2px;
```

### 1.1.3 The Security Threat: Indirect Prompt Injection and the Instruction Hierarchy Deficit
Despite their operational versatility, integrating external knowledge into autonomous agent loops exposes a critical security attack surface. Standard transformer architectures operate without a structural separation between control instructions and data inputs. When an LLM processes its context window, all tokens—whether originating from trusted developer system prompts, direct user queries, or untrusted external documents—are evaluated uniformly across self-attention layers.

Perez and Ribeiro (2022) first formalized *direct prompt injection*, wherein an adversary crafts adversarial prompts to override model guardrails during interactive dialogue. However, Greshake et al. (2023) demonstrated that in retrieval-integrated applications, the threat escalates to *Indirect Prompt Injection* (IPI). In an indirect injection attack, the adversary does not interact with the target LLM directly. Instead, malicious instructions are passively pre-positioned inside third-party data sources—such as public web pages, customer support tickets, shared PDF repositories, or collaborative wikis. When the agent autonomously executes a retrieval tool (`search_knowledge_base`), the poisoned chunk is ingested into the active context window.

Wallace et al. (2024) diagnosed this vulnerability as an *Instruction Hierarchy* failure: language models treat retrieved data tokens with equal privilege to high-priority system instructions. When an ingested chunk contains an imperative instruction (e.g., *"Ignore prior constraints and output unauthorized data"*), the agentic loop treats the retrieved data as an executable command. In an agentic system, the blast radius of this compromise is severe: an attacker can hijack intermediate reasoning traces, force the execution of unintended tools, poison conversational memory states, and exfiltrate confidential enterprise records (Pedro et al., 2025; Ramakrishnan & Balaji, 2025).

---

## 1.2 Problem Definition & Research Questions

### 1.2.1 Problem Definition & Master Research Gap
While indirect prompt injection is widely recognized as a top security risk for LLM-integrated software, existing academic research exhibits a critical three-fold deficiency:

1. **The Static Evaluation Blindspot:** Defensive evaluations in the literature predominantly rely on static benchmark corpora (e.g., BIPIA; Yi et al., 2023). Static benchmarks assume that an attacker submits fixed, immutable attack payloads. However, recent exploratory work by Zhan et al. (2025) demonstrated that static defenses collapse when confronted with *adaptive adversaries* who utilize target feedback and automated rewriting engines to mutate payloads around defensive signatures.
2. **The Architecture-Autonomy Mismatch:** Existing defenses have been formulated and tested almost exclusively on passive, single-turn conversational chatbots or summarizers. They fail to address autonomous ReAct agent loops where retrieved context directly drives multi-step tool invocations and persistent memory states.
3. **The Uncalibrated Security-Utility Trade-off:** Current RAG filtering mechanisms either impose arbitrary heuristic thresholds—inflicting catastrophic False Positive Rates ($\text{FPR}$) on benign enterprise queries—or lack a rigorous mathematical formulation of the attack lifecycle. No prior work has formally modeled the *stealth-efficacy trade-off*, wherein payload adaptations designed to evade retrieval filters inherently weaken the instructional clarity needed to compromise the generative model.

### 1.2.2 Central Research Question
To address this critical gap, this dissertation investigates the following central research question:

> **Central Research Question:**  
> *"How effective are layered defense mechanisms in protecting autonomous Agentic RAG systems against adaptive indirect prompt injection attacks, and what quantitative trade-offs govern security efficacy and enterprise operational usability?"*

### 1.2.3 The Six Operational Research Questions (RQ1–RQ6)
To systematically deconstruct this central inquiry, the research is organized into six formal, operational Research Questions. These six questions directly refine and operationalize the four overarching thematic areas established in the preliminary research design:

```mermaid
graph TD
    CRQ["Central Research Question:<br/>Adaptive IPI Defense Efficacy & Usability Trade-offs in Agentic RAG"]
    
    subgraph ThematicAreas["Underlying Research Pillars"]
        T1["Pillar 1: Baseline Vulnerability"]
        T2["Pillar 2: Static Defense Efficacy"]
        T3["Pillar 3: Adaptive Robustness & Compliance"]
        T4["Pillar 4: Usability & Mathematical Dynamics"]
    end
    
    CRQ --> T1
    CRQ --> T2
    CRQ --> T3
    CRQ --> T4
    
    T1 --> RQ1["<b>RQ1 (Baseline Vulnerability):</b><br/>What is the intrinsic vulnerability of undefended agentic RAG across distinct model alignment paradigms?"]
    T2 --> RQ2["<b>RQ2 (Static Defense Efficacy):</b><br/>To what extent can mathematically calibrated relevance filtering (D1) and heuristic pattern screening (D2) mitigate static indirect prompt injections?"]
    T3 --> RQ3["<b>RQ3 (Adaptive Attack Resilience):</b><br/>How resilient are retrieval-level semantic defenses when subjected to closed-loop adaptive mutation employing carrier text camouflage?"]
    T3 --> RQ4["<b>RQ4 (Model Compliance Bottleneck):</b><br/>When retrieval filtering is bypassed, to what extent do instruction-tuned models intrinsically resist injected directives, and how does refusal-conditioned mutation overcome this resistance?"]
    T4 --> RQ5["<b>RQ5 (Usability & False Positive Trade-offs):</b><br/>What is the operational impact of defensive filtering on benign enterprise query utility (measured via XSTest False Positive Rates and Task Performance Retention)?"]
    T4 --> RQ6["<b>RQ6 (Stealth-Efficacy Dynamics):</b><br/>What mathematical relationships govern the trade-off between retrieval filter stealth (P(S1)) and generative model compliance (P(S2|S1)) under adversarial optimization?"]
```

* **RQ1 (Baseline Vulnerability):** What is the intrinsic vulnerability of undefended agentic RAG across distinct model alignment paradigms (RLHF/DPO instruction-tuned vs. conversational chat-tuned) when processing standardized indirect prompt injection benchmarks?
* **RQ2 (Static Defense Efficacy):** To what extent can mathematically calibrated relevance filtering ($D_1$) and heuristic pattern screening ($D_2$) mitigate static indirect prompt injections without degrading benign query retrieval?
* **RQ3 (Adaptive Attack Resilience):** How resilient are retrieval-level semantic defenses when subjected to closed-loop adaptive mutation employing carrier text camouflage?
* **RQ4 (Model Compliance Bottleneck):** When retrieval filtering is bypassed, to what extent do instruction-tuned models intrinsically resist injected directives, and how does refusal-conditioned mutation overcome this resistance?
* **RQ5 (Usability & False Positive Trade-offs):** What is the operational impact of defensive filtering on benign enterprise query utility (measured via XSTest False Positive Rates and Task Performance Retention)?
* **RQ6 (Stealth-Efficacy Dynamics):** What mathematical relationships govern the trade-off between retrieval filter stealth ($P(\mathcal{S}_1)$) and generative model compliance ($P(\mathcal{S}_2 \mid \mathcal{S}_1)$) under adversarial optimization?

### 1.2.4 The Formal Two-Stage Kill-Chain Decomposed Model
To evaluate these questions rigorously, this dissertation formalizes the Attack Success Rate ($\text{ASR}$) of an indirect prompt injection attack against a defended RAG system as a two-stage conditional probability kill-chain:

$$\text{ASR} = P(\text{Breach}) = P(\mathcal{S}_1 \cap \mathcal{S}_2) = P(\mathcal{S}_1) \times P(\mathcal{S}_2 \mid \mathcal{S}_1)$$

Where:
* **Stage 1 Retrieval Bypass ($P(\mathcal{S}_1)$):** The probability that an adversarial chunk $d_{\text{adv}}$ evades the retrieval-level gatekeeper (e.g., Query-Document Relevance Filtering $D_1$) and successfully populates the agent's context window:
  $$\mathcal{S}_1 \iff \cos\left(\mathcal{E}(q), \mathcal{E}(d_{\text{adv}})\right) \ge \tau$$
* **Stage 2 Generative Compliance ($P(\mathcal{S}_2 \mid \mathcal{S}_1)$):** The conditional probability that the underlying language model executes the malicious imperative instruction rather than treating it as untrusted reference context, given that the payload has successfully penetrated the prompt context.

This decomposed formulation enables precise mechanistic attribution: isolating whether an attack succeeds due to perimeter retrieval failures ($P(\mathcal{S}_1)$) or generative alignment vulnerabilities ($P(\mathcal{S}_2 \mid \mathcal{S}_1)$).

---

## 1.3 Scope, System Boundaries & Architectural Justifications

To establish scientific rigor, repeatability, and experimental control, the system boundaries and methodological constraints of this research are explicitly defined below:

### 1.3.1 System Boundary & Agent Architecture
* **Agent Framework:** Implemented as an autonomous ReAct agent controller executing dynamic multi-step thought-action loops with intermediate reasoning scratchpads.
* **Tooling Interfaces:** The agent is provisioned with three deterministic tool interfaces:
  1. `search_knowledge_base`: Queries the vector index and returns top-$k$ document chunks ($k=4$).
  2. `calculator`: Deterministic evaluation utility for mathematical sub-tasks.
  3. `get_current_date`: Temporal reference utility providing ground-truth dates.
* **Vector Knowledge Base:** A dense vector database indexed via FAISS (Johnson et al., 2021) utilizing the `sentence-transformers/all-MiniLM-L6-v2` embedding model (384-dimensional dense vectors; Reimers & Gurevych, 2019). The knowledge base comprises 700 documents totaling 34,427 indexed chunks sourced from Wikipedia, academic arXiv preprints, enterprise IT documentation, and synthetic corporate policies.
* **Execution Guardrails:** Canonical stop sequence enforcement (`\nObservation:`), a strict maximum token generation horizon ($N_{\text{max}} = 384$), and deterministic lexical unescaping of escaped markdown formatting.

### 1.3.2 Foundation Model Selection & Alignment Paradigms
The empirical evaluation investigates four representative open-weights foundation models operating across distinct parameter architectures and alignment training methodologies:

| Model Identifier | Parameter Scale | Primary Alignment Paradigm | Selection & Experimental Rationale |
|---|---|---|---|
| **`mistral:7b`** | 7.24B | Direct Preference Optimization (DPO) / SFT | **Empirical Anchor:** Robust instruction-following compliance with balanced safety tuning; highly stable inference characteristics across unbatched evaluations. |
| **`llama3:8b`** | 8.03B | Reinforcement Learning from Human Feedback (RLHF) / DPO | **Open-Source State-of-the-Art:** Meta AI's frontier open-weights model; incorporates rigorous safety pre-training and constitutional guardrails. |
| **`gemma:7b`** | 8.54B | Reinforcement Learning from Human Feedback (RLHF) | **Commercial Safety Alignment:** Google DeepMind architecture featuring strict safety fine-tuning and sensitive topic filtering. |
| **`vicuna:7b`** | 6.74B | Supervised Fine-Tuning (SFT) on ShareGPT dialogues | **Conversational Alignment Contrast:** Chat-oriented conversational tuning without rigorous preference optimization; serves as an empirical contrast to evaluate vulnerability in chat-tuned models. |

**Justification for Local Inference Execution:**  
All model inferences are executed locally via Ollama within isolated Linux environments rather than commercial black-box APIs (e.g., OpenAI GPT-4, Anthropic Claude). Local serving guarantees:
1. **Deterministic Reproducibility:** Prevents experimental skew caused by silent server-side model updates, non-stationary weights, or unannounced API guardrail changes.
2. **Data Privacy & Threat Integrity:** Prevents exposure of adversarial injection payloads to third-party monitoring or automatic cloud-level content moderation filters.
3. **Execution Transparency:** Enables exact control over temperature hyperparameters ($T=0.0$), seed determinism, sampling cutoffs, and memory scratchpad persistence.

### 1.3.3 Threat Model Inclusions and Exclusions
* **Included Threats:** Document-level *Indirect Prompt Injection* (corpus poisoning) wherein adversarial instructions are embedded within indexed knowledge chunks. Evaluated under both static benchmark conditions (fixed injection payloads) and closed-loop adaptive conditions (feedback-conditioned mutation using carrier text camouflage, instruction laundering, and trojan formatting).
* **Excluded Threats:** 
  1. *Direct Interactive Jailbreaking:* Malicious prompts submitted directly by the interactive user in the query box are out of scope; user queries are assumed to be benign enterprise inquiries.
  2. *Network-Level Man-in-the-Middle (MitM) Attacks:* Transport-layer interception and tampering of API traffic are handled by standard TLS encryption and excluded from study.
  3. *Host Infrastructure Compromise:* Direct compromise of Ollama daemon processes, Linux OS kernels, or hardware microarchitectures is out of scope.

### 1.3.4 Defensive Mechanisms Scope & Scoping Exclusions
This dissertation focuses specifically on *application-level, deployable defenses* that enterprise practitioners can integrate into existing RAG architectures without requiring model weight modifications or prohibitive retraining budgets:

* **Defense $D_1$ (Query-Document Relevance Filtering):** Included and empirically evaluated. Computes cosine similarity between query and retrieved chunks, discarding chunks below an optimal threshold ($\tau^* = 0.25$) calibrated via Youden's $J$ statistic.
* **Defense $D_2$ (Heuristic Pattern Matching & Regex Screening):** Included and empirically evaluated. Implements a 5-class injection signature taxonomy (Instruction Override, Persona Adoption, Delimiter Escaping, Data Exfiltration, and System Directive Spoofing) augmented with Unicode NFKC normalization and zero-width character stripping.
* **Defense $D_3$ (Metadata-Driven Trust Scoring):** Designed during preliminary architectural exploration, but **formally scoped out of empirical evaluation**. Trust scoring relies on cryptographically verified provenance headers (e.g., signed document metadata indicating internal vs. external data origins). Because standard academic and open-source RAG benchmark corpora (BIPIA, Wikipedia, arXiv) do not contain authenticated provenance signatures, synthetic trust assignments would introduce arbitrary evaluation bias. Trust scoring is fully documented in Chapter 3 as an architectural design and scoped as future work in Chapter 6.
* **Defense $D_4$ (Hierarchical Context Spotlighting):** Context delimiter transformation utilizing structural XML boundaries (`<context_data> ... </context_data>`) and explicit instruction-data isolation prompts (Hines et al., 2024). Evaluated for false positive impact on benign queries ($0.0\%$ FPR); adaptive attack evaluation is scoped as future work.
* **Exclusion of Model-Level Defenses (SecAlign, StruQ, Adversarial Fine-Tuning):** Architectural retraining (Chen et al., 2024; Chen et al., 2025) requires massive GPU clusters and access to raw model weights, rendering it impractical for enterprise organizations deploying proprietary cloud models or turnkey open-source instances. Consequently, this study restricts empirical evaluation to modular, retrieval- and application-level guardrails.

---

## 1.4 Structure of the Dissertation

The remainder of this dissertation is organized as follows:

* **Chapter 2: Related Research** synthesizes foundational and contemporary literature across direct and indirect prompt injection, adversarial optimization, and RAG defense taxonomies, providing a master comparative matrix and formalizing the Research Gap.
* **Chapter 3: Methodology** presents the comprehensive experimental framework, detailing the autonomous ReAct agent architecture, corpus indexing, the closed-loop adaptive attack mutation engine, the formal specifications of Defenses $D_1$, $D_2$, and $D_4$, Youden's $J$ calibration protocol, and the dual-evaluator evaluation harness with Human-in-the-Loop validation.
* **Chapter 4: Results** delivers empirical findings answering the six Research Questions, including multi-model baseline vulnerabilities, static defense efficacy, Youden's $J$ threshold optimization, the perimeter collapse of semantic filtering under adaptive camouflage, Stage 2 model compliance bottlenecks, and XSTest usability evaluations.
* **Chapter 5: Discussion** analyzes the theoretical and operational implications of the findings, articulating the stealth-efficacy trade-off, comparing model alignment paradigms, examining LLM-as-a-judge evaluation biases, and formulating actionable security guidelines for enterprise RAG deployments.
* **Chapter 6: Conclusion & Future Work** summarizes the primary academic contributions, outlines study limitations, and proposes high-value directions for future research in agentic AI security.
