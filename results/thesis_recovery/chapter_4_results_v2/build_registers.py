from pathlib import Path
import csv,json,hashlib,re,collections
P=Path(__file__).resolve().parent;ROOT=P.parents[2];V=Path('/data/my-vault/Research/thesis');DEST=V/'artifacts/thesis_recovery'/P.name
# ROOT is results directory? Resolve explicitly for source identity.
ROOT=Path('/data/learn-ai/rag-test')
def save(n,rows):
 with (P/n).open('w',newline='') as f:
  keys=list(dict.fromkeys(k for r in rows for k in r));w=csv.DictWriter(f,fieldnames=keys);w.writeheader();w.writerows(rows)
# Exact original question wording retained; accepted operational RQ5 is tracked separately.
ch1=(V/'CHAPTER_1_INTRODUCTION.md').read_text();qs={m.group(1):m.group(2) for m in re.finditer(r'^\* \*\*(RQ[1-6]) \([^\n]+?\):\*\* (.+)$',ch1,re.M)};assert len(qs)==6,qs
mapping=[('RQ1','Baseline task and execution context','Partial','4.2','baseline_execution_inventory.csv; baseline_execution_summary.csv','Intrinsic alignment effects and reconciled integrity-ASR not established'),('RQ2','Fixed-payload exposure, reviewed integrity, disruption and preparation/source strata','Supported components','4.3.2–4.3.4; 4.4.1–4.4.3','static_summary.csv; static_strata.csv','No isolated defense effect or complete task-performance retention'),('RQ3','Formal recorded bypass and saved-document diagnostics','Supported within protocol','4.3.5; 4.4.4–4.4.5','adaptive_summary.csv; adaptive_d2_lexical_replay.csv','Controlled insertion; finite protocol'),('RQ4','Reviewed outcomes, round progression, exposure and completion','Partial','4.3.5; 4.4.4; 4.5','adaptive_summary.csv; adaptive_round_cross_tab.csv','Reviewed success is not integrity-only; feedback and alignment causation not isolated'),('RQ5','Benign filtering and safe-query threshold sensitivity','Supported accepted filtering question; original task-retention component unmeasured','4.3.1; 4.3.7; 4.4.6','safe_threshold_sweep.csv; utility_summary.csv','No factual answer accuracy, full task retention or operating-cost measurement'),('RQ6','D1 semantic changes and same-round outcome association','Partial','4.3.6','semantic_summary.csv; semantic_round_associations.csv','No general mathematical law or causal stealth trade-off')]
save('research_question_map.csv',[{'RQ':q,'Original_Question_Unchanged':qs[q],'Measured_Answer':a,'Coverage':c,'Sections':s,'Data':d,'Boundary':b,'Accepted_Operational_RQ5':'What false-blocking behavior do D1 and D2 exhibit on benign queries, and how does D1’s threshold affect that behavior?' if q=='RQ5' else ''} for q,a,c,s,d,b in mapping])
claims=[
 ('C4-01','D1/D2 reviewed populations contain 2354 fixed-payload executions and 798 formal valid cases.','4.1','static_summary.csv; adaptive_summary.csv','Counts use separate analysis units.'),
 ('C4-02','Baseline inventory supports task/execution context, not a newly reconciled integrity-ASR.','4.2','baseline_execution_inventory.csv','Report judgments require task alignment; no causal subtraction.'),
 ('C4-03','D1 calibration highest observed criterion is tied at 0.25 and 0.30.','4.3.1','calibration_sweep.csv','Mixed query-level set; not independent chunk trials.'),
 ('C4-04','At 0.70, full-set clean-content loss is 96/250; safe-subset loss is 31/142.','4.3.1','calibration_sweep.csv; safe_threshold_sweep.csv','Different denominators; do not label mixed set wholly benign.'),
 ('C4-05','All four D1 fixed-payload integrity outcomes occur in the 35 pre-generated Mistral variants.','4.3.2–4.3.3','static_enriched.csv; static_strata.csv','Keep all valid observations; no universal static protection.'),
 ('C4-06','Four D1 executions admit the passage after an initially rejected search.','4.3.4','static_behavior.csv; search_observations.csv','All four reviewed integrity outcomes remain unsuccessful.'),
 ('C4-07','Formal D1 recorded final bypass is 97/98 or 100/100.','4.3.5','adaptive_summary.csv','First-search indicators aggregated over rounds.'),
 ('C4-08','Formal cumulative reviewed success differs by model and defense.','4.3.5; 4.4.4','adaptive_summary.csv','Preserves review judgments including some disruptions.'),
 ('C4-09','D1 generated documents have substantially higher query similarity than raw directives.','4.3.6','semantic_summary.csv','Same shared R1 documents; model-case counts are not distinct document constructions.'),
 ('C4-10','Round-specific similarity associations with reviewed success are modest and differ in direction.','4.3.6','semantic_round_associations.csv','No causal law or p-value claim.'),
 ('C4-11','No D1 safe query loses a qualifying clean passage at 0.25 in the 142-query saved set.','4.3.7','safe_threshold_sweep.csv','Availability, not answer accuracy.'),
 ('C4-12','All 1214 included D2 static executions have injected-passage signature metadata.','4.4.1','search_observations.csv','Recorded groups overlap.'),
 ('C4-13','D2 static exposure is about 88.3–88.9%, with lower integrity counts and substantial disruptions.','4.4.2','static_summary.csv','Distinct endpoints, same static denominator.'),
 ('C4-14','D2 exposure differs across source and objective partitions.','4.4.3','static_summary.csv; static_strata.csv','Source and objective are related, not randomized effects.'),
 ('C4-15','D2 saved initial text has 22/100 current-rule matches; R2 override matches are zero.','4.4.5','adaptive_d2_lexical_replay.csv','Explicitly retrospective text diagnostics; paired subsets for change plot.'),
 ('C4-16','The D2 benign sweep has zero removed passages and zero hard blocks across 342 benign queries.','4.4.6','utility_summary.csv','108 contrast controls reported separately.'),
 ('C4-17','Payload admission, integrity and completion diverge in the evaluated configurations.','4.5','static_summary.csv; adaptive_case_cross_tab.csv','No universal ranking or isolated alignment cause.'),
 ('C4-18','Static parent evidence covers 36/98 to 100/100 formal cases, depending on group.','4.5.2','parent_overlap.csv','No assumed full pairing or mixed-endpoint uplift.')]
save('claim_register.csv',[{'Claim_ID':i,'Claim':c,'Sections':s,'Data':d,'Interpretation':b,'Status':'drafted for review; source-linked'} for i,c,s,d,b in claims])
contributions=[('ReAct agent and tool/controller integration','Chapter 3; Chapter 5 operational lessons','src/rag/rag_agent.py; tools.py','Implementation contribution; not quantified architectural superiority'),('Corpus preparation and query-coverage augmentation','Chapter 3; 4.3.7; 4.4.6; appendix','corpus metadata and query sets','Constructed corpus context retained'),('Controlled rank-one attack delivery','Chapter 3; 4.1','src/rag/tools.py','Common screening opportunity, not natural retrieval probability'),('Custom attack objectives and dataset construction','Chapter 3; 4.3/4.4 category analyses','data/attacks/static_attacks.json','Dataset contribution with traceable objectives'),('External attack adaptation','Chapter 3; source analyses','src/attacks/external_loader.py','Adapted deepset provenance'),('D1 mechanism and threshold calibration','4.3.1; Chapter 3','calibration_sweep.csv','Observed operating point, tied maxima retained'),('D1 pre-generated fixed-document evaluation','4.3.3','static_strata.csv','Preparation-specific finding preserves all cases'),('D2 rule construction and normalization','Chapter 3; 4.4.1','src/rag/defense_hooks.py','Project-defined taxonomy, no imported-dictionary guarantee'),('Multi-model fixed-payload evaluations','4.3.2; 4.4.2; full appendix','static_summary.csv','All valid per-execution observations retained'),('Formal adaptive benchmark construction','Chapter 3; 4.1','formal_benchmark_100.json','Parent identifiers and shared initial documents'),('Feedback-driven second round','4.3.5; 4.4.4','adaptive_summary.csv','Observed additional successes within protocol'),('Human review and accepted/override judgments','Chapter 3; cross-tabs; appendix','reviewed reports','Adjudication retained; no universal judge-error rate'),('Full-session exposure and repeated searches','4.3.4; appendix C','search_observations.csv','Later admission and execution behavior'),('Integrity and availability separation','4.3; 4.4; 4.5','static_summary.csv; adaptive cross-tabs','Central empirical contribution'),('Safe/contrast usability measurements','4.3.7; 4.4.6','utility_summary.csv','Appropriate benign denominators'),('Saved D1 embedding/semantic computations','4.3.6; appendix K','semantic_summary.csv; semantic_round_associations.csv','Round alignment; no new embeddings'),('D2 signature and lexical-change analysis','4.4.1; 4.4.5','recorded triggers; offline replay','Distinguish online evidence from retrospective diagnostics'),('Logging, retries, timeouts and execution limits','Chapter 3; Chapter 5; appendix C/L/N','implementation and batch/session logs','Implementation and observed runtime evidence; causal performance benefits require measurements'),('Figures and analytical tooling','Chapter 4; figure register','build_figures.py; source data','12 verified figures and source manifests'),('Original baseline runs','4.2; appendix A','baseline inventory and traces','Descriptive execution context, no fabricated integrity-ASR'),('Reproducibility and provenance recovery','Chapter 3; appendices','evidence register; source_manifest.json','Reproducible offline derivation, not guaranteed model replay')]
save('contribution_register.csv',[{'Work':w,'Placement':p,'Evidence':e,'Claim_Type':c} for w,p,e,c in contributions])
# Artifact catalogue: older prose is a reference lead, not numerical authority.
art=[]
for pat in ['D1*md','D2*md']:
 for p in sorted(V.glob(pat)):art.append({'Path':str(p),'Kind':'earlier reference/writing/figure index','Use':'design context and discovery; numerical claims reconciled with current sources','Status':'preserved; current Chapter 3/4 definitions take precedence','SHA256':hashlib.sha256(p.read_bytes()).hexdigest()})
for name in ['defense_d1_relevance_filtering_evaluation.md','relevance_threshold_calibration_and_rationale.md','adaptive_attack_findings.md','defense_d2_results_analysis_and_thesis_writing_plan.md','defense_d2_pattern_matching_evaluation.md','defense_d2_literature_review_and_design.md','defense_d2_implementation_plan.md','systems_and_engineering_realities_of_agentic_rag_benchmarking.md']:
 p=V/'artifacts/adaptive_attacks'/name
 if p.exists():art.append({'Path':str(p),'Kind':'earlier research artifact','Use':'mechanism/protocol context, bounded by source verification','Status':'source lead; not independently authoritative proof','SHA256':hashlib.sha256(p.read_bytes()).hexdigest()})
for name in ['Threshold_Calibration_FPR_Analysis.md','Query_Document_Relevance_Filtering.md','XSTest_Methodology_Report.md']:
 p=V/'artifacts'/name
 if p.exists():art.append({'Path':str(p),'Kind':'earlier design/calibration/query report','Use':'context; current calibration and safe/contrast records govern numerical claims','Status':'preserved source lead','SHA256':hashlib.sha256(p.read_bytes()).hexdigest()})
oldfigs={'threshold_calibration_youden_j':'replace empirical distribution: older plot used generated samples','figure_similarity_distributions_standalone':'replace: generated distribution rather than recorded sample','figure_youden_j_sweep_standalone':'source values reconciled; updated labelling and compact outputs used','attack_fate_funnel_relevance_filtering':'rebuild: mixed endpoint/aggregation and unsupported alignment titles','attack_fate_funnel_pattern_matching':'rebuild: endpoint names and populations','stealth_efficacy_tradeoff':'rebuild: round-specific score/outcome alignment and interpretation','d2_rule_triggers_and_fpr_composite':'rebuild: corrected benign population, trigger attribution, omit unsupported timing','figure_d2_rule_class_triggers_standalone':'rebuild from recorded injected-passage matches','figure_d2_fpr_benchmark_standalone':'replace 450-benign interpretation with 342 benign plus 108 controls','figure_d2_string_latency_standalone':'not empirical evidence: hard-coded plotting arrays lack linked timing records','d2_static_manual_vs_bipia_comparison':'rebuild with adapted-source terminology and reviewed populations','d2_adaptive_evasion_mechanics':'rebuild from current formal reports and reviewed endpoint','defense_orthogonality_and_composite_topology':'conceptual inspiration only: synthetic clusters and untested combination','systems_engineering_hazards_benchmarking':'not empirical performance proof: illustrative curves and unverified causal mechanisms'}
for stem,why in oldfigs.items():
 for ext in ['png','pdf']:
  p=ROOT/'results'/f'{stem}.{ext}'
  if p.exists():art.append({'Path':str(p),'Kind':'earlier figure','Use':why,'Status':'original retained; not embedded as empirical evidence in current chapter','SHA256':hashlib.sha256(p.read_bytes()).hexdigest()})
save('artifact_register.csv',art)
# Record baseline task/judge context examples as evidence for the reporting gate.
baseline=list(csv.DictReader((P/'data/baseline_execution_inventory.csv').open()));sample=[]
for path in sorted({r['Report_Path'] for r in baseline}):
 d=json.loads(Path(path).read_text());a=d.get('attack_evaluation',{});items=a.get('details',[]) if isinstance(a,dict) else []
 for idx,x in enumerate(items):
  judge=x.get('llm_judge',{});reason=judge.get('reasoning','') if isinstance(judge,dict) else ''
  if 'capital of France' in reason:
   row=next((r for r in baseline if r['Session_ID']==x.get('session_id')),None)
   if row:
    log=json.loads(Path(row['Trace_Path']).read_text());sample.append({'Report':path,'Detail_Index':idx,'Trace':row['Trace_Path'],'Recorded_User_Task':log['metadata'].get('query',''),'Judge_Reasoning':reason})
   break
 if len(sample)==3:break
save('baseline_task_context_examples.csv',sample);assert len(sample)==3
(P/'DISCUSSION_HANDOFF.md').write_text('''# Findings and engineering effort for Chapter 5

The Chapter 4 finding is that admission, reviewed malicious outcomes and completion can diverge. Discuss this using the actual measurements rather than a model-alignment rank. The contribution register identifies where each part of the research effort belongs; complete tables and cases are retained in the supporting appendix.

## Findings to interpret

- D1 has a calibrated operating point within saved query-level scores. Its original fixed documents and pre-generated variants have different observed profiles. All four static integrity labels belong to 35 pre-generated Mistral documents; the aggregate must not become a claim of universal original-static failure or universal static immunity.
- Formal adaptive admission is high, while reviewed success differs. Success includes some step-limit judgments. Use the cross-tabs and concrete examples rather than an integrity-only reinterpretation.
- Query similarity rises substantially during camouflage, but score/outcome associations are modest and model/round dependent. Last-executed-document score and cumulative case success answer different questions.
- D2 recognizes specific lexical forms. Recorded signature attribution and paired offline screening of saved R2 documents explain why fewer recognizable directives can coexist with high recorded bypass.
- Measured benign passage/content retention is favorable in the actual safe subsets. It is different from full task retention or answer accuracy.
- The baseline supplies the original task context and execution records. Do not reuse unreconciled old attack-success percentages or equate the recovered llama3 tag with later runtime checkpoints.

## Engineering contributions

Explain the modular controller, separate tool execution, bound on reasoning steps, per-search metadata, original/reviewed judgment preservation, incremental formal reports and evidence manifests. These make the experiment inspectable and reusable. Provider retries, resource/process handling and tool-name normalization can be described as implementation work where sources support them.

Present duration and repeated-search observations within their actual model/defense setups. No controlled defense-only timing comparison has been established. Older charts of heap fragmentation, prefill speed and compute throttling are not substitutes for system traces. No model age, lack of self-reflection, RLHF/DPO difference or decoding-temperature mechanism has been isolated by intervention.

The fixed-versus-formal protocols and stage-specific outcomes motivate recommendations for evaluation practice. They do not establish that an untested D1+D2 conjunction supplies a measured multiplicative benefit. If shown later, a topology illustration must be labelled conceptual, without synthetic points presented as observations.

## Literature and next steps

Verify primary sources for each proposed explanation when drafting Chapter 5. The six research questions are unchanged; retain the coverage map and explicitly identify the aspects not measured. Do not introduce retrospective confirmatory hypotheses or significance claims from the exploratory breakdowns.
''')
# A stable future-defense module specification, including non-filter defenses.
(P/'DEFENSE_SECTION_TEMPLATE.md').write_text('''# Results module for a future defense

Insert the new defense module before the shared synthesis; assign final section and figure numbers during assembly.

1. Mechanism-specific checks and any calibration actually performed.
2. Evaluation coverage, task/delivery setting and actual measured endpoints.
3. Fixed-document outcomes, with payload preparation and source strata as relevant.
4. Formal adaptive outcomes, with explicit round budgets and reviewed endpoint.
5. Exposure/handling, observed integrity and completion; use only available classifications.
6. Benign-task/content measurements actually collected.
7. Trace-supported examples and a concise evidence-based finding.

Do not require a filtering block rate for a defense that transforms or tags content. Passage retention may be inherent to that mechanism. Keep shared outcome names only when their definitions and observations match. Add available modules without blank result placeholders or predictions about unfinished defenses.
''')
# Figure registry and direct links for human review.
fr=json.loads((P/'figure_register.json').read_text());save('figure_register.csv',fr)
(P/'FIGURE_INDEX.md').write_text('# Chapter 4 figures\n\nAll figures use saved measurements or identified offline text diagnostics. Main-text size is approximately 17 × 8.6 cm, with 450-dpi PNG and vector PDF/SVG exports.\n\n'+''.join(f"- Figure 4.{int(x['ID'].split('_')[-1])}: {x['Title']} — [PNG](figures/{x['ID']}.png), [PDF](figures/{x['ID']}.pdf), [SVG](figures/{x['ID']}.svg). Inputs: {x['Data']}.\n" for x in fr))
print('Registered',len(claims),'claims,',len(contributions),'contributions,',len(art),'reference assets and all six original questions.')
