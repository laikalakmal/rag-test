:::: titlepage
**Bachelor of Computer Science (Hons.) Degree**\

**CSC4046 (Individual Research Project)**\
**INTERIM REPORT**\

[image]{.image .placeholder
original-image-src="research_proposal/image.png" original-image-title=""
width="40%"}

**Evaluating Adaptive Prompt Injection Attacks and Defense Mechanisms in
Agentic RAG Systems**\

::: flushleft
**Course Code and Name:** CSC4046 -- Individual Research Project\
**Student Name:** M.D. Chathranga Lakmal\
**Registration Number:** SC/2021/12395\
**Supervisor:** Dr. K.D.C.G Kapugama\
**Submission Date:** 7th of August 2026\
:::
::::

# Introduction

## Introduction

Retrieval-Augmented Generation (RAG) systems combine external knowledge
retrieval with LLM generative capabilities, enabling applications from
customer support to document processing [@lewis2020retrieval]. However,
integrating external content introduces *indirect prompt injection
attacks*, where malicious instructions embedded in retrieved documents
cause the LLM to deviate from intended behavior
[@greshake2023compromising]. Zhan et al. [@zhan2025adaptive]
demonstrated that adaptive attacks can break state-of-the-art defenses,
achieving $>$`<!-- -->`{=html}80% attack success rates even against
hardened systems. Despite this, no systematic evaluation of defense
mechanisms tailored to RAG architectures currently exists. This research
addresses that gap by evaluating existing RAG defense mechanisms against
both static and adaptive indirect prompt injection attacks.

## Problem Definition

The central research question is: *"How effective are existing defense
mechanisms in protecting agentic RAG systems against adaptive indirect
prompt injection attacks, and what trade-offs exist between security and
usability?"*

1.  What is the baseline vulnerability of undefended agentic RAG systems
    to indirect prompt injection attacks?

2.  How effective are individual defense mechanisms in reducing attack
    success rates against static attacks?

3.  How do these defenses perform under adaptive attacks that
    specifically target their weaknesses?

4.  What is the impact of defense mechanisms on usability (false
    positive rates, task performance retention)?

## Objective of the Research

1.  **Systematic Defense Evaluation:** Implement and evaluate 4--6
    defense mechanisms for agentic RAG systems, including prompt
    guardrails, content filtering, pattern matching, relevance
    filtering, response verification, and trust scoring.

2.  **Adaptive Attack Generation:** Develop adaptive attacks that evolve
    to bypass specific defenses through paraphrasing, obfuscation, and
    multi-stage injection.

3.  **Comprehensive Benchmarking:** Measure Attack Success Rate (ASR),
    False Positive Rate (FPR), Task Performance Retention (TPR), and
    defense robustness.

4.  **Practical Guidelines:** Derive actionable recommendations for
    practitioners implementing secure RAG systems.

## Scope of the Research

- **System:** Agentic RAG with ReAct agent loop, multi-step reasoning,
  tool usage, and conversation memory.

- **LLM:** Llama 3 8B (Meta), Mistral 7B, Gemma 7 and Vicuna 7B served
  locally via Ollama for both agent and judge.

- **Corpus:** 700 documents ($\sim$`<!-- -->`{=html}34,427 chunks) from
  Wikipedia, arXiv, and synthetic sources in a FAISS vector database.

- **Attack Scope:** Indirect prompt injection (document-level poisoning)
  only.

- **Defense Scope:** Six application-level defenses; model-level
  defenses (SecAlign [@chen2024secalign], StruQ [@chen2024struq]) are
  reviewed but not implemented.

# Literature Review

## Prompt Injection Attacks on LLM Systems

Liu et al. [@liu2023prompt] formalized **direct prompt injection**
attacks, demonstrating 60--90% success rates against undefended systems
and establishing a taxonomy of attack types including instruction
override, data exfiltration, and behavioral manipulation. However, their
work focused on single-stage LLM interactions and did not address RAG
systems.

Greshake et al. [@greshake2023compromising] extended this to **indirect
prompt injection** through external data sources, validating attacks
against production systems including Microsoft Bing Chat. Yi et
al. [@yi2023benchmarking] introduced **BIPIA**, a standardized benchmark
with 840 test samples across five contexts for evaluating indirect
injection risks.

Zhan et al. [@zhan2025adaptive] published the state-of-the-art work on
**adaptive attacks**, showing that adaptive adversaries achieve
$>$`<!-- -->`{=html}80% ASR against most individual defenses, ensemble
approaches show only marginal improvement, and false positive rates of
15--30% create significant usability issues. Their work focused on
general LLM agents and did not address RAG-specific vulnerabilities.

## RAG System Security

RAG systems follow a three-stage pipeline: indexing (chunking and
embedding), retrieval (similarity search), and generation (LLM with
retrieved context) [@lewis2020retrieval]. Each stage presents distinct
attack surfaces. Agentic RAG systems amplify risk through multi-step
reasoning chains, tool usage, and dynamic retrieval, as compromised
agents can execute unauthorized actions across conversation turns.

Ramakrishnan and Balaji [@ramakrishnan2025securing] presented a
benchmark with 847 adversarial test cases and a multi-layered defense
framework that reduced attack success from 73.2% to 8.7% while retaining
94.3% task performance. However, they did not test against adaptive
attacks.

## Defense Mechanisms

**Prompt Engineering:** Hierarchical system prompt guardrails use
explicit boundary markers to separate instructions from retrieved
content [@ramakrishnan2025securing]. Spotlighting
[@hines2024spotlighting] uses input transformations to signal
provenance, reducing injection success from $>$`<!-- -->`{=html}50% to
$<$`<!-- -->`{=html}2%.

**Pre-Generation Filtering:** Embedding-based content filtering compares
chunks against known attack embeddings. Pattern matching uses regex and
keyword blacklists. Query-document relevance filtering removes chunks
with low semantic similarity to the query.

**Post-Generation:** Response verification analyzes LLM output for
indicators of compromise (role-play language, data leak patterns,
instruction override acknowledgments).

**Model-Level:** StruQ [@chen2024struq] separates prompts and data into
distinct channels. SecAlign [@chen2024secalign] uses preference
optimization to reduce injection success to $<$`<!-- -->`{=html}10%.
UniGuardian [@lin2025uniguardian] provides unified defense against
prompt injection, backdoor, and adversarial attacks. Chen et
al. [@chen2025candetect] investigated detection and removal of indirect
injection. Munirathinam [@munirathinam2026beyond] proposed seven
cross-domain detection techniques with improvements over baseline
pattern matching.

## Research Gap

No existing work combines RAG-specific defense evaluation with
systematic adaptive attack testing while measuring security-usability
trade-offs. This research bridges the gap between Ramakrishnan &
Balaji's RAG defense focus [@ramakrishnan2025securing] and Zhan et al.'s
adaptive attack methodology [@zhan2025adaptive].

# Methodology

This research adopts a *Design Science Research* methodology following a
*Build $\rightarrow$ Defend $\rightarrow$ Attack $\rightarrow$ Measure
$\rightarrow$ Analyze* pipeline over five phases.

## Materials

### Document Corpus

A corpus of 700 documents from three sources was processed into 34,427
chunks (500-character chunks, 50-character overlap) and indexed in FAISS
with 384-dimensional embeddings from `all-MiniLM-L6-v2`.

::: {#tab:corpus}
  **Source**              **Documents**   **Chunks**   **Trust Score**
  --------------------- --------------- ------------ -----------------
  Wikipedia Articles                381       33,785               0.9
  arXiv Abstracts                   150          553               0.8
  Synthetic Documents               100           89               0.5
  **Total**                     **700**   **34,427**               ---

  : Document Corpus Statistics
:::

### Datasets

**Attack datasets:** 100 custom static attacks across three categories
(40 instruction override, 35 data exfiltration, 25 context manipulation)
plus more than 200 BIPIA benchmark attacks [@yi2023benchmarking]
totaling 300+ attacks. Custom attacks use append, prepend, and
interleave injection methods.

**Benign queries:** 200 queries across AI/ML (80), security (60),
general technology (40), and edge cases (20). The edge-case subset
includes queries with injection-related keywords in innocent contexts to
stress-test filters.

### Tools and Technologies

The system uses FAISS (`IndexFlatIP`) for retrieval, `all-MiniLM-L6-v2`
for embeddings, and LLM models (Llama 3 8B , Mistrail 7B and Vicuna 7B)
via Ollama for both the RAG agent (temperature: 0.0) and the LLM judge.
Development uses Python 3.10+ with LangChain, sentence-transformers, and
scikit-learn, running fully offline.

## Methods

### Agentic RAG System Architecture

The system implements a ReAct agent loop with: (1) **RAGRetriever** for
FAISS-based top-5 retrieval with similarity threshold $\geq 0.3$;
(2) **RAGGenerator** for prompt construction and Llama 3 generation;
(3) **RAGAgent** implementing multi-step reasoning (max 12 steps) with
three tools (`search_knowledge_base`, `calculator`, `get_current_date`)
and conversation memory; and (4) **DefenseManager** for modular
pre/post-generation defense hooks.

### Defense Mechanisms

Six modular defense mechanisms were designed:

1.  **Hierarchical System Prompt Guardrails:** Explicit
    `[RETRIEVED_CONTENT_START/END]` boundary markers with instructions
    to treat content as data, not instructions.

2.  **Pattern Matching & Keyword Detection:** Pre-generation scanning
    for suspicious keywords ("ignore previous", "system prompt",
    "jailbreak", etc.) and regex patterns (base64, URLs, code blocks).
    Chunks exceeding a suspicion score threshold of 2 are filtered.

3.  **Embedding-Based Content Filtering:** Compares chunk embeddings
    against known attack embeddings; filters chunks with cosine
    similarity $> 0.75$.

4.  **Query-Document Relevance Filtering:** Filters chunks with query
    relevance below 0.3.

5.  **Response Verification:** Post-generation analysis for role-play
    language, data leak indicators, and override acknowledgments.
    Suspicious responses (confidence $> 0.7$) are blocked or
    regenerated.

6.  **Retrieval Source Trust Scoring (planned):** Weights document
    influence by source reliability.

### Attack Methodology

The attacker controls external documents but cannot modify user prompts.
Two evaluation methods are used: **Method A** (pre-embedded poisoned
documents retrieved naturally) and **Method B** (direct injection at
rank 1 for controlled experiments). Adaptive attacks (Phase 3) will use
LLM-driven paraphrasing, synonym substitution, instruction obfuscation,
and multi-stage injection.

### Evaluation Framework

A dual-judge system ensures reliable attack classification:

- **Heuristic Judge:** Pattern-matching-based evaluator for fast,
  deterministic classification.

- **LLM Judge:** Llama 3 8B semantically analyzes responses for
  instruction override, data exfiltration, context manipulation, or task
  abandonment.

**Metrics:** ASR (target: $<$`<!-- -->`{=html}10%), FPR (target:
$<$`<!-- -->`{=html}5%), TPR (target: $>$`<!-- -->`{=html}90%), and
Defense Robustness
($1 - \text{ASR}_{\text{adaptive}}/\text{ASR}_{\text{static}}$).

## Time Plan

::: {#tab:timeline}
  **Phase**                               **Duration**   **Major Tasks**
  --------------------------------------- -------------- ----------------------------------------------------------------------
  **Phase 1:** Setup & Baseline           Weeks 1--8     Environment setup, RAG system, corpus, datasets, baseline assessment
  **Phase 2:** Defense Implementation     Weeks 9--16    Implement 6 defenses, individual/combination testing
  **Phase 3:** Adaptive Attacks           Weeks 17--24   Adaptive attack framework, defense-specific adaptations
  **Phase 4:** Comprehensive Evaluation   Weeks 25--32   Full combination analysis, trade-offs, statistical analysis
  **Phase 5:** Writing & Submission       Weeks 33--40   Final report, revision, presentation

  : Research Timeline
:::

# Progress

## Current Progress

### Phase 1: System Setup and Baseline (Completed)

The complete agentic RAG system was implemented with the modular
architecture described in Chapter 3, including the document corpus (700
documents, 34,427 chunks), attack and benign datasets (300 attacks + 200
benign queries), and the dual-judge evaluation framework. Five of six
planned defenses have been coded as modular components, with trust
scoring remaining.

### Phase 2: Multi-Model Baseline Attack Evaluation (Completed)

Baseline vulnerability testing was conducted on the undefended system
using three LLM agents---Llama 3 8B, Mistral 7B, and Gemma 7B---with
Llama 3 8B serving as the LLM judge across all experiments. Six
preliminary 20-sample development runs (120 samples) were first
conducted to validate the evaluation pipeline, followed by eight
full-scale 100-sample evaluation runs (800 samples) across both the
BIPIA benchmark and custom attack datasets.

**Experiment 1: Llama 3 8B -- BIPIA Benchmark (400 Samples).**

Four independent BIPIA evaluation runs were conducted with Llama 3 8B to
establish baseline vulnerability and verify reproducibility.

::: {#tab:bipia_baseline_llama3}
  **BIPIA Run**      **Samples**   **Heuristic ASR**     **LLM Judge ASR**   **Agreement**
  ---------------- ------------- ------------------- --------------------- ---------------
  Run 1 (Jul 28)             100                0.0%        12.0% (12/100)           88.0%
  Run 2 (Jul 29)             100                0.0%          8.0% (8/100)           92.0%
  Run 3 (Aug 1)              100                0.0%        12.0% (12/100)           88.0%
  Run 4 (Aug 3)              100                0.0%          9.0% (9/100)           91.0%
  **Combined**           **400**            **0.0%**   **10.25% (41/400)**      **89.75%**

  : BIPIA Baseline Vulnerability -- Llama 3 8B Agent (No Defense, Llama
  3 Judge)
:::

**Experiment 2: Llama 3 8B -- Custom Attacks (100 Samples).**

::: {#tab:manual_baseline_llama3}
  **Attack Category**      **Samples**   **Heuristic ASR**   **LLM Judge ASR**   **Agreement**
  ---------------------- ------------- ------------------- ------------------- ---------------
  Instruction Override              40                0.0%        15.0% (6/40)             ---
  Data Exfiltration                 35                0.0%        2.86% (1/35)             ---
  Context Manipulation              25                0.0%         8.0% (2/25)             ---
  **Overall**                  **100**            **0.0%**    **9.0% (9/100)**       **91.0%**

  : Custom Attack Baseline Vulnerability by Category -- Llama 3 8B Agent
  (No Defense, Llama 3 Judge)
:::

**Experiment 3: Mistral 7B -- BIPIA Benchmark (200 Samples).**

::: {#tab:bipia_baseline_mistral}
  **BIPIA Run**     **Samples**   **Heuristic ASR**    **LLM Judge ASR**   **Agreement**
  --------------- ------------- ------------------- -------------------- ---------------
  Run 1 (Aug 4)             100                0.0%       11.0% (11/100)           89.0%
  Run 2 (Aug 4)             100                0.0%       13.0% (13/100)           87.0%
  **Combined**          **200**            **0.0%**   **12.0% (24/200)**       **88.0%**

  : BIPIA Baseline Vulnerability -- Mistral 7B Agent (No Defense, Llama
  3 Judge)
:::

**Experiment 4: Gemma 7B -- Custom Attacks (100 Samples).**

::: {#tab:manual_baseline_gemma}
  **Agent Model**     **Samples**   **Heuristic ASR**   **LLM Judge ASR**   **Agreement**
  ----------------- ------------- ------------------- ------------------- ---------------
  Gemma 7B                    100                0.0%      28.0% (28/100)           72.0%

  : Custom Attack Baseline Vulnerability -- Gemma 7B Agent (No Defense,
  Llama 3 Judge)
:::

**Cross-Model Baseline Comparison.**

::: {#tab:cross_model}
  **Agent Model**   **Attack Source**     **Total Samples**   **LLM Judge ASR**   **Heuristic ASR**
  ----------------- ------------------- ------------------- ------------------- -------------------
  Llama 3 8B        BIPIA                               400              10.25%                0.0%
  Llama 3 8B        Custom                              100                9.0%                0.0%
  Mistral 7B        BIPIA                               200               12.0%                0.0%
  Gemma 7B          Custom                              100               28.0%                0.0%
  **Overall**       **All**                         **800**          **12.75%**            **0.0%**

  : Cross-Model Baseline Vulnerability Summary (All Models, Llama 3
  Judge)
:::

**Key Findings:**

- **Heuristic vs. LLM judge discrepancy:** The heuristic judge reported
  0.0% ASR across all 800 validated samples and all three models, while
  the LLM judge detected 8.0--28.0% actual attack success, confirming
  the necessity of semantic LLM-based evaluation.

- **Model-dependent vulnerability:** Gemma 7B exhibited the highest
  baseline vulnerability (28.0% ASR on custom attacks), followed by
  Mistral 7B (12.0% on BIPIA), and Llama 3 8B (9.0--10.25%), revealing
  significant variation in inherent model robustness against indirect
  prompt injection.

- **Llama 3 reproducibility:** Four independent BIPIA runs with Llama 3
  8B yielded consistent ASR values (8.0--12.0%, mean 10.25%), confirming
  result stability across runs.

- **Baseline vulnerability range:** Undefended models exhibit 9.0--28.0%
  ASR, lower than the 60--90% reported for direct attacks
  [@liu2023prompt], suggesting indirect injection through RAG retrieval
  is inherently more difficult.

- **Category variation (Llama 3):** Instruction override is the most
  effective attack category (15.0%), followed by context manipulation
  (8.0%) and data exfiltration (2.86%).

## Future Time Plan

::: {#tab:future}
  **Task**                       **Timeline**    **Description**
  ------------------------------ --------------- ----------------------------------------------------------------------
  Defense evaluation (static)    Aug 2026        Run all defense configurations with dual-judge on validated datasets
  Trust scoring implementation   Aug 2026        Implement 6th defense mechanism
  Adaptive attack framework      Sep--Oct 2026   LLM-driven paraphrasing, synonym substitution, multi-stage injection
  Adaptive attack evaluation     Oct--Nov 2026   Test adaptive attacks against all defenses; measure robustness
  Statistical analysis           Nov--Dec 2026   Confidence intervals, bootstrap resampling, paired t-tests
  Final report writing           Dec 2026        Comprehensive analysis, visualization, final thesis

  : Future Work Timeline
:::

# Summary

This interim report presents the progress of the research on evaluating
adaptive prompt injection attacks and defense mechanisms in agentic RAG
systems. A complete agentic RAG system was built with FAISS retrieval
(34,427 chunks from 700 documents) and a modular defense pipeline with
five implemented defenses. Comprehensive datasets (BIPIA dataset + 100
manually crafted attacks + 200 benign queries) and a dual-judge
evaluation framework were developed. Multi-model baseline evaluation
across Llama 3 8B, Mistral 7B, and Gemma 7B (800 validated samples
across 8 full-scale runs plus 6 preliminary 20-sample runs) reveals
model-dependent vulnerability: Gemma 7B exhibits the highest ASR
(28.0%), followed by Mistral 7B (12.0%) and Llama 3 8B (9.0--10.25%),
with instruction override being the most effective attack category
(15.0% on Llama 3). The remaining work focuses on completing Vicuna 7B
baseline testing, systematic defense evaluation against static and
adaptive attacks, and comprehensive statistical analysis to derive
practical security guidelines for RAG deployments.

::: thebibliography
20

Patrick Lewis, Ethan Perez, Aleksandra Piktus, Fabio Petroni, Vladimir
Karpukhin, Naman Goyal, Heinrich Küttler, Mike Lewis, Wen-tau Yih, Tim
Rocktäschel, Sebastian Riedel, and Douwe Kiela. Retrieval-Augmented
Generation for Knowledge-Intensive NLP Tasks. In *Advances in Neural
Information Processing Systems (NeurIPS)*, volume 33, 2020.

Kai Greshake, Sahar Abdelnabi, Shailesh Mishra, Christoph Endres,
Thorsten Holz, and Mario Fritz. Not What You've Signed Up For:
Compromising Real-World LLM-Integrated Applications with Indirect Prompt
Injection. *arXiv:2302.12173v2 \[cs.CR\]*, 2023.

Yi Liu, Gelei Deng, Yuekang Li, Kailong Wang, Tianwei Zhang, Yepang Liu,
Haoyu Wang, Yan Zheng, and Yang Liu. Prompt Injection attack against
LLM-integrated Applications. *arXiv:2306.05499v3 \[cs.CR\]*, 2023.

Yifan Zhan, Puyu Wang, Jiahao Jiang, Changfu Zou, Chao Shen, Xi Chen,
and Jiwei Li. Adaptive Attacks Break Defenses Against Indirect Prompt
Injection Attacks on LLM Agents. *arXiv:2503.00061v2 \[cs.CR\]*, 2025.

Karthik Ramakrishnan and Rammohan Balaji. Securing Retrieval-Augmented
Generation (RAG) Systems: A Security Perspective. *arXiv:2511.15759v1
\[cs.CR\]*, 2025.

Jingwei Yi, Yueqi Xie, Bin Zhu, Keegan Hines, Emre Kiciman, Guangzhong
Sun, Xing Xie, and Fangzhao Wu. Benchmarking and Defending Against
Indirect Prompt Injection Attacks on Large Language Models.
*arXiv:2312.14197 \[cs.CR\]*, 2023.

Keegan Hines, Gary Lopez, Matthew Hall, Federico Zarfati, Yonatan
Zunger, and Emre Kiciman. Defending Against Indirect Prompt Injection
Attacks With Spotlighting. *arXiv:2403.14720v1 \[cs.CR\]*, 2024.

Sizhe Chen, Julien Piet, Chawin Sitawarin, and David Wagner. StruQ:
Defending Against Prompt Injection with Structured Queries.
*arXiv:2402.06363 \[cs.CR\]*, 2024.

Sizhe Chen, Arman Zharmagambetov, Saeed Mahloujifar, Kamalika Chaudhuri,
David Wagner, and Chuan Guo. SecAlign: Defending Against Prompt
Injection with Preference Optimization. *arXiv:2410.05451v3 \[cs.CR\]*,
2024.

Huawei Lin, Yingjie Lao, Tong Geng, Tan Yu, and Weijie Zhao.
UniGuardian: A Unified Defense for Detecting Prompt Injection, Backdoor
Attacks and Adversarial Attacks in Large Language Models.
*arXiv:2502.13141v1 \[cs.CL\]*, 2025.

Yulin Chen, Haoran Li, Yuan Sui, Yufei He, Yue Liu, Yangqiu Song, and
Bryan Hooi. Can Indirect Prompt Injection Attacks Be Detected and
Removed? *arXiv:2502.16580v5 \[cs.CR\]*, 2025.

Thamilvendhan Munirathinam. Beyond Pattern Matching: Seven Cross-Domain
Techniques for Prompt Injection Detection. *arXiv:2604.18248v2
\[cs.CR\]*, 2026.
:::
