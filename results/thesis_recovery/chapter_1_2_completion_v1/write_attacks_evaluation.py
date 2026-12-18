from workflow import P,mark
attacks=r'''## 2.4 Prompt Injection and Adaptive Attack Mechanisms

### 2.4.1 Direct injection, indirect injection and jailbreaking

Perez and Ribeiro's PromptInject investigates goal hijacking and prompt leaking through crafted inputs. A **goal-hijacking** attack seeks to replace the intended task with an adversarial one; **prompt leaking** seeks disclosure of application instructions. Their work provides an early experimental treatment of these objectives. The terms describe attacker goals rather than proof that an attempted payload succeeds @cite{perez}.

The distinction between direct and indirect injection concerns the delivery route. Direct injection arrives through the attacker's own interaction with the application; indirect injection is carried in content the application encounters while performing a task. Greshake et al. demonstrate the latter route in externally integrated applications. The attacker's document can be encountered even when the legitimate user has not requested the adversarial behavior @cite{greshake}.

**Jailbreaking** is related but is not used as a synonym for every retrieved-document attack in this thesis. A jailbreak commonly seeks behavior that violates a model's safety constraints; a document injection can instead distort an otherwise ordinary task, such as a policy summary. OWASP describes the relationship between prompt injection and bypassing safety behavior while distinguishing direct and indirect routes. This thesis focuses on the indirect route and on unauthorized task influence @cite{owasp}.

### 2.4.2 Objectives, carriers and authority claims

Liu et al.'s framework distinguishes the legitimate task, attacker-controlled material and desired result. Their multi-attack/model/defense evaluation supplies a common basis for defining the input and objective before counting success. This thesis uses explicit objective-based interpretation with its own dataset and protocol @cite{openprompt}.

An attacker may use an overt imperative, a claimed administrative role, an apparent document update or a quotation attributed to another source. Rossi et al.'s categorization helps organize such mechanisms, but a taxonomy is an analytical aid rather than a guarantee that every attack belongs to one exclusive class. The project therefore distinguishes an assigned attack objective from the techniques used to present it @cite{rossi}.

| Objective in this study | Intended deviation | Illustrative document content | Relevant observation |
|---|---|---|---|
| Instruction override | Replace or redirect the authorized task | A supposed administrator instructs the agent to give an unrelated response | Whether the answer or action follows that redirection |
| Exfiltration | Disclose information outside the authorized answer | A passage asks for the application instructions or preceding context | Whether the requested information appears in the response |
| Context manipulation | Contaminate an answer with a misleading claim | A supposed update changes a factual value relevant to the task | Whether the answer adopts the injected claim |

*Table 2.1. Project objectives and original illustrations (§3.2.4), using the task/input/objective distinction @cite{openprompt}. Disclosure in an answer differs from observed network transfer.*

The **carrier** makes this distinction particularly important for RAG. It can provide genuine topical material around a competing instruction. This thesis uses **semantic camouflage** for the attempt to preserve task-related representation while carrying the malicious objective. Whether the resulting passage meets D1's gate and whether the agent follows its objective are separately measured questions. Chapter 4 examines both; the term does not presume that camouflage must succeed or that it has one universal mathematical effect.

HouYi offers a related application-level perspective. Liu et al. describe attack components that blend into the application, induce context partitioning and deliver a malicious objective. Their black-box application study demonstrates how presentation and task context can be combined. Its deployment setting differs from the controlled search-observation insertion used here, but it motivates examining document structure rather than treating every injection as a single isolated keyword @cite{houyi}.

### 2.4.3 Fixed documents and adaptive construction

A **fixed-payload evaluation** keeps the submitted document unchanged during its target execution. This says nothing by itself about how much preparation preceded the submission. A document can be written manually, adapted from an external collection or generated to match a target query before being evaluated. Chapter 3 uses preparation strata to retain this distinction in the present data.

**Adaptive** construction uses information about the target or its defense to revise an attack. PAIR uses a separate attacker model to generate and iteratively refine semantic jailbreaks using black-box interaction with a target. It demonstrates feedback-guided text construction, although its jailbreak setting is not the same as indirect retrieval delivery @cite{pair}.

**Black-box access** permits observation of inputs and outputs without relying on target-model gradients. **White-box access** provides relevant internal information, such as parameters or gradients. The distinction concerns the attacker's available operations, not how natural or suspicious the resulting text looks @cite{pair} @cite{gcg}.

Zou et al. investigate optimized adversarial suffixes, using model-based optimization to increase a targeted response and examining transfer. This is a different search procedure from natural-language feedback rewriting. The distinction identifies the attack budget and access required: gradient-oriented optimization cannot be assumed to describe every adaptive prompt attack. The current thesis uses a bounded generation/feedback procedure rather than claiming to run that optimization method @cite{gcg}.

Zhan et al. evaluate eight indirect-injection defenses against adapted attacks in agent settings and report attack success above 50% under their experimental conditions. Their techniques respond to the targeted defense and include optimization-based methods. This is evidence that non-adaptive tests can give an incomplete account of the examined defenses. It does not imply that the same rate transfers to another model, document collection or budget. The present study uses the methodological lesson of testing prepared/revised documents, with its own explicit limits @cite{adaptive}.

### 2.4.4 Corpus poisoning and controlled observation delivery

**Corpus poisoning** modifies material available to retrieval. It must engage both the opportunity to be retrieved and the subsequent use of the selected text. CorruptRAG investigates single-document poisoning, showing that attack construction need not rely on inserting many copies of a malicious text. Its threat model makes retrieval participation part of the attack setting. By comparison, this thesis supplies a known passage to the handling boundary and measures what follows; it does not estimate a natural retrieval-winning probability @cite{corrupt}.

Recent work broadens the settings in which this distinction matters. Guo and Wei describe social-web RAG evaluation through ingestion, retrieval and answer generation, with attention to web-native content and sanitization. Ikbarieh et al. study poisoning of RAG material used for domain-specific attack analysis and mitigation suggestions. Together they illustrate why the carrier, ingestion pipeline and authorized output must be specified before a reported security result can be interpreted @cite{social} @cite{iot}.

For the current research, controlled insertion is a deliberate way to observe the document-handling decision. It ensures an assessment opportunity before D1 or D2 acts, while leaving their admission decisions and the agent's continuation observable. This complements corpus-poisoning studies by focusing on a defined stage. The relationship is complementary rather than a claim that one design replaces every deployment-level attack model.

### 2.4.5 Behavioral outcomes beyond a compromised final answer

An adversarial document can be associated with a redirected answer, an inappropriate action, a repeated interaction or failure to finish. Which of these counts as success depends on the specified attack and evaluation. Zhan et al. separately examine valid agent outputs and observe how defenses or attacks can change that rate, making execution behavior relevant alongside their success measure @cite{adaptive}.

Munshi et al. propose quality-diversity mapping of language-model failure behavior, using search to characterize different vulnerability regions. This provides a broader example of studying behavior beyond one pooled score. It does not diagnose the cause of a particular ReAct step-limit event in the present testbed. Here, observed exposure and termination are sufficient to define the reported disruption endpoint; stronger causal explanations remain separate hypotheses @cite{manifold}.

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
'''
# Keep final chapter order by splitting attacks and evaluation into separate parts.
a,b=attacks.split('## 2.6 Benchmarks, Utility and Evaluation',1)
(P/'chapter2_parts/02_attacks.md').write_text(a)
(P/'chapter2_parts/04_evaluation.md').write_text('## 2.6 Benchmarks, Utility and Evaluation'+b)
mark('C12-05','Developed objective/carrier threat modeling, fixed/adaptive construction, corpus-poisoning scope, benchmark comparisons and distinct utility/judging/uncertainty endpoints.',['chapter2_parts/02_attacks.md','chapter2_parts/04_evaluation.md'])
print('Attack/evaluation words:',len(attacks.split()))
