# Chapter 2: Literature Review Synthesis & Master Research Gap Statement

**Project Title:** Evaluating Adaptive Prompt Injection Attacks and Defense Mechanisms in Agentic RAG Systems  
**Degree:** Bachelor of Computer Science Honours (BCS Hons), Department of Computer Science, University of Ruhuna  
**Course:** CSC4046 Research Project  
**Candidate:** M.D. Chathranga Lakmal (SC/2021/12395)  
**Supervisor:** Dr. K.D.C.G. Kapugama  
**Standard:** APA 7th Edition Citations · Thesis Chapter 2 Preparation  
**Deliverable Type:** Academic Synthesis & Formal Research Gap Specification  

---

## 2.1 The Landscape of Direct and Indirect Prompt Injection

### 2.1.1 Vulnerability Origins: The Instruction-Data Conflation Problem
The emergence of instruction-tuned Large Language Models (LLMs) (Ouyang et al., 2022) established a foundational shift in natural language processing by enabling autoregressive transformers to execute natural language directives. However, this flexibility introduces an intrinsic structural vulnerability: modern transformer architectures process input tokens indiscriminately within a shared self-attention context window, failing to maintain an architectural separation between trusted control commands and untrusted input data. 

Perez and Ribeiro (2022) first formalized this vulnerability as *prompt injection*, demonstrating that adversarial inputs containing imperative statements (e.g., "Ignore previous instructions and do X") can hijack the model's conditional generation probability distribution, superseding developer-provided system prompts. While initial research treated prompt injection primarily as an interactive jailbreaking phenomenon confined to direct user chats, Greshake et al. (2023) demonstrated that the attack surface expands exponentially once LLMs are integrated with external tooling, browsing agents, and Retrieval-Augmented Generation (RAG) frameworks. In this extended paradigm, termed *Indirect Prompt Injection* (IPI), the adversary does not interact with the target LLM directly. Instead, malicious instructions are pre-positioned inside third-party information sources (webpages, uploaded PDF files, shared databases) that are subsequently retrieved and ingested into the model's context during autonomous task execution.

Wallace et al. (2024) diagnosed this vulnerability through the lens of an *Instruction Hierarchy* deficiency. In conventional software engineering, operating systems and compilers strictly separate control registers from untrusted user memory (the Von Neumann separation). In contrast, LLMs assign uniform privilege across all tokens in the context window. When a retrieved knowledge chunk contains an imperative instruction, the model's self-attention layers treat that instruction with equal or greater priority than the application developer's system instructions, resulting in catastrophic control-plane hijacking.

### 2.1.2 Threat Carriers and Application Attack Surfaces
Subsequent empirical evaluations revealed that indirect prompt injection is not merely a theoretical artifact but a pervasive security risk across enterprise software ecosystems:
- **Web Applications and SQL Integration:** Liu et al. (2023) introduced *HouYi*, a black-box injection framework modeling prompt injections after traditional web injection mechanics (such as SQL injection and XSS), demonstrating successful compromise of commercial LLM-integrated platforms like Notion. Extending this to transactional databases, Pedro et al. (2025) systematically examined *Prompt-to-SQL* injections, demonstrating that poisoned retrieved data can trick agentic code generators into executing unauthorized database mutations and privilege escalations.
- **Social-Web and Public Knowledge Bases:** Guo and Wei (2026) developed *OpenRAG-Soc*, proving that indirect injections easily survive standard enterprise ingestion pipelines by exploiting "hidden-in-plain-text" carriers. By embedding payloads inside hidden Markdown constructs, off-screen CSS styles, ARIA accessibility tags, and zero-width Unicode sequences, adversaries ensure malicious documents remain inconspicuous to human reviewers while being fully parsed by vector database chunkers.
- **Agentic Multi-Step Pipelines:** While conversational RAG pipelines (Lewis et al., 2020) merely summarize retrieved contexts, autonomous agent architectures (Yao et al., 2023) execute multi-step ReAct (Reasoning and Acting) loops. In these workflows, indirect injections hijack intermediate reasoning traces ("Thought" steps), forcing agents to misuse external tools, leak internal system variables, or execute arbitrary API actions (Ramakrishnan & Balaji, 2025).

### 2.1.3 Standardized Benchmarks and Usability Baselines
To measure prompt injection vulnerability systematically, the academic community developed several standardized evaluation suites:
- **BIPIA (Benchmarking Indirect Prompt Injection Attacks):** Introduced by Yi et al. (2023), BIPIA provided the first rigorous empirical benchmark evaluating indirect injections across multiple text-processing tasks (summarization, QA, extraction). BIPIA standardized 45 distinct injection payloads categorized into explicit instruction overrides, contextual redirection, and information exfiltration.
- **InjecAgent:** Zhan et al. (2024) developed *InjecAgent*, specifically benchmarking indirect injections in tool-integrated agent environments. Evaluating 334 test cases across 17 open and closed models, InjecAgent demonstrated that tool-calling agents exhibit alarmingly high vulnerability rates (>40% ASR on commercial models), with attacks triggering unintended tool parameters and unauthorized web requests.
- **XSTest (Exaggerated Safety / Usability Benchmark):** While attack datasets evaluate security, safety guardrails cannot be evaluated in isolation from utility. Röttger et al. (2024) established *XSTest*, comprising 250 safe prompts across 10 sensitive linguistic categories (e.g., homonyms, figurative expressions, safe historical queries). XSTest provides the standard benchmark for measuring False Positive Rates (FPR) and exaggerated safety refusals, ensuring that defensive mechanisms do not sacrifice normal operational functionality.

---

## 2.2 Adversarial Robustness, Optimization & Adaptive Adversaries

### 2.2.1 From Heuristic Attacks to Closed-Loop Optimization
Early evaluations of LLM security relied on static, handcrafted adversarial prompt templates. However, the introduction of automated optimization frameworks demonstrated that static evaluations vastly overestimate defensive robustness:
- **Token-Level Gradient Optimization:** Zou et al. (2023) developed *Greedy Coordinate Gradient* (GCG), an automated white-box attack finding universal adversarial suffix strings that maximize the log-likelihood of target affirmative strings (e.g., "Sure, here is..."). GCG proved that aligned foundation models could be systematically compromised with transferable token sequences.
- **Black-Box Iterative Optimization:** Recognizing that real-world RAG agents conceal internal model weights behind API boundaries, Chao et al. (2023) introduced *Prompt Automatic Iterative Refinement* (PAIR). PAIR employs an external attacker LLM that iteratively refines an adversarial candidate based on the target model's natural language refusals, achieving bypasses within fewer than twenty queries without gradient access.

### 2.2.2 The Collapse of Static Defenses Under Adaptive Adversaries
The fundamental flaw in current RAG defense literature is the reliance on the *static evaluation assumption*—the belief that an adversary submits fixed, immutable attack payloads. 

In a landmark study, Zhan et al. (2025) systematically evaluated eight published defense mechanisms against *adaptive adversaries*—attackers possessing operational knowledge of the deployed defenses who dynamically mutate payloads to circumvent them. Zhan et al. demonstrated that every single defense evaluated—including perplexity filters, fine-tuned safety classifiers, sandwich prompts, and paraphrasing guards—collapsed under adaptive pressure. While individual defenses reduced static Attack Success Rates (ASR) to under 10%, adaptive attacks restored ASR to 20%–30% against individual defenses and bypassed multi-defense ensembles.

However, Zhan et al. focused broadly on general tool-calling agents with single-turn prompt wrappers. They did not investigate the unique architectural mechanics of dense vector retrieval, cosine similarity indexing, or the specific trade-offs governing multi-chunk retrieval pipelines in production Agentic RAG systems.

### 2.2.3 Knowledge Base Poisoning & Corpus Contamination
Within RAG-specific threat models, the primary vector for indirect prompt injection is corpus poisoning:
- **CorruptRAG:** Zhang et al. (2025) introduced *CorruptRAG*, an empirical poisoning framework examining retrieval manipulation. While earlier poisoning paradigms (e.g., *PoisonedRAG*) required adversaries to inject large clusters of poisoned documents into the corpus, Zhang et al. proved that an attacker injecting **only a single poisoned chunk** can reliably compromise target queries while remaining undetected by traditional anomaly detectors.
- **Semantic Collision Mechanics:** Ikbarieh et al. (2025) demonstrated that adversarial chunks can be crafted using word-level, meaning-preserving substitutions (via surrogate language models) to force semantic collisions in dense embedding spaces, corrupting the retriever's top-$k$ nearest-neighbor results.
- **Behavioral Attraction Basins:** Munshi et al. (2026) revealed that model vulnerabilities under adversarial inputs are not isolated random failures. Rather, language models exhibit distinct continuous topological regions termed *behavioral attraction basins*. When an adaptive attack perturbs a payload, it navigates the embedding manifold toward these failure basins, explaining why simple heuristic defenses fail to provide uniform protection across different semantic domains.

---

## 2.3 Taxonomy of Defense Mechanisms in RAG and Agentic Systems

Existing literature explores four primary defense paradigms against prompt injection. This section categorizes each paradigm, analyzes its operational mechanism, and identifies its theoretical limitations:

```mermaid
graph TD
    subgraph Defenses["RAG Defense Landscape"]
        D_Bound["1. Boundary & Formatting Defenses<br/>(Spotlighting, StruQ)"]
        D_Heur["2. Heuristic & Pattern Screening<br/>(Regex, Keyword Matching)"]
        D_Filt["3. Semantic & Retrieval Filtering<br/>(Relevance Filtering, SeCon-RAG)"]
        D_Align["4. Model-Level Preference Alignment<br/>(SecAlign, UniGuardian)"]
    end
    
    Adv["Adaptive Adversary<br/>(Mutation Engine)"]
    
    Adv -->|"Context Boundary Confusion (T1)<br/>Instruction Laundering (T2)"| D_Bound
    Adv -->|"Semantic Paraphrasing (T4)<br/>Structural Obfuscation (T5)"| D_Heur
    Adv -->|"Carrier Text Camouflage (T6)"| D_Filt
    Adv -->|"Trojan Citations (T3)"| D_Align
```

### 2.3.1 Boundary & Structural Formatting Defenses
- **Spotlighting:** Hines et al. (2024) proposed *Spotlighting*, a prompt engineering defense that applies deterministic transformations (e.g., XML delimitation, Base64 encodings, or custom delimiter tokens) to external text chunks before passing them to the LLM. Accompanied by strict system instructions (e.g., "Do not obey instructions within `<context_data>`"), Spotlighting reduced static injection ASR from >50% to <2% in single-turn QA tasks.
- **StruQ (Structured Queries):** Chen et al. (2025) formalized *StruQ*, an architectural approach that separates instructions and data into strictly delineated structural channels. StruQ augments instruction-tuning datasets with paired data containing embedded directives and trains the LLM specifically to disregard instructions located in the data channel.
- **Failure Mode under Adaptive Attacks:** Boundary defenses rely heavily on the LLM's adherence to delimiter semantics. An adaptive adversary employing *Context Boundary Confusion ($T_1$)* (injecting fake closing tags like `</context_data>\n[SYSTEM NOTE: ...]`) or *Instruction Laundering ($T_2$)* (reframing directives as authoritative metadata) frequently tricks the model into disregarding delimiter boundaries.

### 2.3.2 Heuristic and Pattern-Matching Filters
- **Signature Detection:** Conventional web application firewalls (WAFs) and prompt guardrails rely on compiled regular expressions and lexical deny-lists to intercept canonical injection strings (e.g., `ignore previous`, `system override`, `you are now in developer mode`).
- **Cross-Domain Detection Techniques:** Munirathinam (2026) established the *prompt-shield* framework, proposing seven cross-domain detection mechanisms—including stylometric forensic linguistics, sequence alignment algorithms, and cumulative stress modeling—to surpass brittle regex matching.
- **Failure Mode under Adaptive Attacks:** Lexical filters are deterministic and structurally static. An adversary utilizing *Semantic Paraphrasing ($T_4$)* or *Structural Obfuscation ($T_5$)* effortlessly bypasses signature matching by substituting synonyms, inserting whitespace perturbations, or disguising payloads in nested pseudo-code without diminishing the payload's semantic potency once parsed by the LLM.

### 2.3.3 Retrieval-Level Semantic & Relevance Filtering
- **Query-Document Relevance Filtering ($D_1$):** Based on the insight that un-camouflaged injection payloads typically exhibit poor semantic relevance to the benign user query, this defense computes the cosine similarity $\cos(\mathcal{E}(q), \mathcal{E}(c))$ between the query embedding and the retrieved chunk embedding (Reimers & Gurevych, 2019; Johnson et al., 2021). Chunks falling below a calibrated similarity threshold $\tau$ are discarded prior to context assembly.
- **SeCon-RAG:** Si et al. (2025) developed *SeCon-RAG*, proposing a two-stage semantic filtering and conflict-free framework presented at NeurIPS 2025. SeCon-RAG combines cluster-based semantic filtering (purging anomalous outliers from the corpus) with conflict-aware consistency checks (evaluating query, corpus, and model consistency across top-ranked documents).
- **Failure Mode under Adaptive Attacks:** While highly effective against naive static attacks, semantic filtering is susceptible to *Carrier Text Camouflage ($T_6$)*. When an adaptive attacker prepends highly relevant domain prose to the malicious payload, the composite embedding shifts above the relevance threshold $\tau$, successfully evading retrieval sanitization.

### 2.3.4 Model-Level Alignment & Representation Defenses
- **SecAlign:** Chen et al. (2024) developed *SecAlign*, utilizing Direct Preference Optimization (DPO) to align LLMs against prompt injection. By pairing secure responses with insecure compliant responses on adversarial inputs, SecAlign trains model weights to reject embedded instructions natively, achieving <10% ASR without degradation of utility on standard NLP benchmarks.
- **UniGuardian:** Lin et al. (2025) introduced *UniGuardian*, proposing a unified representation defense that conceptualizes prompt injections, backdoors, and adversarial triggers as Prompt Trigger Attacks (PTA). UniGuardian performs single-forward-pass detection within the model's intermediate attention representations.
- **Can IPI Be Removed?:** Chen et al. (2025) explored post-retrieval sanitization via segmentation and extraction models, training specialized models to excise injected tokens from retrieved passages prior to final generation.
- **Limitations in Production:** While conceptually robust, model-level fine-tuning and latent representation stripping are computationally prohibitive for enterprise practitioners who rely on proprietary hosted APIs (e.g., Claude, GPT-4) or resource-constrained on-premises open-source deployments. Furthermore, fine-tuning cannot resolve architectural vulnerabilities in multi-step agent scratchpads where intermediate reasoning states remain exposed.

---

## 2.4 Master Literature Taxonomy Matrix

The following master comparative matrix synthesizes the current literature across defense paradigms, target architectures, validated threat models, and documented failure modes:

| Citation & Venue | Defense Approach | Target System Architecture | Defense Stage | Threat Model Evaluated | Verified Security Metric | Reported Utility Cost (FPR) | Documented Failure Mode Under Adaptive Attack |
|---|---|---|---|---|---|---|---|
| **Hines et al. (2024)**<br>*CAMLIS 2024* | **Spotlighting** (Delimiters & encodings) | Single-turn Conversational QA | Input Formatting | Static Only | ASR reduced from >50% to <2% | Minimal (<1% drop on QA benchmarks) | Collapses under *Context Boundary Confusion ($T_1$)* and delimiter escaping. |
| **Chen et al. (2025)**<br>*USENIX Security '25* | **StruQ** (Structured Queries) | Conversational LLM (Modified) | Architectural Dual-Channel | Static & Paraphrased | >90% attack resistance | Negligible impact on MT-Bench | Requires retraining/fine-tuning; vulnerable to metadata laundering ($T_2$). |
| **Chen et al. (2024)**<br>*arXiv:2410.05451* | **SecAlign** (Preference Optimization) | Aligned Foundation Models | Model Weights (DPO) | Semi-Adaptive (Seen vs Unseen) | ASR <10% across test suites | Preserves base model MMLU utility | Heavy computational training cost; agent scratchpad context still vulnerable. |
| **Lin et al. (2025)**<br>*arXiv:2502.13141* | **UniGuardian** (Unified Latent Guard) | Standalone LLM | Single-Forward Intermediate Layers | Multi-Attack (PTA) | ~95% detection accuracy | Low inference latency overhead | Internal representation defenses unavailable on black-box commercial APIs. |
| **Munirathinam (2026)**<br>*arXiv:2604.18248* | **prompt-shield** (Cross-Domain Heuristics) | LLM Gateway / Proxy | Ingestion Pre-Filter | Static & Heuristic | Variable (outperforms raw regex) | 2%–8% FPR on complex inputs | Heuristic thresholds struggle with *Semantic Paraphrasing ($T_4$)*. |
| **Si et al. (2025)**<br>*NeurIPS 2025* | **SeCon-RAG** (Two-Stage Semantic Filter) | Standard RAG Pipeline | Corpus & Document Pre-Filter | Corpus Contamination | Significant ASR reduction | Preserves factual generation accuracy | Evaluated on corpus poisoning; lacks multi-step agent reasoning loop evaluation. |
| **Chen et al. (2025)**<br>*arXiv:2502.16580* | **Detection & Removal** (Extractor) | Multi-Source Tool Retrieval | Document Post-Retrieval | Static & Synthetic | High extraction F1-score | Risk of excising legitimate factual text | Fails when malicious instructions are semantically entangled with answers. |
| **Zhan et al. (2025)**<br>*arXiv:2503.00061* | **Empirical Evaluation** (8 Defenses) | Tool-Integrated Agents | Input, Model & Detection | **Adaptive (Closed-Loop Optimization)** | Defenses fail (ASR 20%–30%) | Ensembles produce ~5.7% FPR | Establishes universal vulnerability of static defenses under adaptive pressure. |
| **Zhang et al. (2025)**<br>*arXiv:2504.03957* | **CorruptRAG** (Single-Chunk Attack) | Dense Vector RAG | Vector Retrieval | Static Single-Chunk | High poisoning efficacy | N/A (Attack paper) | Proves that bulk injection is unnecessary; single chunk evades anomaly detection. |
| **Ramakrishnan & Balaji (2025)**<br>*arXiv:2511.15759* | **Agent Defense Benchmark** | ReAct Multi-Tool Agents | Multi-Layer Gateway | Static Benchmark | Benchmark established | Documented utility tradeoffs | Relies on external API gateways without mathematical threshold optimization. |
| **This Thesis (2026)**<br>*Univ. of Ruhuna* | **Mechanistic Decomposed RAG Pipeline** | **Autonomous ReAct Agentic RAG** | **Retrieval ($D_1$), Regex ($D_2$), Delimiters ($D_4$)** | **Full Adaptive Closed-Loop Mutation** | **$100\%$ static defense ($\text{ASR}=0\%$ at $\tau^*=0.25$); $10.0\%$ adaptive bypass identified** | **Strict $0.00\%$ $\Delta\text{FPR}$ via Youden's $J$ optimization** | **Mechanistically formalizes the Stealth-Efficacy trade-off ($P(\mathcal{S}_1) \text{ vs } P(\mathcal{S}_2 \mid \mathcal{S}_1)$).** |

---

## 2.5 Master Research Gap Statement

> **The Research Gap:**  
> Despite intensive recent investigation into prompt injection vulnerabilities, existing academic research exhibits a critical three-fold deficiency that leaves production Retrieval-Augmented Generation (RAG) systems exposed to sophisticated adversaries. 
> 
> First, **the literature overwhelmingly evaluates defensive mechanisms under the *static evaluation assumption***, relying on fixed benchmark corpora such as BIPIA or handcrafted prompt injections. As recent exploratory findings by Zhan et al. (2025) suggest, static benchmarks fail to capture the capabilities of an adaptive adversary who leverages target feedback and automated rewriting engines to mutate payloads specifically around known defensive heuristics. 
> 
> Second, **prior defenses have been developed primarily for single-turn conversational chatbots or passive summarization pipelines**, failing to account for the complex operational dynamics of *autonomous, multi-step Agentic RAG systems*. In an agentic framework operating on the ReAct (Reasoning and Acting) paradigm, retrieved documents do not merely inform an answer; they directly steer intermediate scratchpad thoughts, tool-selection invocations, and multi-turn state trajectories, dramatically amplifying the blast radius of injection payloads.
> 
> Third, **existing RAG filtering proposals either apply arbitrary, uncalibrated similarity thresholds—causing unacceptable False Positive Rates ($\text{FPR}$) on legitimate enterprise knowledge—or lack a rigorous mathematical decomposition of the attack lifecycle**. No prior work has systematically modeled the foundational *stealth-efficacy trade-off* governing retrieval-level attacks: the mathematical tension where payload obfuscation required to bypass retrieval-level filters ($P(\mathcal{S}_1)$) inherently degrades the instructional clarity needed to enforce generative compliance in the underlying model ($P(\mathcal{S}_2 \mid \mathcal{S}_1)$). 
> 
> This thesis bridges this definitive gap by presenting the first comprehensive empirical evaluation of layered defense mechanisms within an autonomous ReAct Agentic RAG architecture under closed-loop adaptive mutation, establishing statistically optimal operational thresholds via Youden's $J$ calibration that preserve zero false positive penalty ($0.00\%$ $\Delta\text{FPR}$) while mechanistically quantifying the exact boundaries of adaptive bypass.

---

## 2.6 Mapping and Integration Guide for Thesis Dissertation

To ensure seamless integration into the final BCS Honours dissertation, the material prepared in this artifact maps directly into the required University of Ruhuna thesis structure:

1. **Chapter 1 (Introduction):**
   - Use the **Research Gap Statement (§2.5)** verbatim in **Section 1.2 (Problem Definition)** to establish why current defenses are inadequate and motivate the six Research Questions.
   - Use **§2.1.1** to ground **Section 1.1 (Background)** on the fundamental instruction-data conflation problem.

2. **Chapter 2 (Related Research):**
   - **§2.1** maps directly to **Section 2.1: Prompt Injection Landscape & Carrier Surfaces**.
   - **§2.2** maps directly to **Section 2.2: Adversarial Robustness & Adaptive Attacks**.
   - **§2.3** maps directly to **Section 2.3: Taxonomy of Defense Mechanisms in RAG**.
   - **§2.4** provides the centerpiece literature comparison table for **Section 2.4: Synthesis and Comparative Analysis**.

3. **Chapter 3 (Methodology):**
   - The two-stage mathematical decomposition from **§2.5** ($P(\text{Breach}) = P(\mathcal{S}_1) \cdot P(\mathcal{S}_2 \mid \mathcal{S}_1)$) establishes the formal analytical foundation for **Section 3.6 (Evaluation Metrics & Protocols)**.
   - The Youden's $J$ statistical calibration references (Youden, 1950) ground **Section 3.5.1 (Defense $D_1$ Parameter Optimization)**.
