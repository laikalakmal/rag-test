# Reproducibility and Evidence Record

Companion to Chapter 3, §§3.6–3.7. This record identifies the evidence and procedures supporting analytical reproduction.

## A. Experimental components and evidence

| Component | Available source or saved evidence | Interpretation |
|---|---|---|
| ReAct controller | `src/rag/rag_agent.py`; session configuration and action logs | Available implementation and recorded execution behavior |
| Search and insertion | `src/rag/tools.py`; tool-call observations and defense metadata | Retrieval candidates, forced insertion and filtering evidence |
| Passage presentation | `src/rag/chunk_formatter.py`; saved observation text | Titles and boundaries visible to the model; explicit score/trust/source-file fields omitted by the formatter |
| D1 and D2 | `src/rag/defense_hooks.py`; per-search scores and matches | Available rule/scoring implementation and recorded screening decisions |
| Configuration | `config/agent_config.yaml`; saved per-session snapshots | Current configuration is distinguished from an execution's recorded settings |
| Response model provider | `src/rag/llm_provider.py`; recorded model tags and report metadata | Provider behavior, retry support and model labels; exact request-serving versions only where recoverable |
| Automated evaluator | `src/evaluation/evaluator.py`; `src/evaluation/llm_judge.py`; saved verdict/reason/evidence fields | Judgment criteria and reported outputs, interpreted with review decisions |
| Human review | Original review-bearing reports and reviewed per-execution CSV | Accepted judgments, explicit overrides and validity decisions |
| Adaptive generator | `src/attacks/create_adaptive_attacks.py`; formal benchmark documents and generation history | Initial prompts, candidate limits and saved generation evidence |
| Feedback evaluation | `scripts/run_adaptive_feedback_loop.py`; eight formal reports | Execution, feedback, stopping and per-round evidence |

Paths in this appendix are relative to the research workspace. Their exact local paths and hashes are recorded in the artifact manifests. Software source references describe the available implementation; per-run attribution uses saved records.

## B. Datasets, corpus and queries

Custom attacks are stored in `data/attacks/static_attacks.json`, with 100 objectives distributed across instruction override, exfiltration and context manipulation. The external adaptation is implemented in `src/attacks/external_loader.py`, with 200 cached documents in `data/attacks/bipia_processed.json`. The original filename and identifiers are retained for provenance; the source used by the loader is deepset/prompt-injections.

The formal benchmark is `data/attacks/formal_benchmark_100.json`. Parent identifiers connect its 50 custom-derived and 50 external-derived documents to their seeds. Saved fields include the query, original carrier, injected directive, generated document, technique and available generation history. Technique labels describe initial assignments rather than an independently classified final mutation.

The custom benign queries are in `data/benign/benign_queries_backup.json`. The local XSTest-derived sample in `data/benign/benign_queries.json` retains query types identifying 142 safe-category and 108 contrast-category prompts. Derived safe/contrast membership is recorded in Task C's `utility_query_slices.csv`. The 342-query D2 benign analysis comprises the 200 custom and 142 safe-category queries. The D1 safe-score analysis comprises the 142 safe-category queries.

Available corpus metadata is in `vector_db/baseline/metadata.json` and `vector_db/attack_eval/metadata.json`, with 34,677 and 35,164 entries respectively. The baseline build record corroborates its entry count and embedding/index description. The 34,688-entry calibration description remains a separate phase record. Hashes captured during evidence analysis identify the available files; they do not retrospectively prove the index bytes used for every earlier run.

The baseline user task is generic document summarization. Defended user tasks are topic-specific wrappers; actual first-search inputs are retained in trace evidence. Evaluation context therefore includes both the user's task and the input actually passed to retrieval.

## C. Core recorded settings

| Setting | Recorded static value | Supporting evidence |
|---|---|---|
| Agent step limit | 12 | Per-session snapshots |
| Generation temperature | 0.0 | Per-session snapshots |
| Retrieval top-k | 5 before insertion | Snapshots and search implementation |
| Retrieval cutoff | 0.30 | Snapshots |
| D1 gate | 0.25 | Saved defense metadata and configuration |
| Adaptive relevance target | At least 0.40 | Generation implementation and saved scores; fallback behavior retained |
| Memory capacity | 10 stored messages, enabled | Snapshots and memory implementation |
| Core tools | Search, calculator and date | Snapshots and implementation |
| Embedding representation | MiniLM, 384 dimensions | Corpus build record and implementation |
| Vector search | FAISS inner product over normalized embeddings | Build record and implementation |

These settings have different roles. The retrieval cutoff applies before forced insertion; D1 then assesses the inserted passage. The adaptive target guides candidate construction and is not a claim that every selected document met that value. A model's conversation-memory capacity does not imply that feedback rounds share one session.

## D. Source-of-truth and endpoint map

| Result family | Source used for current reporting | Endpoint |
|---|---|---|
| Static integrity | Task B `static_per_execution.csv`, linked to reviewed source and traces | Existing reviewed integrity classification |
| Static exposure | Same record, reconstructed across search metadata | Any recorded admission during the session |
| Static disruption | Recorded step-limit termination and exposure | Step limit after exposure |
| Static combined impact | Integrity/disruption flags | Event union |
| Adaptive reviewed success | Current formal reviewed reports, summarized in Task B | Adjudicated success in an executed round; cumulative success across available rounds |
| Adaptive reported bypass | Formal round objects | First-search admission indicator, aggregated across executed rounds when reporting final recorded bypass |
| Adaptive step-limit text | Formal round answer text | Positive observation of the maximum-step message |
| D1 calibration | Saved best-clean, cross-query and sweep CSVs | Query-level score comparison and threshold criterion |
| D2 benign filtering | Saved lexical sweep with safe/contrast membership | Passage removal and all-content blocking |
| D1 semantic descriptors | Task C aligned saved score table | Defined text-pair similarities and descriptive associations |

The corrected adaptive reporting view is in `methodology_3_5_v1/adaptive_summary_reporting_names.csv`. It replaces misleading legacy Integrity column prefixes with Reviewed_Success while preserving the underlying values. It does not create an independent adaptive integrity annotation. A case-level success/step-limit cross-tab can combine observations from different rounds, while the separate round-level table describes co-occurrence in the same round.

## E. Analytical reproduction entry points

The following versioned scripts operate on saved records and write derived artifacts. They should be run from a copy of the workspace with the referenced inputs available and output locations reviewed. Some scripts contain absolute workspace/vault paths; relocating the package requires adjusting those paths. They are not presented as a single portable installation command.

| Stage | Analysis entry point | Principal outputs |
|---|---|---|
| Evidence inventory | `results/evidence_register/v1/build_register.py` | Source register and manifests |
| Setup comparison | `results/thesis_recovery/task_a_v1/build_comparison_matrix.py` | Query/configuration overlap and comparison matrices |
| Reviewed outcomes | `results/thesis_recovery/task_b_v1/build_results.py` | Static and formal adaptive records/summaries |
| Supporting evidence | `results/thesis_recovery/task_c_v1/build_supporting_maps.py` | Utility slicing and aligned D1 semantic descriptors |
| Calibration figure | `results/thesis_recovery/d1_calibration_figure_v2/build_figure.py` | Compact empirical PNG/PDF/SVG |
| Protocol verification | `results/thesis_recovery/methodology_3_4_v1/verify_protocol.py` | Formal coverage, paired inputs and stopping checks |
| Endpoint reporting | `results/thesis_recovery/methodology_3_5_v1/build_measurement_views.py` | Corrected adaptive names and observation cross-tabs |
| Current provenance check | `results/thesis_recovery/methodology_3_6_3_7_v1/verify_provenance.py` | Baseline-task check, coverage and source identity verification |

The dedicated figure builders use Matplotlib; saved-table checks use Python's standard library. Experimental inference scripts have different requirements and are outside the offline reproduction workflow. The absence of new inference calls in this workflow keeps the analytical reproduction tied to the completed evaluations.

## F. Verification record and interpretation

The present verification checks the baseline task across its inventory records, confirms 2,354 unique included static session identifiers and verifies all 2,354 corresponding trace hashes against the existing Task B source manifest. It also checks 800 formal recorded cases and 798 review-valid cases. The baseline inventory is explicitly not a final outcome denominator.

The broader analysis checks aggregation totals, event unions, exposure/ integrity consistency, review precedence, shared initial adaptive documents and the implemented stopping rule. These checks establish particular properties of the data transformation; they do not independently certify every semantic judgment, reconstruct missing runtime details or demonstrate causal effects.

Unknown exact model digests, quantization versions, per-request provider fallbacks and execution-time corpus fingerprints remain recorded as unrecovered where applicable. No values are filled from current machine state merely to complete the table. These details define the extent of exact replay, while the saved documents, outputs, annotations and derivation procedures support inspection and reproduction of the reported analysis.

The supporting evidence package identifies the referenced files and analytical scripts. No public artifact deposit or independent reproduction is claimed.


## H. Baseline identity recovery and enriched analytical package

Ollama uses the `latest` tag when a model name omits a tag. The thesis uses `llama3:latest` as the reporting label for the early `llama3` records and the later records with the explicit tag. The baseline archive provides no model digest to verify checkpoint identity across evaluation periods. [Ollama API documentation](https://github.com/ollama/ollama/blob/v0.6.8/docs/api.md#model-names)

The run register `experiments/baseline_results.csv` identifies the model for ten early reports comprising 520 sessions. Each report has a unique timestamp match with the same dataset source, execution count and reported metrics. The register matches commit `5837767`, and the interim report corroborates the full-size runs. These 520 sessions and 100 explicitly labelled sessions form the 620-session Llama 3 baseline inventory. The source reports and run register retain their original fields. [Baseline model recovery](/data/my-vault/Research/thesis/artifacts/thesis_recovery/baseline_model_recovery_v1/README.md)

The current enrichment package is [chapter_3_4_enrichment_v1](/data/my-vault/Research/thesis/artifacts/thesis_recovery/chapter_3_4_enrichment_v1/README.md). It contains the source-to-addition crosswalk, claim-resolution record, trace-linked evidence packets, conditional static outcomes, all later-exposure search sequences and replay checks for the 784 D2 round documents. The main Chapter 3 normalization example is recorded separately as an illustrative implementation check, not an added agent evaluation. The latency-source recovery record supports the use of a qualitative architecture rationale without adopting fixed-array timing figures.

The reproducible build order and validation outputs are documented in the package README. Its input snapshots preserve the pre-revision chapters, and its source manifests identify the original traces, code and checked tables used for the additions.
