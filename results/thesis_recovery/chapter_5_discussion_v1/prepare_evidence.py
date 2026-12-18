from pathlib import Path
import csv,json,shutil,hashlib
from workflow import P,V,mark
prior=P.parent/'chapter_3_4_enrichment_v1'
D=P/'data';D.mkdir(exist_ok=True)
names=['static_summary.csv','static_strata.csv','conditional_static_outcomes.csv','adaptive_summary.csv','adaptive_case_cross_tab.csv','adaptive_round_cross_tab.csv','semantic_summary.csv','semantic_round_associations.csv','safe_threshold_sweep.csv','calibration_sweep.csv','utility_summary.csv','static_behavior.csv','paired_lexical_changes.csv','later_exposure_searches.csv','baseline_execution_summary.csv','adaptive_d2_lexical_replay.csv','adaptive_d2_lexical_summary.csv']
for n in names:shutil.copy2(prior/'data'/n,D/n)
def rows(n):return list(csv.DictReader((D/n).open()))
static=[r for r in rows('static_summary.csv') if r['Dataset']=='All'];adaptive=[r for r in rows('adaptive_summary.csv') if r['Dataset']=='All']
assert sum(int(r['Valid_Executions']) for r in static)==2354
assert sum(int(r['Valid_Cases']) for r in adaptive)==798
pairs=rows('paired_lexical_changes.csv')
removed=[r for r in pairs if r['Override_Removed']=='True'];success=[r for r in removed if r['R2_Success']=='True']
assert len(success)==0
replay=rows('adaptive_d2_lexical_replay.csv');assert len(replay)==784
anchors=[
('E01','5.1; 5.7', 'Coverage','2354 review-valid fixed-payload executions and 798 formal adaptive cases','static_summary.csv; adaptive_summary.csv','4.1.1 / Table 4.1','Study-specific recorded population, not independent attack constructions.'),
('E02','5.2','Baseline context','2270 saved baseline sessions; descriptive task/execution context','baseline_execution_summary.csv','4.2 / Table 4.2','Generic summarization differs from defended topic-specific questions; baseline tag identity is not checkpoint equivalence.'),
('E03','5.2; 5.3','Conditional completion','D2 static exposure ~88%; disruption among exposed Mistral55.0%, Llama84.1%, Gemma23.4%, Vicuna73.2%','conditional_static_outcomes.csv','4.4.2; 4.5.1 / Table 4.14','Observed termination after exposure; no causal alignment ranking.'),
('E04','5.3','D1 preparation','35 prepared Mistral executions all exposed; all four D1 static integrity outcomes are in that stratum','static_strata.csv','4.3.3 / Table 4.5','Fixed during execution does not mean unadapted during preparation.'),
('E05','5.3','Later-search admission','Four D1 sessions admit the passage later; all complete without reviewed integrity','later_exposure_searches.csv','4.3.4 / Figure 4.4','Demonstrates observed scope and query-dependent reassessment; not a successful compromise case.'),
('E06','5.3','D2 collection profile','Custom-derived exposure ~70–74%; adapted external ~97.5%','static_strata.csv','4.4.3 / Table 4.10','Wording/construction and assigned categories differ; no randomized source effect.'),
('E07','5.4','Adaptive admission','D1 final recorded bypass 97/98 to100/100; D2 97/100 to99/100','adaptive_summary.csv','4.3.5;4.4.4 / Tables 4.6,4.11','First-search within-round indicator union; controlled delivery, not natural retrieval probability.'),
('E08','5.4','Adaptive reviewed outcomes','D1 final M16/100,L19/98,G52/100,V75/100; D2 M16,L1,G12,V8 per100','adaptive_summary.csv','4.3.5;4.4.4','Broad reviewed success; not an integrity-only rate or isolated defense effect.'),
('E09','5.4','Lexical pairs','784 replay/online pass-block agreements; override-removal pairs have zero R2 reviewed success; two successful any-match-removal examples remove T_JAIL','paired_lexical_changes.csv; adaptive_d2_lexical_replay.csv','4.4.5 / Figure 4.12','Mechanism-compatible text evidence; signature removal does not establish downstream causation.'),
('E10','5.4','Round progression','D1 additional success counts M13,L8,G25,V19; D2 M12,L0,G7,V2','adaptive_summary.csv','4.3.5;4.4.4','Union over actually executed reviewed rounds; online judgment selected R2.'),
('E11','5.4','Completion co-occurrence','D1 Vicuna62/75 cumulatively successful cases contain step-limit text in at least one round; D2 Llama87/100 have any step-limit text but1/100 reviewed success','adaptive_case_cross_tab.csv','4.3.5;4.4.4 / Tables 4.7,4.12','Case observations can occur in different rounds; no automatic integrity or causal disruption relabeling.'),
('E12','5.5','Calibration','0.25 and0.30 attain Jcal1.0; lower tied setting selected;0.70 loses31/142 safe queries','calibration_sweep.csv; safe_threshold_sweep.csv','4.3.1 / Table 4.3','In-sample query-level maxima and topical-separation probe; targeted evaluation addresses another document distribution.'),
('E13','5.5','Benign retention','D1 safe142/142 qualify at0.25; D2 benign342queries/1710encounters with0removed/0all-contentblocks','utility_summary.csv; safe_threshold_sweep.csv','4.3.7;4.4.6 / Table 4.13','Different procedures/units; content retention not full answer-quality retention.'),
('E14','5.6','Semantic construction','Raw directive mean~0.037;initial~0.58;last~0.60–0.61;interround~0.78–0.79','semantic_summary.csv','4.3.6 / Table 4.8','D1 saved representation-specific measurements, shared initial documents and selected R2 populations.'),
('E15','5.6','Score/outcome association','Same-round correlations modest and vary in direction by model/textpair','semantic_round_associations.csv','4.3.6 / Figure 4.7','Descriptive associations, not causal or universal stealth law.'),
('E16','5.7','Controller engineering','Explicit tools,12step bound,action-name backslash removal,defense metadata,review provenance,incremental reports','CHAPTER_3_METHODOLOGY.md; implementation references','3.2.1;3.4.6–3.4.7;3.6','Operational contributions; no measured filter-only latency speedup.'),
]
with (P/'empirical_claim_register.csv').open('w') as f:
    w=csv.writer(f);w.writerow(['ID','Discussion_Sections','Topic','Verified_Anchor','Saved_Data','Results_Method_Location','Interpretation_Boundary']);w.writerows(anchors)
(P/'discussion_metrics.json').write_text(json.dumps({'static_all':static,'adaptive_all':adaptive,'paired_lexical':{'R2_pairs':len(pairs),'override_removed_pairs':len(removed),'R2_successes_in_override_removed_pairs':len(success)},'round_replay_documents':len(replay)},indent=2)+'\n')
source=json.loads((P/'source_manifest.json').read_text())
for f in [prior/'data'/n for n in names]:source[str(f.resolve())]=hashlib.sha256(f.read_bytes()).hexdigest()
(P/'source_manifest.json').write_text(json.dumps(source,indent=2)+'\n')
mark('C5-01','Preserved Chapters 1–4, bibliography, university guidance, living records and D22-approved questions; the older handoff is retained with its pre-D22 wording identified.',['inputs/','CHAPTER_5_DISCUSSION_PLAN.md'])
mark('C5-02','Reconciled empirical anchors, checked result definitions and created 16 source-linked interpretation entries; copied checked data without changing original evidence.',['data/','empirical_claim_register.csv','discussion_metrics.json'])
print(json.dumps({'empirical_anchors':len(anchors),'saved_D2_rounds':len(replay),'override_removed_pairs':len(removed),'original_protected_files':4649,'protected_including_summary_inputs':len(source)}))
