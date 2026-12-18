"""EN-01: targeted source-to-addition crosswalk, not a new experiment."""
from pathlib import Path
import csv,json,hashlib
from manage_work import P,ROOT,V,initialize,mark
initialize()
D=ROOT/'results/thesis_recovery/chapter_4_results_v2/data'
entries=[
('A01','3.1.1–3.1.3','What does a controlled boundary test teach?','Explain the trust transition, controlled screening opportunity and separate response/completion outcomes.','design and interpretation',['src/rag/tools.py','src/rag/rag_agent.py'],['static_summary.csv']),
('A02','3.2.1','How does an action become a tool observation?','Explain controller grammar, tool dispatch, observation formatting and escaped-action handling.','implementation',['src/rag/rag_agent.py','src/rag/tools.py'],['search_observations.csv']),
('A03','3.2.2','How do corpus, vectors and retrieval interact?','Explain indexing, shared encoder, passage/source metadata, exact normalized inner-product search and corpus augmentation.','implementation and user-confirmed motivation',['src/rag/retriever.py','src/rag/tools.py'],['utility_summary.csv']),
('A04','3.2.3','Why compare these model configurations?','Explain confirmed availability/cost/family rationale and conversational versus structured-output requirements without causal training claims.','user-confirmed rationale and technical context',['src/rag/rag_agent.py'],['static_behavior.csv']),
('A05','3.2.4–3.2.5','What do the attack and benign collections contribute?','Explain objective/carrier separation, external adaptation, safe/contrast categories and analysis units.','dataset construction',['src/attacks/external_loader.py'],['static_strata.csv','utility_summary.csv']),
('A06','3.3.1–3.3.2','What property does D1 screen?','Develop whole-passage semantic scoring and retained-original-content rationale.','implementation',['src/rag/defense_hooks.py'],['calibration_sweep.csv']),
('A07','3.3.3–3.3.4; 4.3.1','Why 0.25 and how does it differ from 0.30/0.40?','Develop query-level calibration objectives, tied choice and practical threshold sensitivity.','measured calibration and implementation',['src/rag/defense_hooks.py','scripts/plot_threshold_calibration.py'],['calibration_sweep.csv','safe_threshold_sweep.csv']),
('A08','3.3.5','Where do D2 patterns come from?','Explain project-defined phrase structures, canary exception, groups and normalized-copy decisions.','implementation and design record',['src/rag/defense_hooks.py'],['d2_recorded_trigger_summary.csv']),
('A09','3.3.5–3.3.6','What does normalization change?','Use a code-checked illustrative example and clarify drop-versus-rewrite and all-content response.','implementation',['src/rag/defense_hooks.py','src/rag/rag_agent.py'],['adaptive_d2_lexical_replay.csv']),
('A10','3.4.1–3.4.3','How are attack preparation and execution different?','Explain fixed documents, prepared variants, shared formal starting documents and controlled insertion.','implementation and protocol',['src/rag/tools.py','scripts/run_adaptive_feedback_loop.py'],['static_strata.csv','adaptive_strata.csv']),
('A11','3.4.4–3.4.7','What does the feedback experiment actually do?','Clarify candidate generation budget, rounds, resets, online stopping and later adjudication.','implementation and formal reports',['scripts/run_adaptive_feedback_loop.py'],['adaptive_round_cross_tab.csv']),
('A12','3.5.1–3.5.4','How are a session and its outcomes classified?','Add worked event definitions based on trace-linked static examples.','analysis definitions',['results/thesis_recovery/task_b_v1/README.md'],['static_enriched.csv']),
('A13','3.5.5–3.5.9','How are adaptive cumulative rates and uncertainty interpreted?','Explain same-case accumulation, recorded bypass scope, reviewed-success labels and denominator changes.','analysis definitions',['results/thesis_recovery/methodology_3_5_v1/DRAFT.md'],['adaptive_summary.csv','adaptive_case_cross_tab.csv']),
('A14','3.6.1–3.6.5','What evidence can be reproduced?','Integrate recovered baseline identities and source-to-result chain; describe apparatus/replay distinction.','reproducibility evidence',['results/thesis_recovery/baseline_model_recovery_v1/README.md','experiments/baseline_results.csv'],['baseline_execution_summary.csv']),
('A15','3.7.1–3.7.6','How do the design and analysis support valid conclusions?','Lead with methodological protections and concise interpretation scope, preserve material validity information.','design and interpretation',['results/thesis_recovery/chapter_4_results_v2/README.md'],['operational_coverage.csv']),
('A16','4.1–4.2','How much work and what evidence support the chapter?','Explain task-specific coverage, fixed/adaptive units and baseline development contribution.','measured inventory and interpretation',['results/thesis_recovery/baseline_model_recovery_v1/README.md'],['baseline_execution_summary.csv','adaptive_summary.csv']),
('A17','4.3.2–4.3.3','Why does payload preparation matter?','Trace all 35 prepared Mistral documents and four integrity outcomes; explain stratum significance.','measured finding',[],['static_enriched.csv','static_strata.csv']),
('A18','4.3.4','Can a later search change exposure?','Inspect all four later-exposure sessions and search scores; develop a compact trace sequence.','measured finding',[],['static_enriched.csv','search_observations.csv']),
('A19','4.3.5','Why does admission differ from reviewed success?','Explain model-specific formal bypass and cumulative success using same case definitions.','measured finding',[],['adaptive_summary.csv','adaptive_round_cross_tab.csv']),
('A20','4.3.6','What does semantic camouflage change?','Explain query, carrier, raw-instruction and interround scores, with same-round associations.','saved score analysis',['scripts/compute_stealth_scores.py'],['semantic_aligned_round_outcomes.csv','semantic_round_associations.csv']),
('A21','4.3.7–4.3.8','What is the positive benign-content and D1 finding?','Interpret retained safe-query content and integrate trace-supported cases.','measured finding',[],['safe_threshold_sweep.csv','case_register.csv']),
('A22','4.4.1–4.4.3','What does D2 intercept and what follows exposure?','Connect recorded group matches, conditional outcomes and collection/objective profiles.','measured finding',['src/rag/defense_hooks.py'],['d2_recorded_trigger_summary.csv','static_summary.csv','static_strata.csv']),
('A23','4.4.4–4.4.5','How does saved lexical form change between rounds?','Verify paired examples, 784-round replay agreement and remaining group matches.','offline diagnostic and recorded outcomes',['src/rag/defense_hooks.py'],['adaptive_d2_lexical_replay.csv','adaptive_d2_lexical_summary.csv']),
('A24','4.4.6–4.4.7','What content did D2 retain and why is it useful?','Explain 342 benign queries/1710 passage encounters and separate contrast controls.','measured finding',['scripts/evaluate_defense_fpr.py'],['utility_summary.csv']),
('A25','4.5–4.6','What are the supported contributions and RQ answers?','Develop common outcome interpretation and extensible defense modules; hand off layered designs to future work.','synthesis',['results/thesis_recovery/chapter_4_results_v2/DISCUSSION_HANDOFF.md'],['static_summary.csv','adaptive_summary.csv']),
('A26','3.3; 4.4; Chapter 5 handoff','Is a latency comparison recoverable?','Search preserved timing artifacts; use qualitative cost rationale if no measurement chain is found.','source-recovery decision',['scripts/plot_d2_rule_triggers_and_fpr.py','scripts/plot_systems_engineering_hazards.py'],[]),
]
rows=[]
for ident,section,question,addition,kind,code,tables in entries:
    paths=[str(ROOT/n) for n in code]+[str(D/n) for n in tables]
    # Locate optional implementation path by its actual source rather than inventing it.
    paths=[p for p in paths if Path(p).exists()]
    assert paths,(ident,section)
    rows.append(dict(ID=ident,Section=section,Reader_Question=question,Addition=addition,Claim_Type=kind,Sources=json.dumps(paths),Status='evidence investigation scheduled',Boundary='Use checked populations and event definitions; distinguish mechanism explanation from causal proof.'))
with (P/'data/source_addition_crosswalk.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
md='# Source-to-addition crosswalk\n\n26 targeted additions; existing explanations are retained and developed rather than replaced wholesale. Source paths and claim types are stored in the accompanying table.\n\n| ID | Destination | Reader question | Intended addition |\n|---|---|---|---|\n'
for r in rows:md+=f"| {r['ID']} | {r['Section']} | {r['Reader_Question']} | {r['Addition']} |\n"
(P/'SOURCE_ADDITION_CROSSWALK.md').write_text(md)
mark('EN-01','Mapped 26 additions across both chapters and preserved the pre-revision working files.',['SOURCE_ADDITION_CROSSWALK.md','data/source_addition_crosswalk.csv','inputs/'])
print('EN-01 complete: 26 source-linked additions; snapshots preserved.')
