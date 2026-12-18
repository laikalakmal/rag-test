# Literature synthesis and study positioning

Current synthesis from Chapter 2. Prior versions remain preserved in the completion package.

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

The project examines a defined combination of questions in one observable agentic RAG testbed: how semantic and lexical handling decisions interact with fixed and prepared documents, what is recorded after admission, and how iterative execution affects the interpretation of an outcome. Connecting those observations through source-linked execution evidence produces empirical knowledge about the evaluated configurations and a methodological example of how to explain their outcomes.

There are four principal points of focus. First, preparation is distinguished from execution protocol: a fixed document may already be tailored to a query. Second, handling is assessed over the relevant observed interaction scope, including later static searches. Third, integrity and execution completion are separated so that avoiding a compromised final answer is not assumed to mean that the task finished. Fourth, benign-content measurements are interpreted through their actual query and passage units. These are the study's analytical commitments, operationalized in Chapter 3 and examined in Chapter 4.

This positioning also justifies the selected defenses. D1 supplies a continuous, interpretable query-related score and a calibrated operating choice. D2 supplies explicit matches and a transparent normalization/retention policy. Their simplicity makes intermediate decisions accessible for investigation. The thesis evaluates those mechanisms as concrete configurations; it does not infer that they are the strongest available defenses or that a more complex learned or structural mechanism would behave identically.

### 2.7.3 Contribution and extensibility

The completed work contributes an implemented testbed, objective-labelled attack material and an external adaptation, a bounded formal rewriting procedure, and an evidence structure connecting content handling to reviewed outcomes and termination. It adds preparation/source breakdowns, whole-session static exposure, saved semantic measurements and paired lexical diagnostics to the interpretation. The resulting contribution is empirical and methodological: a detailed account of where observable differences occur and what each rate means.

The six research questions in Chapter 1 organize that account. They preserve model/context, fixed-payload behavior, adaptive admission, adaptive outcomes/completion, benign filtering and semantic measurement as separate themes. Chapter 4 answers them using the recorded evaluation conditions. This gives the literature review a concrete role in motivating the design without presenting every literature question as a completed experiment.

The structure remains extensible to future defenses. A mechanism that tags or transforms content can be described through its own handling operation while sharing compatible response and completion endpoints. A later combined design needs its own security/utility evaluation. The review's defense map therefore accommodates future work without predicting results for unfinished mechanisms.

