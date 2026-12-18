# Chapters 1–2 and research-question review

## Chapter 1 scope and contribution insert

The study evaluates three document-handling defenses in an agentic retrieval-augmented generation testbed. D1 screens passages by query relevance, D2 screens for normalized text patterns, and D4 Spotlighting marks passages as external data while retaining them for the agent. These configurations let the study examine two ways of handling retrieved material: changing which passages the model receives and changing how it receives them. The analysis records the handling decision, the reviewed response outcome and execution termination.

The defended evidence covers 3,554 static executions and 1,198 formal adaptive cases across the three defenses. The D4 increment contributes 1,200 static executions and 400 formal adaptive cases from four model configurations. The original baseline documents execution under the earlier summarization protocol. The main cross-defense comparisons use common outcome definitions and describe the recorded configurations.

Add the following contribution to the Chapter 1 contribution table:

| Contribution | Completed work | Academic value |
|---|---|---|
| Evaluation of representation-based handling | Static and adaptive use of Spotlighting with logged passage transformation, reviewed outcomes and execution states | Extends the analysis to a defense that keeps retrieved passages available. It shows why an evaluation needs both a handling measure suited to the mechanism and common downstream outcomes. |

## Chapter 2 related research insert

*Extend §2.5.4 after the account of delimiting, datamarking and encoding.*

The D4 configuration examined in this study follows the delimiting idea described by Hines et al. (2024). It uses explicit passage boundaries and accompanying instructions that identify enclosed material as external data. This design gives the model further information about the origin and intended role of retrieved text. In a tool-using agent, marked text can affect later actions as well as the final response. The evaluation therefore records controller termination and reviewed outcomes in addition to verifying passage handling. Chapter 3 describes the local implementation and Chapter 4 reports the findings.

Update the Spotlighting row in the defense comparison table to record that the delimiting variant is evaluated as D4, with transformation coverage and reviewed execution outcomes. The original paper remains the source for the broader family of Spotlighting approaches. [Existing thesis reference entry](/data/my-vault/Research/thesis/MASTER_BIBLIOGRAPHY.md:29)

## Research-question decision for review

**Option A, recommended: include D4 in the central inquiry and make two targeted question edits.**

| Item | Proposed wording |
|---|---|
| Central inquiry | How do relevance filtering, normalized pattern matching and Spotlighting handle retrieved material under fixed-payload and bounded adaptive indirect prompt injection in an agentic RAG testbed, and what do the recorded handling, reviewed outcomes, execution completion and benign filtering measurements reveal? |
| RQ2 | How do D1, D2 and D4 handle fixed-payload attack documents, and what reviewed integrity and step-limit outcomes are recorded under each configuration? |
| RQ4 | How do reviewed attack outcomes progress across the bounded two-round procedure, and how do they relate to recorded passage handling and step-limit observations? |

RQ1 can use D4's configuration-level completion profiles. RQ3 remains about admission for D1/D2, RQ5 about benign filtering for D1/D2 and RQ6 about D1 semantic measurements. The RQ4 answer identifies which handling observations are available for each defense and uses D4 trace transformation coverage only where it was verified.

**Option B: retain the approved wording and add D4 as a documented extension.** Use the proposed Chapter 1 scope insert to describe the extension. In the evidence map, link D4 to the model-specific and round-level outcome analysis and address its representation mechanism in the standalone Chapter 4 section. Keep the existing thesis questions as written.
