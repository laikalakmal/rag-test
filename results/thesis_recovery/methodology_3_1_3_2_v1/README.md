# Methodology Sections 3.1–3.2 — review draft v1

Status: ready for review; not yet integrated into the chapter. Date: 13 November 2026.

[DRAFT.md](DRAFT.md) contains the proposed opening sections under the revised chapter outline. The existing chapter remains preserved because its old section structure differs from the proposed structure. Approval of this draft does not imply that later unrevised sections are validated.

## Meaningful revisions

- Establishes the D1/D2 scope, controlled delivery boundary and descriptive role of the historical baseline.
- Separates exposure, instruction following and termination; reserves exact outcome conventions for §3.5.
- Replaces top-k 4 and the ambiguous memory window with recorded top-k 5 and 10 stored message turns. Explains the extra inserted passage.
- Replaces unsupported source-document composition with identifiable corpus snapshots; does not equate present metadata with every historical experiment.
- Attributes external attacks to the implemented deepset adaptation and distinguishes collection size from execution count.
- Separates safe and contrast XSTest subsets, and identifies the different D1/D2 utility evidence.
- Removes claims that prompt instructions guarantee safe behavior, that stored reasoning reveals internal computation, or that available evaluations demonstrate persistent cross-conversation attacks.

## Evidence map

| Draft content | Evidence |
|---|---|
| Scope, populations, comparisons | Living plan D01–D13; Task A comparison report; Task B reviewed tables |
| Two-stage interpretation | Living plan framework; Task B exposure reconstruction and adaptive measurement boundaries |
| Tool sequence and memory | src/rag/tools.py; src/rag/memory.py; recorded settings summarized in Task A |
| Corpus entries | vector_db/baseline/metadata.json; vector_db/attack_eval/metadata.json; historical calibration description in Task C |
| Model tags | Task B adaptive_formal_summary.csv |
| Attack composition and adaptation | data/attacks/static_attacks.json; formal_benchmark_100.json; bipia_processed.json; src/attacks/external_loader.py |
| Utility populations | Task C utility_slice_summary.csv and README.md |

External links in the draft were checked against the ReAct paper, deepset dataset page and official XSTest repository. They are working source links; final APA bibliography integration remains part of the citation pass. No new empirical results were obtained from those pages.

## Integration and next step

Review §§3.1–3.2, then draft §3.3: Defense D1 and its calibration, followed by Defense D2. Maintain the separate roles of retrieval threshold 0.30, defense threshold 0.25 and adaptive target ≥0.40. Complete the revised chapter before replacing the old structure; numbered table references remain provisional.

The source manifest records local evidence hashes. This task did not modify experimental inputs or the original chapter. No evaluation was rerun.
