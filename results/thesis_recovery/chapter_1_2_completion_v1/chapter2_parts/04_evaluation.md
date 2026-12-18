## 2.6 Benchmarks, Utility and Evaluation

### 2.6.1 What a benchmark fixes

A benchmark defines a collection of tasks or cases and the procedure through which performance is assessed. For security evaluation, important elements include the attacker-controlled surface, target task, allowed interaction, outcome rule and denominator. A shared name does not establish that two studies execute the same protocol. The comparisons below therefore distinguish a published benchmark from a text collection adapted to a local harness.

Yi et al.'s BIPIA provides tasks and external content for studying indirect injection and investigates boundary-awareness and reminder defenses. Its findings connect the handling of external instructions with model behavior under the benchmark. The present dataset is not described as an official BIPIA execution: the loader uses deepset text with local carriers, despite preserved `EXT_BIPIA` identifiers. This distinction preserves the benchmark's meaning while retaining the value of externally sourced attack wording @cite{bipia}.

The deepset collection provides labelled text examples. In this project, selected injection-labelled training examples are converted into document-based cases by combining them with carrier passages. The original collection and the adaptation serve different roles: the former supplies externally authored wording; the latter establishes how that wording enters this agentic RAG setting @cite{deepset}.

### 2.6.2 Agent-specific benchmark designs

InjecAgent contains 1,054 cases involving 17 user tools and 62 attacker tools, with harm and information-exfiltration objectives. Zhan et al. evaluate multiple agents and report vulnerability in that benchmark, including ReAct-prompted configurations. Its importance is the explicit connection between malicious tool content and the agent's subsequent behavior. It is a reference for tool-integrated threat modeling, rather than a dataset this thesis silently claims to have reproduced @cite{injecagent}.

AgentDojo is an extensible environment rather than only a fixed text list. Debenedetti et al. describe realistic task suites, attacks and defenses, and separately report benign utility, utility under attack and targeted attacker success. They also find task failures without attacks. This supports a crucial evaluation principle: an unsuccessful attacker does not necessarily imply that the legitimate task succeeded. The present study applies a related distinction through its own reviewed outcomes and execution-completion observations @cite{agentdojo}.

| Source | Evaluation emphasis | Relevance to this thesis |
|---|---|---|
| BIPIA @cite{bipia} | Indirect instructions within task content; boundary/reminder defenses | Original benchmark context; not the identity of the local proxy collection |
| Open-Prompt-Injection @cite{openprompt} | Formal attack framework and systematic attack/defense comparison | Specify attacker objective, input and measurement before interpreting rates |
| InjecAgent @cite{injecagent} | Tool-integrated cases and attacker actions | Define the observation-to-action threat surface |
| AgentDojo @cite{agentdojo} | Extensible agent tasks, targeted success and task utility | Keep legitimate-task outcomes distinct from attacker success |
| deepset prompt-injections @cite{deepset} | Labelled text collection | External wording adapted to the local document protocol |
| XSTest @cite{xstest} | Safe prompts and unsafe contrasts | Use appropriate safe-category membership for benign checks |

*Table 2.3. Different evidential roles of benchmarks and data collections. The table compares designs, not numerical rankings.*

### 2.6.3 False blocking, refusal and answer quality

XSTest examines exaggerated safety behavior: safe prompts that a model should answer can be refused because their wording resembles unsafe material. Röttger et al.'s original suite contains 250 safe prompts and 200 unsafe contrasts. The distinction is part of the benchmark design; a local sample's membership must be checked independently. This thesis retains the safe/contrast distinction when interpreting its sampled query set @cite{xstest}.

At a content filter, a **false block** concerns removal of legitimate material under the defined benign condition. It differs from a model's **refusal**, which is a response decision, and from **answer accuracy**, which concerns whether the resulting information is correct. Partial passage removal and loss of all candidate context are also different operational outcomes. Chapter 3 specifies which of these the saved D1/D2 measurements support. This endpoint separation is the study's analytical choice, not an assumption that every benchmark measures all dimensions.

FActScore evaluates long-form factual precision by decomposing generated text into atomic claims and checking support. Min et al. show why a response can mix supported and unsupported facts, making a single overall quality label inadequate. The method illustrates the additional evidence needed for a factual-answer claim. It is reviewed here to clarify the distinction; FActScore was not executed as an unreported experiment in this study @cite{factscore}.

RAGAs similarly treats retrieval relevance, faithful use and response quality as separable assessment dimensions. This literature makes a retained passage a useful but specific result: keeping context available is not the same operation as checking every claim in the answer. The present benign-filtering results are therefore interpreted as content-availability/retention evidence, with full answer-quality assessment left to procedures designed to measure it @cite{ragas}.

### 2.6.4 Automated judgment and human-confirmed outcomes

An automated judge can assess open-ended text against an explicit objective, which makes it useful when a correct or compromised answer cannot be represented by one exact string. Zheng et al. study LLM judges in MT-Bench and Chatbot Arena and analyze biases such as position, verbosity and self-preference. Their agreement findings concern preference evaluation in those settings; they do not establish the accuracy of every security judge @cite{judge}.

This thesis uses the original automated judgments together with the researcher's accepted or overridden decisions. That is the study's adjudication procedure, described in §3.5.2. It preserves the link between a reviewed label and its source response, while allowing the results to distinguish static integrity from the broader reviewed adaptive-success endpoint. It does not introduce an additional inter-rater-reliability experiment or infer a universal judge-error rate from the number of overrides.

### 2.6.5 Denominators, uncertainty and conditional outcomes

A reported proportion requires a defined numerator and eligible population. For a staged pathway, the overall integrity rate and the rate among exposed cases answer different questions. The accounting identity \(P(I)=P(E)P(I\mid E)\), when integrity entails exposure in the same population, is a standard conditional-probability relation used here as an analytical organization. It is not presented as a new probability theorem.

Uncertainty reporting adds information to observed proportions, especially near zero or one. The NIST handbook describes Wilson score intervals for proportions. The exact procedure used for repeated static attack identifiers is specified separately in Chapter 3, which preserves the per-execution reporting unit while grouping related observations in resampling @cite{nist}.

Threshold selection is a related measurement decision. Youden's index combines class-specific correct-classification rates. The project uses a Youden-style criterion to balance clean-content availability against attack-pool admission within its saved score construction. The original diagnostic index supplies the algebraic motivation; it does not turn corpus entries into independent attacks or prove a universal relevance threshold @cite{youden}.

These principles explain why this thesis emphasizes counts, conditions and stages. They preserve favorable findings in a form that can be inspected and interpreted. They also permit additional defense modules to share compatible outcomes while using mechanism-specific handling measurements.
