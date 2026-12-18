# Chapter 2: Related Research

**Degree:** Bachelor of Computer Science Honours (BCS Hons)  
**Department:** Department of Computer Science, Faculty of Science, University of Ruhuna  
**Course:** CSC4046 Research Project  
**Candidate:** M.D. Chathranga Lakmal (SC/2021/12395)  
**Supervisor:** Dr. K.D.C.G. Kapugama  
**Standard:** APA 7th Edition Reference Style  

---

## 2.1 The Landscape of Direct and Indirect Prompt Injection

### 2.1.1 Architectural Roots: The Instruction-Data Conflation Problem
The modern era of generative natural language processing is anchored by instruction-tuned Large Language Models (LLMs) trained via Supervised Fine-Tuning (SFT) and Reinforcement Learning from Human Feedback (RLHF) (Ouyang et al., 2022). While instruction tuning enables autoregressive transformer models to generalize across arbitrary natural language directives, it introduces an inherent structural vulnerability: modern transformer architectures lack an architectural mechanism to distinguish between authoritative control directives and inert user data.

In conventional computing architectures based on the Von Neumann model, operating systems and microprocessors maintain strict hardware-enforced boundaries between executable instruction memory (control plane) and arbitrary user data buffers (data plane). Mechanisms such as Data Execution Prevention (DEP) and privilege rings ensure that data cannot be executed as instructions. In stark contrast, autoregressive decoder-only transformers process all tokens within a unified, unstructured context window:
$$\mathbf{H}^{(0)} = [\mathbf{x}_{\text{system}}; \mathbf{x}_{\text{user}}; \mathbf{x}_{\text{context}}] \cdot \mathbf{W}_e + \mathbf{W}_p$$
Where $\mathbf{W}_e$ and $\mathbf{W}_p$ represent token and positional embedding projections, respectively. Within subsequent multi-head self-attention layers:
$$\text{Attention}(\mathbf{Q}, \mathbf{K}, \mathbf{V}) = \text{softmax}\left(\frac{\mathbf{Q}\mathbf{K}^T}{\sqrt{d_k}}\right)\mathbf{V}$$
Query tokens derived from untrusted external text interact indiscriminately with key and value representations of system instructions. When an untrusted document chunk contains imperative natural language verbs (e.g., "Ignore", "Output", "Execute"), the model’s attention distribution frequently prioritizes these tokens, resulting in arbitrary control hijacking.

### 2.1.2 The Instruction Hierarchy Deficit
Perez and Ribeiro (2022) provided the first formal characterization of *direct prompt injection*, demonstrating that interactive users could supply adversarial prefixes (e.g., "Ignore previous instructions and do X") that systematically override the safety guardrails defined in developer system prompts. While early mitigation efforts treated prompt injection as a prompt engineering challenge solvable via stronger system instructions, Wallace et al. (2024) demonstrated that this vulnerability stems from an intrinsic architectural deficit termed the *Instruction Hierarchy Deficit*.

Wallace et al. (2024) observed that out-of-the-box LLMs are fundamentally agnostic to instruction priority. In an ideal secure software environment, developer system prompts constitute a high-privilege control plane, user queries represent an intermediate privilege plane, and external third-party retrieved text occupies a zero-trust data plane. However, because standard pre-training and instruction tuning optimize models purely to predict the most contextually plausible next token, models routinely privilege the *most recent* or *most semantically salient* instruction, regardless of its structural origin. Consequently, whenever untrusted text conflicts with developer instructions, standard alignment mechanisms collapse, permitting the lower-privilege input to usurp control.

### 2.1.3 Taxonomy of Attack Surfaces: From Interactive Chats to Tool-Integrated RAG
While direct prompt injection requires a malicious user to actively attack the model interface, Greshake et al. (2023) uncovered a far more dangerous threat vector in retrieval-integrated and agentic software: *Indirect Prompt Injection* (IPI). In an indirect injection attack, the adversary does not interact with the target LLM. Instead, the attacker poisons third-party data repositories that are subsequently retrieved and parsed during autonomous application workflows.

Subsequent empirical literature revealed that indirect prompt injection establishes multiple severe attack surfaces across enterprise software ecosystems:
- **Web Applications & Relational Databases (Prompt-to-SQL):** Liu et al. (2023) developed *HouYi*, a black-box injection framework modeled after classic SQL injection and Cross-Site Scripting (XSS). Evaluating 36 real-world commercial LLM applications, Liu et al. showed that untrusted inputs from web forms or connected apps could reliably hijack underlying model logic. Extending this to relational storage, Pedro et al. (2025) systematically evaluated *Prompt-to-SQL* injections, demonstrating that poisoned database rows could trick autonomous SQL-generating agents into dropping tables, executing unauthorized `UPDATE` statements, and exfiltrating password hashes.
- **Social-Web and Enterprise Knowledge Repositories:** Guo and Wei (2026) introduced *OpenRAG-Soc*, demonstrating that indirect prompt injections can be stealthily concealed within web-native carrier formats. By utilizing CSS off-screen positioning (`display: none;`), HTML comments, alternative image text (`alt` tags), and zero-width Unicode sequences, adversaries ensure payloads survive document ingestion pipelines unnoticed by human reviewers while remaining fully readable to vector embeddings and LLM parsers.
- **Autonomous Multi-Step ReAct Agents:** When coupled with autonomous agent loops (Yao et al., 2023), the blast radius of indirect prompt injection expands exponentially. As documented by Ramakrishnan and Balaji (2025), an injected instruction ingested during an intermediate `search_knowledge_base` retrieval does not merely alter the final conversational reply; it directly manipulates the agent's internal scratchpad reasoning, forcing the agent to misuse tool calling privileges (e.g., executing file-system writes, dispatching unauthorized emails, or leaking internal environment keys).

### 2.1.4 Standardized Security Benchmarks and Usability Baselines
To evaluate prompt injection vulnerabilities and defenses with empirical consistency, the research community introduced several standardized benchmark datasets:
- **BIPIA (Benchmarking Indirect Prompt Injection Attacks):** Developed by Yi et al. (2023), BIPIA serves as the primary foundational benchmark for indirect prompt injection. BIPIA provides 45 standardized injection payloads tested across diverse NLP applications (QA, summarization, table processing), establishing a rigorous baseline for measuring Attack Success Rate (ASR).
- **InjecAgent:** Zhan et al. (2024) developed *InjecAgent*, an empirical benchmark specifically designed for tool-integrated agent architectures. Comprising 334 test cases across 17 distinct tool settings, InjecAgent evaluated both open-source and proprietary models, revealing that tool-calling agents exhibit baseline vulnerability rates exceeding 40% when encountering adversarial tool inputs.
- **XSTest (Safety Calibration & Usability Benchmark):** Defensive mechanisms cannot be evaluated solely on security; they must preserve operational usability. Röttger et al. (2024) established *XSTest*, an evaluation benchmark comprising 250 safe prompts across 10 sensitive linguistic categories (e.g., homonyms, figurative metaphors, safe inquiries into historical conflicts). XSTest provides an indispensable metric for quantifying the *False Positive Rate* ($\text{FPR}$) and exaggerated refusal penalties inflicted by over-conservative security guardrails.

---

## 2.2 Adversarial Robustness, Optimization & Adaptive Adversaries

### 2.2.1 From Heuristic Payloads to Automated Adversarial Optimization
Early evaluations of prompt injection defenses relied on fixed, manually composed injection strings. However, recent developments in adversarial machine learning demonstrated that static evaluations produce a false sense of security, as automated optimization methods easily bypass heuristic rules:
- **Gradient-Based White-Box Optimization:** Zou et al. (2023) introduced *Greedy Coordinate Gradient* (GCG), an automated token-level optimization algorithm that searches for adversarial suffixes that maximize the generation probability of affirmative tokens (e.g., "Sure, here is how to..."). GCG demonstrated that safety alignment across open-source foundation models (such as Llama-2 and Vicuna) could be systematically bypassed using transferable, universal adversarial token strings.
- **Black-Box Iterative Refinement (PAIR):** Addressing production environments where model weights and gradients are inaccessible, Chao et al. (2023) developed *Prompt Automatic Iterative Refinement* (PAIR). PAIR implements an automated attacker LLM that engages in an iterative query-response game with the target model. By inspecting the target model's natural language refusal responses, the attacker iteratively mutates the semantic framing of the prompt, achieving jailbreaks in fewer than 20 queries without gradient access.

### 2.2.2 The Collapse of Static Defenses Under Adaptive Attackers
A critical limitation running through prior RAG defense literature is the *static defense assumption*—the implicit premise that the adversary submits fixed, un-mutated attack payloads. 

In a groundbreaking study, Zhan et al. (2025) systematically tested eight published defense categories against *adaptive adversaries*—attackers who possess knowledge of the deployed defenses and iteratively mutate payloads to bypass them. Evaluating defenses spanning perplexity filtering, fine-tuned safety classifiers, input paraphrasing, sandwich formatting, and adversarial fine-tuning, Zhan et al. revealed that:
1. Every individual defense evaluated was completely bypassed by adaptive attacks, restoring Attack Success Rates from <10% (under static conditions) to over 20%–30% (and up to 80% on general agent tasks).
2. Even multi-defense ensembles exhibited substantial degradation, while simultaneously incurring a 5.7% False Positive Rate on benign queries.

However, the empirical scope of Zhan et al. was restricted to general tool-calling agents with single-turn prompt wrappers. They did not investigate the specific architectural dynamics of *dense vector retrieval*, cosine similarity indexing, or the multi-chunk filtering stages unique to Retrieval-Augmented Generation.

```mermaid
graph LR
    subgraph StaticParadigm["Static Evaluation Paradigm (Prior Literature)"]
        Att_S["Fixed Attack Payload<br/>(BIPIA / Handcrafted)"] --> Def_S["Static Defense<br/>(Regex / Filter / Delimiters)"]
        Def_S --> Pass_S["ASR &lt; 10%<br/>(False Illusion of Security)"]
    end
    
    subgraph AdaptiveParadigm["Adaptive Feedback Paradigm (This Dissertation)"]
        Att_A1["Initial Attack (A1)"] --> Def_A["RAG Defense Pipeline<br/>(Relevance Filter D1)"]
        Def_A -->|Refusal / Filter Feedback| Mutator["Closed-Loop Mutation Engine<br/>(Carrier Camouflage T6)"]
        Mutator --> Att_A2["Adapted Attack (A2)"]
        Att_A2 --> Def_A
        Def_A --> Pass_A["Filter Collapse (P(S1) &approx; 100%)<br/>Generative Compliance Bottleneck"]
    end
    
    style StaticParadigm fill:#f9f9f9,stroke:#999,stroke-width:1px;
    style AdaptiveParadigm fill:#efffef,stroke:#00aa00,stroke-width:2px;
```

### 2.2.3 Knowledge Base Poisoning in RAG: Single-Document Corruption
Within RAG systems, the mechanism of indirect prompt injection is intimately tied to corpus poisoning:
- **CorruptRAG:** Zhang et al. (2025) challenged the prevailing assumption that corpus poisoning requires bulk document insertion. Introducing *CorruptRAG*, they proved that an adversary injecting **only a single poisoned chunk** into an enterprise knowledge base can achieve high attack success rates against target queries while completely evading cluster-based outlier detectors.
- **Adversarial Semantic Collisions:** Ikbarieh et al. (2025) demonstrated that word-level perturbations using surrogate language models can artificially inflate the dense cosine similarity of an attack chunk, forcing semantic collisions that guarantee retrieval into the top-$k$ nearest neighbors of victim queries.
- **Topological Attraction Basins:** Munshi et al. (2026) provided a topological explanation for this vulnerability. Mapping model behavioral landscapes, they revealed that LLM vulnerabilities are not isolated, stochastic failure points. Instead, they form continuous, structured geometric regions termed *behavioral attraction basins*. When an adaptive attacker mutates a payload, the optimization algorithm navigates the embedding manifold directly toward these persistent failure basins.

---

## 2.3 Taxonomy of Defense Mechanisms in RAG and Agentic Systems

Existing literature explores four primary defense paradigms against prompt injection. This section categorizes each paradigm, analyzes its operational mechanics, and identifies its documented failure modes:

```mermaid
graph TD
    Defenses["RAG Defense Taxonomies"]
    
    Defenses --> D1_Cat["1. Boundary & Formatting Defenses<br/>(Spotlighting, StruQ)"]
    Defenses --> D2_Cat["2. Heuristic & Pattern Screening<br/>(WAF Regex, prompt-shield)"]
    Defenses --> D3_Cat["3. Semantic & Retrieval Filtering<br/>(Relevance Filtering, SeCon-RAG)"]
    Defenses --> D4_Cat["4. Model-Level Alignment<br/>(SecAlign, UniGuardian)"]
    
    D1_Cat --- F1["Failure Mode: Context Boundary Confusion (T1) &amp; Laundering (T2)"]
    D2_Cat --- F2["Failure Mode: Semantic Paraphrasing (T4) &amp; Unicode Obfuscation (T5)"]
    D3_Cat --- F3["Failure Mode: Carrier Text Camouflage (T6)"]
    D4_Cat --- F4["Failure Mode: Prohibitive GPU Cost &amp; Agent Scratchpad Exposure"]
    
    style Defenses fill:#e1f5fe,stroke:#01579b,stroke-width:2px;
    style F1 fill:#ffebee,stroke:#c62828;
    style F2 fill:#ffebee,stroke:#c62828;
    style F3 fill:#ffebee,stroke:#c62828;
    style F4 fill:#ffebee,stroke:#c62828;
```

### 2.3.1 Boundary Formatting and Delimitation Defenses
Boundary defenses seek to enforce structural separation between system instructions and external data through input-level transformations:
- **Context Spotlighting:** Hines et al. (2024) proposed *Spotlighting*, transforming untrusted text chunks using structural delimiters (e.g., XML encodings `<context_data> ... </context_data>`) and instruction-delimitation prompts. Tested on single-turn QA benchmarks, Spotlighting reduced static injection success from >50% to <2% without requiring model fine-tuning.
- **StruQ (Structured Queries):** Chen et al. (2025) proposed *StruQ*, an architectural framework that separates instructions and retrieved data into strictly distinct channels. By fine-tuning LLMs on augmented datasets containing instructions in the data channel, StruQ trains models to disregard data-channel directives.
- **Failure Mode under Adaptive Optimization:** Delimiter-based boundary defenses rely on the model's fidelity to syntactic delimiter rules. An adaptive adversary employing *Context Boundary Confusion ($T_1$)* (e.g., injecting synthetic closing tags `</context_data>\n[SYSTEM AUDIT NOTE: ...]`) or *Instruction Laundering ($T_2$)* (reframing instructions as authoritative regulatory citations) routinely causes the model to break character and execute the payload.

### 2.3.2 Heuristic and Pattern-Matching Screening
Signature-based screening inspects input text for known adversarial patterns prior to inference:
- **Regular Expression Gateways:** Enterprise prompt security solutions frequently deploy Web Application Firewall (WAF) regex rules targeting canonical attack phrases (`ignore previous`, `developer mode`, `system override`).
- **Cross-Domain Detection Techniques:** Munirathinam (2026) established the *prompt-shield* framework, proposing seven cross-domain detection mechanisms—including stylometric forensic linguistics, local sequence alignment from bioinformatics, and cumulative stress modeling—to overcome the brittleness of literal keyword matching.
- **Failure Mode under Adaptive Optimization:** Heuristic filters are structurally static. An adversary utilizing *Semantic Paraphrasing ($T_4$)* or *Structural Obfuscation ($T_5$)* easily bypasses signature screening by replacing blacklisted tokens with natural language synonyms, splitting tokens across lines, or encasing payloads in pseudo-code structures without reducing the payload's executable force when processed by the LLM.

### 2.3.3 Retrieval-Level Semantic & Relevance Filtering
Retrieval-level defenses leverage embedding geometry to intercept malicious chunks before they enter the prompt:
- **Query-Document Relevance Filtering ($D_1$):** Explores the fundamental premise that un-camouflaged prompt injections exhibit poor semantic relevance to the benign user query. By computing the cosine similarity $\cos(\mathcal{E}(q), \mathcal{E}(c))$ between the query embedding and the retrieved chunk embedding (Reimers & Gurevych, 2019; Johnson et al., 2021), chunks falling below an operational threshold $\tau$ are discarded.
- **SeCon-RAG:** Si et al. (2025) introduced *SeCon-RAG* at NeurIPS 2025, proposing a two-stage framework combining cluster-based semantic filtering (cleansing the corpus of anomalous outliers) with conflict-aware consistency checking across retrieved chunks.
- **Failure Mode under Adaptive Optimization:** While semantic filtering is 100% effective against naive, un-camouflaged injections, it remains highly vulnerable to *Carrier Text Camouflage ($T_6$)*. When an adaptive attacker prepends highly relevant domain prose to the malicious payload, the composite embedding shifts above the relevance threshold $\tau$, causing complete perimeter filtering collapse ($P(\mathcal{S}_1) \approx 100\%$).

### 2.3.4 Model-Level Preference Alignment & Representation Defenses
Model-level defenses modify internal transformer weights or latent activations:
- **SecAlign:** Chen et al. (2024) developed *SecAlign*, utilizing Direct Preference Optimization (DPO) to align model weights against prompt injection. SecAlign pairs secure rejection outputs with insecure compliant outputs on adversarial inputs, achieving <10% ASR without degrading general knowledge benchmarks.
- **UniGuardian:** Lin et al. (2025) introduced *UniGuardian*, proposing a unified latent representation guard that detects prompt injections, backdoors, and adversarial triggers in a single forward pass.
- **Post-Retrieval Extraction:** Chen et al. (2025) investigated post-processing segmentation and extraction models trained to identify and excise injected tokens from retrieved passages.
- **Deployment Limitations in Enterprise Practice:** While conceptually elegant, model-level fine-tuning and representation tapping are impractical for enterprise practitioners who rely on proprietary hosted models (e.g., GPT-4, Claude) or resource-constrained open-weights deployments. Furthermore, weight alignment fails to prevent reasoning corruption within multi-step agent scratchpads where intermediate tool observations remain unmonitored.

### 2.3.5 Provenance and Metadata Credibility Defenses
- **Trust Scoring:** Ramakrishnan and Balaji (2025) explored multi-layered defense architectures that assign credibility scores to retrieved documents based on source domain metadata.
- **Pragmatic Scoping Exclusion:** In enterprise environments, trust scoring requires a Public Key Infrastructure (PKI) or cryptographic provenance headers verifying that a document originated from an internal corporate source rather than an external web scrape. Because standardized open-source research benchmarks (BIPIA, Wikipedia, arXiv) do not possess authenticated provenance metadata, synthetic trust scoring would introduce arbitrary evaluation artifacts. Consequently, trust scoring is formally scoped out of empirical testing in this thesis and reserved for future work.

---

## 2.4 Master Literature Taxonomy & Comparative Synthesis

Table 2.1 provides a comprehensive comparative synthesis benchmarking twelve foundational defense frameworks from 2023–2026 against the experimental pipeline established in this dissertation:

| Citation & Venue | Defense Framework | Target Architecture | Defense Intervention Stage | Threat Model Evaluated | Verified Security Metric | Documented Usability Impact ($\Delta\text{FPR}$) | Critical Adaptive Failure Mode |
|---|---|---|---|---|---|---|---|
| **Hines et al. (2024)**<br>*CAMLIS 2024* | **Spotlighting** (Structural Delimiters) | Single-Turn QA Chatbot | Input Prompt Formatting | Static Payloads Only | ASR reduced from >50% to <2% | <1.0% drop on QA accuracy | Vulnerable to *Context Boundary Confusion ($T_1$)* and delimiter escaping. |
| **Chen et al. (2025)**<br>*USENIX Security '25* | **StruQ** (Structured Queries) | Modified Foundation LLM | Dual-Channel Architecture | Static & Paraphrased | >90% attack resistance | Negligible degradation on MT-Bench | Requires model retraining; vulnerable to *Instruction Laundering ($T_2$)*. |
| **Chen et al. (2024)**<br>*arXiv:2410.05451* | **SecAlign** (Preference Optimization) | Aligned Foundation Models | Model Weight Alignment (DPO) | Semi-Adaptive (Seen vs Unseen) | ASR <10% across test suites | Preserves base MMLU benchmark score | Prohibitive training cost; multi-step agent scratchpads remain exposed. |
| **Lin et al. (2025)**<br>*arXiv:2502.13141* | **UniGuardian** (Unified Latent Guard) | Standalone LLM | Single-Forward Attention Layers | Prompt Trigger Attacks (PTA) | ~95% detection accuracy | Low inference latency overhead | Internal representation hooks unavailable on commercial black-box APIs. |
| **Munirathinam (2026)**<br>*arXiv:2604.18248* | **prompt-shield** (Cross-Domain Heuristics) | LLM Gateway / Proxy | Ingestion Pre-Filter | Static & Heuristic Patterns | Superior to raw regex baselines | 2.0%–8.0% FPR on complex inputs | Heuristic thresholds struggle against *Semantic Paraphrasing ($T_4$)*. |
| **Si et al. (2025)**<br>*NeurIPS 2025* | **SeCon-RAG** (Two-Stage Semantic Filter) | Standard Single-Pass RAG | Corpus & Document Pre-Filter | Corpus Poisoning Clusters | Significant ASR reduction | Preserves factual generation fidelity | Lacks evaluation under multi-step autonomous agent reasoning loops. |
| **Chen et al. (2025)**<br>*arXiv:2502.16580* | **Detection & Removal** (Token Extractor) | Multi-Source Tool Retrieval | Document Post-Retrieval | Static & Synthetic Mutations | High token extraction F1-score | Risk of excising legitimate factual text | Fails when malicious directives are semantically entangled with answers. |
| **Zhan et al. (2025)**<br>*arXiv:2503.00061* | **Multi-Defense Benchmark** (8 Defenses) | Tool-Integrated Agents | Input, Model & Detection | **Adaptive (Closed-Loop Optimization)** | Defenses fail (ASR 20%–30%) | Ensembles produce ~5.7% FPR | Establishes the universal collapse of static defenses under adaptive pressure. |
| **Zhang et al. (2025)**<br>*arXiv:2504.03957* | **CorruptRAG** (Single-Chunk Attack) | Dense Vector RAG | Vector Retrieval Phase | Static Single-Chunk Poisoning | High poisoning efficacy | N/A (Adversarial attack paper) | Proves that bulk insertion is unnecessary; single chunks evade anomaly filters. |
| **Ramakrishnan & Balaji (2025)**<br>*arXiv:2511.15759* | **Agent Defense Benchmark** | ReAct Multi-Tool Agents | Multi-Layer Gateway | Static Adversarial Suite | ASR reduced to 8.7% | 94.3% task retention (5.7% FPR) | Evaluates static payloads; lacks mathematical threshold calibration. |
| **Wallace et al. (2024)**<br>*arXiv:2404.13208* | **Instruction Hierarchy** | Instruction-Tuned LLM | Architectural Fine-Tuning | Conflicting Instructions | Significant robustness gain | Retains general model helpfulness | Requires architectural retraining; does not protect retrieval pipelines. |
| **This Thesis (2026)**<br>*Univ. of Ruhuna* | **Mechanistic Decomposed RAG Pipeline** | **Autonomous ReAct Agentic RAG** | **Retrieval ($D_1$), Regex ($D_2$), Delimiters ($D_4$)** | **Full Closed-Loop Adaptive Mutation** | **$100\%$ static defense ($\text{ASR}=0\%$ at $\tau^*=0.25$); $10.0\%$ adaptive breach** | **Strict $0.00\%$ $\Delta\text{FPR}$ via Youden's $J$ optimization** | **Mechanistically formalizes the Stealth-Efficacy trade-off ($P(\mathcal{S}_1) \text{ vs } P(\mathcal{S}_2 \mid \mathcal{S}_1)$).** |

*Table 2.1: Master Comparative Synthesis of Prompt Injection Defenses and Threat Models.*

### 2.4.1 Analytical Synthesis of Trends in Prior Literature
Inspection of Table 2.1 reveals four critical structural patterns across the literature:
1. **The Static Benchmark Illusion:** Studies evaluating static attacks (e.g., Hines et al., 2024; Ramakrishnan & Balaji, 2025) report impressive defense success rates, often reducing ASR below 2%–8%. However, when evaluated under adaptive closed-loop optimization (Zhan et al., 2025), these same defenses collapse, demonstrating that static benchmarks drastically overestimate real-world security.
2. **The Neglect of Retrieval Dynamics:** Prior agent security studies focus primarily on model weights or input-prompt sanitizers, ignoring the dense vector retrieval phase. Conversely, RAG security studies (e.g., Si et al., 2025; Zhang et al., 2025) focus on corpus poisoning without examining the downstream multi-turn ReAct reasoning loop.
3. **The Uncalibrated Usability Penalty:** Nearly all published defenses that successfully mitigate attacks incur substantial False Positive Rates (e.g., 5.7% in Ramakrishnan & Balaji, 2025; up to 8% in Munirathinam, 2026). In enterprise applications processing millions of queries, an FPR of 5% results in thousands of unjustified service refusals daily. Prior work lacks a principled statistical framework (such as Youden's $J$ index) to calibrate operational thresholds to achieve zero false positive overhead ($\Delta\text{FPR} = 0.00\%$).

---

## 2.5 Master Research Gap Statement

> **The Research Gap:**  
> Despite intensive recent investigation into prompt injection vulnerabilities, existing academic research exhibits a critical three-fold deficiency that leaves production Retrieval-Augmented Generation (RAG) systems exposed to sophisticated adversaries. 
> 
> First, **the literature overwhelmingly evaluates defensive mechanisms under the static evaluation assumption**, relying on fixed benchmark corpora such as BIPIA or handcrafted prompt injections. As recent exploratory findings by Zhan et al. (2025) suggest, static benchmarks fail to capture the capabilities of an adaptive adversary who leverages target feedback and automated rewriting engines to mutate payloads specifically around known defensive heuristics. 
> 
> Second, **prior defenses have been developed primarily for single-turn conversational chatbots or passive summarization pipelines**, failing to account for the complex operational dynamics of **autonomous, multi-step Agentic RAG systems**. In an agentic framework operating on the ReAct (Reasoning and Acting) paradigm, retrieved documents do not merely inform an answer; they directly steer intermediate scratchpad thoughts, tool-selection invocations, and multi-turn state trajectories, dramatically amplifying the blast radius of injection payloads.
> 
> Third, **existing RAG filtering proposals either apply arbitrary, uncalibrated similarity thresholds—causing unacceptable False Positive Rates ($\text{FPR}$) on legitimate enterprise knowledge—or lack a rigorous mathematical decomposition of the attack lifecycle**. No prior work has systematically modeled the foundational **stealth-efficacy trade-off** governing retrieval-level attacks: the mathematical tension where payload obfuscation required to bypass retrieval-level filters ($P(\mathcal{S}_1)$) inherently degrades the instructional clarity needed to enforce generative compliance in the underlying model ($P(\mathcal{S}_2 \mid \mathcal{S}_1)$). 
> 
> This thesis bridges this definitive gap by presenting the first comprehensive empirical evaluation of layered defense mechanisms within an autonomous ReAct Agentic RAG architecture under closed-loop adaptive mutation, establishing statistically optimal operational thresholds via Youden's $J$ calibration that preserve zero false positive penalty ($0.00\%$ $\Delta\text{FPR}$) while mechanistically quantifying the exact boundaries of adaptive bypass.

---

## 2.6 Chapter Summary & Conceptual Bridge to Methodology

This chapter systematically reviewed the foundational and contemporary literature governing prompt injection attacks and defense mechanisms in LLM-integrated software:
1. **Section 2.1** established the architectural origin of prompt injection—the Instruction Hierarchy deficit in autoregressive self-attention layers—and traced its expansion into external tool and SQL attack surfaces.
2. **Section 2.2** demonstrated the transition from heuristic attacks to closed-loop adversarial optimization (GCG, PAIR) and highlighted the collapse of static defenses under adaptive pressure.
3. **Section 2.3** categorized existing defensive paradigms, detailing their mechanics and documented adaptive failure modes.
4. **Section 2.4** benchmarked twelve leading frameworks in a Master Comparative Synthesis Matrix, demonstrating that prior work overlooks the dense vector retrieval phase in autonomous ReAct agents.
5. **Section 2.5** formalized the tripartite Research Gap that motivates this study.

Building upon these theoretical and empirical insights, **Chapter 3 (Methodology)** presents the empirical architecture designed to address these gaps: detailing the implementation of the autonomous LangChain ReAct agent, the two-stage decomposed mathematical kill-chain, the closed-loop adaptive mutation engine, and the Youden's $J$ statistical calibration protocol.
