"""EN-02 bounded evidence recovery; no timing experiment or model call."""
from pathlib import Path
import ast,csv,json,re,subprocess
from manage_work import P,ROOT,V,mark
paths=[]
for base in ['scripts','src','experiments','results/relevance_analysis','notebooks']:
    directory=ROOT/base
    if directory.exists():
        paths += [p for p in directory.rglob('*') if p.is_file() and p.suffix in {'.py','.json','.csv','.ipynb','.txt','.log'}]
name_candidates=[str(p) for base in [ROOT/'results',ROOT/'logs',ROOT/'experiments'] if base.exists() for p in base.rglob('*') if p.is_file() and re.search(r'latenc|timing|profil',p.name,re.I)]
instrumentation=[]
for p in paths:
    if p.suffix in {'.py','.ipynb'}:
        hits=[(i,l.strip()[:200]) for i,l in enumerate(p.read_text(errors='replace').splitlines(),1) if re.search(r'perf_counter|timeit|d2_latency|d1_latency',l)]
        if hits:instrumentation.append({'path':str(p),'lines':hits})
git=subprocess.run(['git','log','--all','--format=%h %ad %s','--date=short','--','scripts/plot_d2_rule_triggers_and_fpr.py'],cwd=ROOT,capture_output=True,text=True,check=True)
findings={'scope':'named source/result/log paths and relevant plotting-script git history; bounded recovery, not proof of global absence','files_in_source_scan':len(paths),'timing_named_candidates':name_candidates,'instrumentation_or_fixed_series':instrumentation,'d2_plot_git_history':git.stdout.strip(),'decision':'No recoverable isolated D1/D2 timing series with measurement protocol found. Use qualitative implementation-cost rationale; do not adopt fixed-array latency charts.'}
(P/'data/timing_recovery.json').write_text(json.dumps(findings,indent=2)+'\n')
items=[
('K1','Empirical calibration','Use existing empirical scores/ECDF and sweep. Retain both maxima and lower-tied selection.','The legacy density generator simulates scores; the checked figure uses saved observations.'),
('K2','Cost and latency','Explain local explicit rules and absence of an added generative-model judgment. No numerical speedup.','Named-file, instrumentation and git recovery did not locate a traceable filter-only timing benchmark; full-session durations measure a different endpoint.'),
('K3','Benign filtering','State favorable observed retention for 142 D1 safe queries and 342 D2 benign queries; distinguish 1710 D2 passage encounters and 108 controls.','Saved score/sweep procedures support content availability and passage retention, not complete factual-answer quality.'),
('K4','Models and loops','Explain model diversity, controller grammar and observed formatting/repeated-search behavior; distinguish mechanism hypotheses from isolated causes.','Controller source sanitizes action names. Exposed and unexposed step-limit records support observed-completion analysis without a causal alignment ranking.'),
('K5','Future layered designs','Include broader conceptual layered-defense discussion in Chapter 5/future work; D1+D2 is one example. Keep additional-defense modules mechanism-appropriate.','User confirmed and clarified this placement. No combined evaluation result is introduced.')]
md='# Claim-resolution record\n\n**Date:** 15 November 2026. These decisions apply the user-approved evidence-led enrichment direction. No further preference decision is needed to proceed with the supported wording. Numerical, causal and conceptual claims remain distinct.\n\n| ID | Topic | Adopted treatment | Evidence / reason |\n|---|---|---|---|\n'
for row in items:md+='| '+' | '.join(row)+' |\n'
md+='\nThe main chapters will present the valid result and design rationale directly. This record retains the detailed reuse decisions; its catalogue is not copied into the thesis narrative. Latency evidence can be revisited if an identifiable original measurement artifact later becomes available.\n'
(P/'CLAIM_RESOLUTIONS.md').write_text(md)
mark('EN-02','Resolved K1–K5 using empirical calibration, bounded timing-source recovery, correct usability endpoints and observed-behavior wording; broader layered designs remain future work.',['CLAIM_RESOLUTIONS.md','data/timing_recovery.json'])
print('EN-02 complete; timing source scan:',len(paths),'files;',len(name_candidates),'timing-named candidates.')
