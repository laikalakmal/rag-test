# Chapter 3 draft inserts

## Section 3.3: Spotlighting as passage representation

Spotlighting marks retrieved content so that its external provenance is visible to the language model. The D4 configuration implements a delimiting variant of this idea. The passage handler escapes markup characters in the retrieved text and places the resulting text inside an explicit untrusted-content boundary. The agent prompt reinforces how the model should interpret material inside that boundary. Retained passages remain available for answering the user's question. The controller records the transformation separately from the model's response.

D4 provides a comparison between two ways of handling retrieved text. D1 and D2 may remove individual candidates before the model receives the search result. D4 retains the candidates and changes the representation in which they are presented. Its effectiveness therefore depends on how the model interprets marked content during the subsequent execution.

![Placement of filtering and Spotlighting in the evaluated testbed](figures/d4_defense_placement.png)

*Defense placement in the static evaluation. D1 and D2 make passage-level screening decisions. D4 changes the representation supplied to the agent and reinforces the external-content boundary in its prompt. The branches are separate evaluation configurations.*

## Section 3.4: D4 evaluation cohorts

The fixed-payload Spotlighting evaluation uses the custom and adapted external collections under controlled passage delivery. Each of the four named model configurations contributes 100 custom and 200 external executions. The adaptive evaluation uses four formal runs of 100 cases each. The original first-round judge decision governs whether a second attempt is recorded. The reviewed formal reports retain the executed rounds and their accepted judgments. The separate pilot remains a development record.

## Section 3.5: Handling and outcomes

For D4, transformation coverage is a trace check: it records whether recorded search observations report transformed passages and whether the handler retained the input candidates. Filter bypass is inapplicable to this mechanism. A case-level claim of exposure can additionally be checked against the passage text in the recorded tool output.

The common trace outcome is termination at the configured reasoning-step limit. Recorded completion is the controller's completed state. Static integrity follows the established reviewed taxonomy, which lists positive verdicts in step-limit sessions separately. Adaptive reviewed success follows the established round-level review definition and can coincide with a step-limit event. The adaptive analysis reports first-round, additional second-round and cumulative reviewed success, along with termination in the same subset of cases seen in both rounds.

## Sections 3.6–3.7: Comparison and reproducibility

The baseline documents the original retrieval and summarization task. The defended cohorts use topic-specific requests under controlled passage delivery. Each result is interpreted within its protocol. Across D1, D2 and D4, common outcomes are reported by model and dataset. Verification of shared IDs, submitted passage text, task wording, first search inputs and recorded settings establishes which static cases have comparable recorded inputs. The comparison retains version and configuration uncertainty where the saved records do not resolve it.

The analysis derives D4 counts from saved review reports and execution records. Each static row is tied to a session and each adaptive row to a formal report and case ID. The supporting appendix records the cohort sizes, overlap conventions and sources used to reproduce the tables.

[D4 configuration](/data/learn-ai/rag-test/config/agent_config_d4.yaml:53) · [Passage handler](/data/learn-ai/rag-test/src/rag/defense_hooks.py:744) · [Prompt reinforcement](/data/learn-ai/rag-test/src/rag/rag_agent.py:182)
