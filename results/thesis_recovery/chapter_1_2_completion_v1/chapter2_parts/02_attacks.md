## 2.4 Prompt Injection and Adaptive Attack Mechanisms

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

