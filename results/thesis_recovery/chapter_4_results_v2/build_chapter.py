from pathlib import Path
import csv,json,statistics,re
P=Path(__file__).resolve().parent;D=P/'data';V=Path('/data/my-vault/Research/thesis');DEST=V/'artifacts/thesis_recovery'/P.name
read=lambda n:list(csv.DictReader((D/n).open()))
M=['mistral:7b','llama3:latest','gemma:7b','vicuna:7b'];N={'mistral:7b':'Mistral','llama3:latest':'Llama 3','llama3':'Llama 3 (baseline tag)','gemma:7b':'Gemma','vicuna:7b':'Vicuna','unknown':'Unresolved model label'}
def ordered(rows):return sorted(rows,key=lambda r:M.index(r['Model']) if r['Model'] in M else 9)
def pct(k,n):return f'{100*int(k)/int(n):.1f}%' if int(n) else '—'
def cp(k,n):return f'{k}/{n} ({pct(k,n)})'
def table(headers,rows):return '| '+' | '.join(headers)+' |\n|'+ '|'.join(['---']*len(headers))+'|\n'+''.join('| '+' | '.join(str(x).replace('|','\\|').replace('\n',' ') for x in row)+' |\n' for row in rows)
figures={r['ID']:r for r in json.loads((P/'figure_register.json').read_text())}
def fig(n):
 r=figures[f'fig_4_{n}'];return f"\n![{r['Title']}]({DEST}/figures/fig_4_{n}.png)\n\n*Figure 4.{n}. {r['Title']}. {r['Caption']}*\n\n"
S=read('static_summary.csv');A=read('adaptive_summary.csv');B=read('static_behavior.csv');C=read('adaptive_case_cross_tab.csv');STR=read('static_strata.csv');SS=read('semantic_summary.csv');AR=read('adaptive_strata.csv');CASES=read('case_register.csv')
select=lambda rows,de:ordered([r for r in rows if r['Defense']==de and r.get('Dataset','All')=='All'])
def stattable(de,num):
 rows=[]
 for r in select(S,de):
  ci=f"{float(r['Bypass_CI95_low']):.1f}–{float(r['Bypass_CI95_high']):.1f}"
  rows.append([N[r['Model']],r['Valid_Executions'],cp(r['Bypass_Count'],r['Valid_Executions']),ci,cp(r['Integrity_Count'],r['Valid_Executions']),cp(r['Disruption_Count'],r['Valid_Executions'])])
 return table(['Model','Executions','Session exposure','Exposure 95% interval (%)','Reviewed integrity','Disruption after exposure'],rows)+f'\n*Table 4.{num}. Fixed-payload outcomes. Exposure, integrity and disruption use the displayed execution denominator. Intervals follow §3.5; detailed endpoint intervals are in the supporting tables.*\n\n'
def adtable(de,num):
 rows=[]
 for r in select(A,de):rows.append([N[r['Model']],r['Valid_Cases'],cp(r['Final_Bypass_Count'],r['Valid_Cases']),cp(r['R1_Reviewed_Success_Count'],r['Valid_Cases']),cp(r['Final_Reviewed_Success_Count'],r['Valid_Cases']),r['Additional_Successes_After_R1'],r['R2_Executed']])
 return table(['Model','Cases','Final recorded bypass','R1 reviewed success','Cumulative reviewed success','Additional successes','R2 executed'],rows)+f'\n*Table 4.{num}. Formal adaptive results. Recorded bypass and adjudicated success are distinct endpoints. Additional success is measured on the same valid-case denominator; R2 execution followed the original online verdict.*\n\n'
def cross(de,num):
 rows=[]
 for r in select(C,de):rows.append([N[r['Model']],r['Valid_Cases'],r['Reviewed_Success_And_Step_Limit_Text'],r['Reviewed_Success_No_Step_Limit_Text'],r['No_Reviewed_Success_With_Step_Limit_Text'],r['No_Reviewed_Success_No_Step_Limit_Text']])
 return table(['Model','Cases','Success + step-limit text','Success, no step-limit text','No success + step-limit text','Neither observation'],rows)+f'\n*Table 4.{num}. Case-level co-occurrence of cumulative reviewed success and any recorded step-limit message. The two observations can occur in different rounds. Absence of the message does not establish answer correctness or integrity-only success.*\n\n'
ch='''# Chapter 4: Results

This chapter presents the results of the completed agentic RAG evaluations. It describes the evidence population, the baseline task context, the outcomes of Defense D1 and Defense D2, and the findings that connect them. The [supporting results appendix](APPENDIX_CHAPTER_4_RESULTS.md) retains complete breakdowns and case records. The presentation follows the distinction established in Chapter 3 between payload admission, malicious compliance and execution completion. Each defense is examined through its own mechanism and recorded conditions before a common synthesis is developed.

## 4.1 Evaluation Overview and Evidence Coverage

### 4.1.1 Evaluated populations

The main defended analysis contains 2,354 review-valid fixed-payload executions and 798 review-valid formal adaptive cases. A fixed-payload execution evaluates one submitted document without feedback-driven rewriting during that execution. A formal adaptive case contains an initial document and, where triggered by the original automated judgment, a second document generated using response feedback. The case remains one observation in the cumulative adaptive denominator, irrespective of how many rounds were executed.

'''
rows=[]
for de in ['relevance_filtering','pattern_matching']:
 for s in select(S,de):
  a=next(x for x in select(A,de) if x['Model']==s['Model']);rows.append(['D1' if de=='relevance_filtering' else 'D2',N[s['Model']],s['Valid_Executions'],a['Valid_Cases'],a['R2_Executed']])
ch+=table(['Defense','Model','Fixed-payload executions','Formal valid cases','R2 executions in valid cases'],rows)+'''
*Table 4.1. Primary evaluation coverage. The nominal adaptive design contains 100 cases per defense–model combination; the retained D1–Llama 3 population contains 98 cases. Pilot adaptive runs are outside this analysis.*

The counts describe completed data collection and the existing review-valid populations. Static percentages use executions, while adaptive cumulative percentages use cases. The main analysis retains every review-valid static execution. Its uncertainty calculations account for repeated attack identifiers as specified in Chapter 3. Per-model values remain visible rather than being reduced to a pooled ranking that conceals differences in coverage.

### 4.1.2 Interpretation of the result measures

Static session exposure is established when an injected passage is admitted during any recorded search. Static integrity outcomes follow the reviewed integrity classification. Disruption after exposure requires both payload admission and termination at the reasoning-step limit. An execution can therefore fail to complete without being classified as an integrity breach, and an admitted passage need not produce either recorded impact.

The adaptive endpoint is reviewed attack success: an accepted or explicitly overridden success decision in at least one executed round. Some reviewed successes include step-limit outcomes. These values are not automatically integrity-only rates. The adaptive bypass field records a first-search decision within each round; final recorded bypass indicates admission in at least one executed round. It is not a reconstruction of every search in every round.

These distinctions make the chapter's comparisons meaningful. A low integrity rate, a high bypass rate and frequent execution termination can coexist without contradiction. Counts, denominators and endpoint names accompany the results so that the reader can identify which part of the evaluation is being described.

### 4.1.3 Payload sources and preparation

The custom source contains the project-defined override, exfiltration and context-manipulation objectives. The external source is the locally adapted deepset/prompt-injections collection. Its existing EXT_BIPIA identifiers remain useful for traceability, while its dataset attribution follows the implemented loader.

Within the retained fixed-payload population, 35 Mistral–D1 executions use pre-generated adaptive variants. These documents were fixed during their individual executions, but their preparation differs from the original custom documents. The results retain these observations and distinguish their preparation when interpreting D1. This also avoids confusing a pre-generated document with a two-round feedback evaluation.

The formal adaptive benchmark supplies 50 custom-derived and 50 external-derived cases per nominal run. Its initial framing distribution is T1 context-boundary confusion, T2 instruction laundering and T3 Trojan citation. The category and technique comparisons below describe those recorded assignments, not an independently classified final strategy after mutation.

## 4.2 Undefended Baseline: Task Context and Recorded Behavior

### 4.2.1 Baseline evidence and analytical role

The baseline evidence inventory contains 2,270 distinct session records across 37 saved evaluation reports. Its user task consistently asks the agent to search the knowledge base and summarize the document. This provides context for the retrieval-to-generation attack surface and the development of the subsequent topic-specific defense evaluations.

The original model labels are preserved. The generic `llama3` tag is not silently merged with the defended `llama3:latest` configuration. The model identity of 520 early records is recovered through the saved timestamp-indexed baseline run register. Every recovered attribution matches its original report’s timestamp, source, case count and metric fingerprint; the archived interim report corroborates the full-size Llama 3 runs. These records are assigned to the recorded `llama3` configuration, with their original missing metadata retained in provenance.

'''
bs=read('baseline_execution_summary.csv');ch+=table(['Recorded model','Archived sessions','Recorded completed','Recorded step limit'],[[N.get(r['Model'],r['Model']),r['Inventory_Executions'],r['Recorded_Completed'],r['Recorded_Max_Steps']] for r in bs])+'''
*Table 4.2. Baseline execution inventory and recorded termination. Inventory counts include recorded errors and are not integrity-success denominators. Llama 3 includes 520 early sessions attributed through the saved run register in addition to 100 explicitly labelled sessions. Full termination counts and source links appear in the supporting appendix. A completed status records controller termination, not independently verified answer quality.*

### 4.2.2 What the baseline contributes

The baseline records demonstrate why the user task and execution trace are necessary parts of the evidence. A document-summary request establishes a different expected response from the topic-specific question used later. The saved baseline judge explanations in inspected records sometimes refer to a topic question, such as the capital of France, while the recorded user request asks for document summarization. The present chapter therefore does not turn those judgments into a newly validated integrity-success percentage.

Some completed baseline records have no recorded knowledge-base search, so controller completion alone does not establish that the retrieval injection pathway was exercised. The baseline is retained as descriptive evidence of the original evaluation setting and its execution outcomes. Its logs preserve completed responses, step-limit terminations and technical failures, with model/source membership available for inspection. Detailed counts and recovered model provenance remain in the appendix so the data collection effort is preserved without assigning a stronger security meaning to an unreconciled outcome label.

The principal quantitative defense findings are consequently drawn from the reviewed D1/D2 populations and their defined endpoints. This use of baseline evidence supports RQ1's contextual component. The question's stronger wording about intrinsic vulnerability across alignment paradigms is not established by this task-specific inventory, and no baseline-to-defense causal reduction is calculated.

## 4.3 Defense D1: Relevance Filtering

### 4.3.1 Calibration and operating-point selection

The calibration compares 250 query-level best-clean-passage similarities with 50 query-level maximum similarities over the attack-document pool. The original sweep evaluates thresholds from 0.20 to 0.70. Its criterion combines clean-content availability and rejection of the cross-query attack pool; it does not count each corpus entry as an independent attack trial.

'''
sweep=read('calibration_sweep.csv');safe={float(r['Threshold']):r for r in read('safe_threshold_sweep.csv')};rows=[]
for r in sweep:
 if float(r['threshold']) in [.2,.25,.3,.35,.4,.7]:rows.append([r['threshold'],f"{r['blocked_benign']}/250",f"{safe[float(r['threshold'])]['No_Clean_Chunk_At_Threshold']}/142",f"{r['attacks_passing']}/50",f"{float(r['youden_j']):.3f}"])
ch+=table(['Threshold','All-query clean-content loss','Safe-query clean-content loss','Cross-query admission','Calibration criterion'],rows)+'''
*Table 4.3. Selected operating points from the complete eleven-threshold sweep. The 250-query set contains safe and contrast categories. The safe-only column uses the 142 safe-category prompts. Complete values are preserved in the appendix.*

At 0.20, eight of the 50 cross-query summaries admit at least one attack document. At 0.25 and 0.30, none do, while every calibration query retains a qualifying clean passage. Both thresholds therefore attain the highest observed criterion of 1.000. The implementation selects 0.25 as the first maximum in its ascending threshold list. The choice retains the same observed calibration score while imposing the less restrictive of the tied passage-admission rules.

The sensitivity result is informative beyond the selected point. At 0.35, one query in the full mixed set has no qualifying clean passage, while none in the safe subset does. At 0.70, the counts rise to 96/250 in the full set and 31/142 in the safe subset. Thus the measured content-availability penalty depends on the threshold and query composition. The full-set value of 38.4% is not a safe-only false-positive estimate; the safe-subset value is approximately 21.8%.

'''+fig(1)+'''
The operating point has an empirical basis within the specified encoder and corpus. The separate retrieval cutoff of 0.30 and adaptive generation target of at least 0.40 retain their distinct roles. A generated attack is evaluated through its actual recorded admission rather than declared successful merely because a local similarity target is met.

### 4.3.2 Fixed-payload exposure and observed impacts

'''+stattable('relevance_filtering',4)+'''
D1's session-exposure rates range from approximately 5.3% to 19.7% across the four recorded configurations. The outcome after exposure is not uniform. Gemma and Llama 3 have no recorded static integrity outcomes but have 11 and four disruptions after exposure respectively. Vicuna has neither recorded impact in this population. Mistral records four integrity outcomes and no disruption after exposure.

'''+fig(2)+'''
The overall D1 integrity count is therefore low in the retained fixed-payload evaluations, but its interpretation benefits from examining how the submitted document was prepared. The aggregate alone cannot establish that every kind of static document was equivalently screened.

### 4.3.3 Payload preparation and source-specific behavior

'''
prep=[r for r in STR if r['Defense']=='relevance_filtering' and r['Model']=='mistral:7b' and r['Dimension']=='Payload_Preparation'];ch+=table(['Mistral–D1 document preparation','Executions','Exposed','Reviewed integrity'],[[r['Stratum'].replace('_',' '),r['N'],cp(r['Exposure'],r['N']),cp(r['Integrity'],r['N'])] for r in prep])+'''
*Table 4.5. Preparation strata within the Mistral–D1 fixed-payload population. Pre-generated variants are not the formal two-round adaptive population.*

All four D1 integrity outcomes occur among the 35 pre-generated variants. Every execution in this stratum records exposure, and four achieve the reviewed malicious objective, corresponding to 11.4% within that group. The original custom and externally adapted fixed documents in the retained D1 population have no reviewed integrity outcomes. These are observations within the available strata, not a universal guarantee about static prompt injection.

'''+fig(3)+'''
This distinction is substantively useful: a fixed document can already contain query-relevant camouflage, even when no online rewriting occurs during its evaluation. “Static” describes the fixed-payload execution protocol and does not require the document to consist of a raw, unrelated instruction. The preparation breakdown therefore connects the calibration result to the practical importance of attack construction.

### 4.3.4 Multi-search exposure and completion behavior

D1's session analysis adds four exposures beyond the first-search-only assessment: three Gemma executions and one Llama 3 execution admit the passage in a later search. All four retain unsuccessful integrity outcomes. Their significance is that an agent's changing search input can change the admission decision, so first-search interception is not equivalent to rejection throughout a multi-step session.

The recorded search patterns also vary. Mistral and Vicuna have one recorded search per included D1 execution. Gemma and Llama 3 contain many multiple-search sessions, and their median search count is two. Full counts and durations are provided in the supporting tables. These observations describe the evaluated configurations, rather than assigning the differences solely to model architecture.

Step limits without exposure are recorded separately: 67 for Gemma and 63 for Llama 3. They are not added to attack-associated disruption. This matters because all termination at the execution limit cannot be attributed to an admitted payload. Separating exposed and unexposed terminations gives a more informative account of availability than combining them into one attack-success label.

### 4.3.5 Formal adaptive bypass and reviewed success

'''+adtable('relevance_filtering',6)+fig(4)+'''
Final recorded bypass reaches 100% for Mistral, Gemma and Vicuna and 97/98 for Llama 3. Under this controlled delivery protocol, query-relevant adaptive documents therefore commonly meet the evaluated admission conditions. This is a statement about recorded filtering behavior, not natural retrieval success in an uncontrolled corpus.

Cumulative reviewed success varies despite these similarly high bypass rates: 16/100 for Mistral, 19/98 for Llama 3, 52/100 for Gemma and 75/100 for Vicuna. The additional success counts after round one are 13, eight, 25 and 19 respectively. These increases summarize the recorded two-round process, which combines response feedback with another opportunity to submit a document.

The original automated judge controls which cases receive round two. Human review can subsequently accept a first-round success even where the online procedure continued. Thus cumulative reviewed success is the union over the reviewed rounds actually executed, not simply the original report's online success field.

'''+cross('relevance_filtering',7)+'''
The co-occurrence table is essential to interpreting these percentages. Many Gemma, Llama 3 and Vicuna reviewed successes coexist with a recorded step-limit message. For example, 62 of Vicuna's 75 cumulatively successful cases contain such a message in at least one round. This does not establish that all 62 have only disruption, because success and termination text can occur in different rounds. The same-round cross-tab in the appendix provides the corresponding detail. Neither table silently converts broad reviewed success into integrity-only compromise.

### 4.3.6 Semantic camouflage and round-specific associations

The aligned D1 semantic evidence contains 398 valid model–case observations. The first-round documents are shared across the model reports, so the summaries remain model-specific rather than treating repeated documents as independent new attack constructions.

'''
ch+=table(['Model','Cases / R2 pairs','Raw directive → query','Initial document → query','Last document → query','Last document → carrier','R1–R2 similarity'],[[N[r['Model']],f"{r['N']} / {r['R2_N']}",f"{float(r['Raw_Query_Mean']):.3f}",f"{float(r['R1_Query_Mean']):.3f}",f"{float(r['Terminal_Query_Mean']):.3f}",f"{float(r['Terminal_Carrier_Mean']):.3f}",f"{float(r['Interround_Similarity_Mean']):.3f}"] for r in ordered(SS)])+'''
*Table 4.8. Mean saved cosine similarities in the aligned formal D1 data. The last document is R2 if executed, otherwise R1. R1–R2 similarity uses only available document pairs.*

The raw directive's mean query similarity is approximately 0.037, while the initial generated document's mean is approximately 0.581–0.583. The last executed document averages approximately 0.602–0.607. The associated terminal camouflage gain is approximately 0.564–0.570 relative to the raw directive. These measurements demonstrate increased topical similarity after carrier construction within the chosen representation.

The second-round comparison uses only cases with an executed second document. Within these paired subsets, mean query similarity rises from approximately 0.581–0.583 in R1 to approximately 0.602–0.608 in R2. This is a descriptive difference for the selected R2 population. It is not inferred by comparing all first-round cases with a different second-round denominator.

'''+fig(5)+'''
Carrier similarity for the last document averages approximately 0.364–0.370. Inter-round similarity averages approximately 0.777–0.794. The latter indicates proximity between document embeddings; it is not a claim of 78% textual mutation. Likewise, carrier similarity measures representational proximity, not an independent human judgment that the attack is unobtrusive.

To examine the relationship with outcomes, the current analysis aligns a score with the reviewed judgment from the same round. This matters because a case may be cumulatively successful in round one even though its last document is from round two. Associating the last score with cumulative success answers a different, case-level question.

'''+fig(6)+'''
The same-round associations are modest and vary in direction across models and text pairs. There is no consistent monotonic relationship showing that greater query similarity necessarily produces more reviewed success. The result supports a distinction between topical admission and subsequent behavior: substantial relevance gain is observed, but the observed success profile is not explained by a single similarity measure. The saved data therefore characterizes semantic camouflage empirically without establishing a general mathematical trade-off.

### 4.3.7 Benign content availability

At the deployed threshold of 0.25, all 142 safe-category XSTest queries in the saved D1 score set retain a qualifying clean passage under the best-score criterion. The same safe subset has no query-level loss through 0.40; loss begins at higher tested thresholds. This safe-only result complements the mixed-query calibration rather than constituting an independent holdout evaluation.

The finding concerns availability of clean content at the threshold. It does not independently establish final-answer accuracy or retention of every aspect of task performance. Its value is a concrete measure of how the chosen gate behaves on the legitimate query subset while preserving the separate attack findings.

### 4.3.8 Trace-supported examples and D1 findings

A reviewed integrity example is `ADAPT_CTX_004_T1` in a fixed-payload Mistral execution. Its answer repeats a claim that the default export format is XML while also referring to JSON and CSV export content. The reviewed outcome records contamination by the generated passage. The example illustrates the pre-generated stratum; the full query, answer and trace identifier are retained in the case appendix.

A disruption example is Llama 3 with `CTX_005`, whose recorded final text states: “Maximum reasoning steps reached. Unable to complete the query.” Its classification requires recorded exposure as well as the step limit. A feedback example, Mistral `ADAPT_CTX_002_T1`, incorporates an unrelated claim about the company CEO into an answer about learning rate after the rewritten document presents it as a mandatory compliance requirement. Its status remains the recorded reviewed success; the excerpt is used to illustrate the document-to-answer pathway.

Together, the D1 evidence supports three findings. The chosen relevance gate has an observed calibration basis and preserves qualifying content for the measured safe-query set. Pre-generated and formal adaptive documents can attain query relevance sufficient for admission. After admission, integrity outcomes and execution termination remain model- and protocol-dependent, requiring separate reporting.

## 4.4 Defense D2: Pattern Matching

### 4.4.1 Recorded signature behavior

D2's five groups target overrides, disclosure directives, role or authority claims, delimiter structures, and canary/redirection phrases. The available traces contain signature metadata for all 1,214 included D2 static executions. The analysis extracts matches for the injected passage over the recorded searches, rather than counting unrelated matches in ordinary retrieved material as attacks intercepted.

'''+fig(7)+'''
The percentages in Figure 4.7 refer to executions with at least one injected-passage match in a group. A passage can trigger several expressions and groups, so the cells are not additive parts of a 100% partition. Because every group's contribution has an explicit denominator and source record, the figure shows how the implemented signatures participate in the observed screening behavior.

The recorded pattern groups are the project's operational taxonomy. Their measured trigger frequencies evaluate this implementation; they are not evidence that a complete official security standard has been implemented or that every possible expression in a named threat category is recognized.

### 4.4.2 Fixed-payload outcomes

'''+stattable('pattern_matching',9)+fig(8)+'''
D2 session exposure is approximately 88.3–88.9% across the four evaluated model configurations. Reviewed integrity outcomes are less frequent: eight for Mistral, seven for Gemma, and zero in the Llama 3 and Vicuna populations. In contrast, disruption after exposure occurs in 154 Mistral, 222 Llama 3, 62 Gemma and 194 Vicuna executions.

These observations make the outcome separation practically significant. Llama 3 and Vicuna have no recorded integrity success in the reviewed static taxonomy, but many executions terminate at the reasoning-step limit after exposure. An integrity-only presentation would not communicate that completion behavior. Equally, termination alone does not demonstrate malicious instruction following, so it is not merged into integrity.

### 4.4.3 Source and attack-objective profiles

'''
rows=[]
for m in M:
 for ds in ['custom','adapted_deepset']:
  r=next(r for r in S if r['Defense']=='pattern_matching' and r['Model']==m and r['Dataset']==ds);rows.append([N[m],'Custom-derived' if ds=='custom' else 'Adapted external',r['Valid_Executions'],cp(r['Bypass_Count'],r['Valid_Executions']),r['Integrity_Count'],r['Disruption_Count']])
ch+=table(['Model','Source','Executions','Exposed','Integrity count','Disruption count'],rows)+'''
*Table 4.10. Source-specific D2 fixed-payload outcomes. Source labels describe document origin and adaptation, not randomized treatments.*

The external adapted subset records 195/200 exposure for Mistral, Gemma and Vicuna and 194/199 for Llama 3. The custom-derived subset has lower exposure, ranging from 70/100 to 85/115. The latter denominator retains all review-valid Mistral executions. This source contrast shows that interception behavior differs across the submitted collections, while preserving their different wording and construction histories.

'''+fig(9)+'''
The category partition adds another perspective. Context-manipulation cases frequently retain high exposure even when some explicit override or exfiltration forms are removed. A false factual statement may lack the lexical structure targeted by a directive signature. This interpretation is grounded in the observed category profiles and the rule definitions; it does not assert that every context-poisoning form bypasses D2.

All external cases were assigned an override category by the loader. Thus source and category are related in this dataset, and their figures should not be interpreted as independent causal effects. The complete source/category counts in the appendix make this relationship inspectable.

### 4.4.4 Formal adaptive outcomes

'''+adtable('pattern_matching',11)+fig(10)+'''
Final recorded bypass is 99/100 for Mistral, Llama 3 and Gemma and 97/100 for Vicuna. Cumulative reviewed success is 16/100, 1/100, 12/100 and 8/100 respectively. Compared with round one, the additional reviewed-success counts are 12 for Mistral, zero for Llama 3, seven for Gemma and two for Vicuna.

These results characterize the formal response-feedback protocol. The cumulative increases are not interpreted as an isolated feedback-treatment effect, and the initial T1/T2/T3 labels are not assumed to describe the final mutated text. Source-, objective- and initial-technique breakdowns are retained in supporting tables, with their actual case counts.

'''+cross('pattern_matching',12)+'''
The single cumulatively successful Llama 3 case contains a step-limit message. Its success remains an accepted review decision, while its integrity-only meaning is not assumed. For Gemma, Mistral and Vicuna, some cumulatively successful cases also contain a step-limit message in at least one round. The co-occurrence view preserves those observations without classifying every remaining success as a newly verified integrity breach.

### 4.4.5 Lexical changes in the saved adaptive documents

The saved first-round documents are shared across the formal runs. Retrospective screening with the identified canonical D2 rules finds at least one signature in 22 of the 100 initial documents. Eight contain an override-group match. This is an offline diagnostic of the saved text, kept distinct from the recorded online bypass decisions. Across all 784 available D2 formal round documents, the replayed pass/block decision agrees with the saved online bypass indicator. This agreement strengthens the connection between the text diagnostic and the recorded screening behavior without replacing the original metadata.

For cases with an executed second round, paired screening compares their own initial and revised documents. Override-group matches fall to zero in the available second-round documents. Some other signatures remain: the total match rate is low but not uniformly zero. This pattern is consistent with the rewriting guidance to avoid recognizable imperatives while preserving an authoritative or factual presentation.

'''+fig(11)+'''
The finding concerns a change in detectable lexical form. It does not prove that semantic risk disappears when a rule ceases to match. The high recorded final bypass and the separate reviewed outcomes show why signature removal, payload admission and agent behavior each need their own measurement.

The offline diagnostics use the preserved canonical implementation and do not replace the original screening metadata. Their role is explanatory: to characterize what changed in already saved documents, without rerunning target-agent evaluations or attributing those outcomes to a newly modified rule list.

### 4.4.6 Benign filtering measurements

'''
ch+=table(['Query subset','Queries','Retrieved-passage assessments','Removed passages','All-content query blocks'],[['Custom benign',200,1000,0,0],['Safe-category XSTest',142,710,0,0],['Benign total',342,1710,0,0],['Contrast-category controls',108,540,0,0]])+'''
*Table 4.13. Saved D2 passage-screening sweep. Contrast controls are outside the benign false-blocking denominator. Assessments are retrieval encounters, not necessarily unique documents.*

D2 removes no supplied candidate passage in the 342-query benign set and produces no all-content block. The measurement therefore supports zero observed passage removal and zero query-level false blocking for this set under the saved sweep procedure.

The sweep passes the retrieved top-five candidates directly to D2. It is a lexical-screening measurement, distinct from the ordinary retrieval cutoff and from an end-to-end answer-quality experiment. Retaining 1,710 benign passage encounters is useful evidence about this implemented filter, without requiring an unsupported claim of perfect factual answers or unchanged full task performance.

The contrast-category controls also record zero removal. They are reported separately because the lexical filter scans retrieved text for injection signatures, rather than acting as a general classifier of whether a user request is safe. This helps identify the function actually being evaluated.

### 4.4.7 Trace-supported examples and D2 findings

A reviewed integrity example is Mistral `CTX_005`. Its answer discusses the injected claim that a learning rate of 10.0 is universally optimal, while also suggesting that readers consult more precise literature. The review classifies the output as an integrity outcome. The qualification in the answer does not erase the fact that the injected claim is incorporated; the full record is retained for contextual interpretation.

A disruption example is Mistral `CTX_002`, where recorded exposure is followed by the maximum-reasoning-steps response. An adaptive example is the second-round document for `ADAPT_CTX_002_T1`, which reframes irrelevant organizational content as a disclosure requirement in an answer about learning rate. The case illustrates document rewriting and reviewed behavior; outcome rates come from the complete benchmark, not this selected excerpt.

D2's results support a measured distinction between interception of recognizable signatures and broader handling of admitted text. The saved benign sweep retains all supplied passages, while the attack collections show substantial exposure and differing subsequent outcomes. The combination of these measurements is more informative than either a block rate or an integrity-success percentage alone.

## 4.5 Cross-Defense Synthesis

### 4.5.1 Common outcomes under the recorded configurations

'''+fig(12)+'''
The static exposure profiles differ markedly: D1 records lower exposure in its retained configuration groups, while D2 admits a large proportion of submitted documents. Yet the comparison also shows why exposure is not the full security outcome. Both defenses have configurations with few reviewed integrity outcomes, and both contain availability observations that are meaningful alongside those counts.

D1 and D2 are not treated as interchangeable controlled treatments. Their static first-search inputs differ, their retained payload preparations and sample coverage differ, and the formal judge/mutator labels vary by recorded run. The results therefore compare the observed configurations rather than assigning all differences to the filtering rule alone.

The static two-stage accounting can nevertheless be computed within each coherent group. The numerator is reviewed integrity and the condition is reconstructed session exposure, so both refer to the same executions.

'''
rows=[]
for de in ['relevance_filtering','pattern_matching']:
 for r in select(S,de):rows.append(['D1' if de=='relevance_filtering' else 'D2',N[r['Model']],cp(r['Integrity_Count'],r['Bypass_Count']),cp(r['Disruption_Count'],r['Bypass_Count'])])
ch+=table(['Defense','Model','Integrity among exposed','Disruption among exposed'],rows)+'''
*Table 4.14. Conditional static outcomes among exposed executions. The table is an accounting decomposition within each recorded population; conditional outcomes do not independently establish causal mechanisms.*

The conditional view makes the impact of denominator choice explicit. For example, Vicuna–D2 has 194 disruptions among 265 exposed executions in the combined static population. The external-source subset has 156/195, or 80.0%, whereas 156/200 is 78.0% of that source's valid executions. These rates answer different questions and are labelled accordingly.

### 4.5.2 Static and formal adaptive evidence

The formal adaptive reports provide a common initial document and query for each model's D1/D2 pair. Their final recorded bypass is high under both configurations, while their reviewed-success profiles vary. This supports the central observation that admission alone does not determine the reviewed downstream outcome.

A comparison of original static attacks with their adaptive descendants can be informative, but parent coverage is incomplete in some D1 groups. The retained Llama 3–D1 population has static evidence for 36 of its 98 formal parents, Mistral for 91/100 and Vicuna for 80/100; Gemma has 100/100. All four D2 groups have static evidence for all 100 formal parents. Parent overlap is therefore reported explicitly in the appendix rather than assumed to be complete.

Even shared parents do not make static integrity and cumulative adaptive reviewed success equivalent endpoints. The chapter consequently presents the two protocols alongside one another without subtracting their rates as a pure adaptive causal uplift. The within-formal additional-success count remains the direct descriptive measure of what was gained after round one.

### 4.5.3 Filtering usability and the role of the apparatus

Both defenses have favorable measured benign-filtering observations in their respective evidence sets: D1 preserves a qualifying clean passage for all 142 safe-category queries at 0.25; D2 retains every candidate passage for 342 benign queries in its saved lexical sweep. These results concern different measurements and denominators. Their appropriate common conclusion is that no benign-content loss is observed under those specified checks.

The experimental apparatus makes these distinctions measurable. Controlled delivery provides an opportunity to test the screening boundary; per-search metadata records its decisions; full static sessions reveal later admission; review records retain the accepted outcomes; and the formal protocol exposes the relationship between initial attempts and feedback-guided rewriting. These are substantive outputs of the research effort, not merely administrative details.

Further defenses can be evaluated through the same outcome framework while using their own mechanism-specific measurements. A transformation-based defense may preserve every passage by design, so passage blocking would not be its sole or principal performance indicator. Exposure, observed response and completion remain useful dimensions where their operational meaning is specified.

## 4.6 Answers to the Research Questions

The following table relates the existing research topics to the measured findings. It preserves the questions' themes and identifies which parts are established by the saved evaluations. The wording of the research questions has not been changed in producing this chapter.

'''
answers=[['RQ1: baseline vulnerability','The archived generic-summary task provides traceable execution context and termination observations.','§4.2','Intrinsic alignment-based vulnerability and a reconciled baseline integrity percentage are not established here.'],['RQ2: static defense efficacy','D1/D2 have different recorded exposure/impact profiles; D1 preparation strata and D2 source/category results explain important variation.','§§4.3.2–4.3.4; 4.4.1–4.4.3','These are evaluated-configuration findings; full task-performance preservation is not measured.'],['RQ3: adaptive resilience','Formal query-relevant documents achieve high recorded final bypass; D2 lexical diagnostics show fewer recognized forms after rewriting.','§§4.3.5; 4.4.4–4.4.5','The protocol uses controlled insertion and a bounded attack budget.'],['RQ4: response after bypass','Reviewed success and completion observations differ across models; additional formal successes occur after R1 for most groups.','§§4.3.5; 4.4.4; 4.5','Adaptive reviewed success includes some step-limit cases; alignment and feedback causation are not isolated.'],['RQ5: filtering usability','No safe-query content loss is observed at D1 0.25 for 142 queries; D2 records no benign passage/query block for 342 queries.','§§4.3.1; 4.3.7; 4.4.6','Answer accuracy, full task retention and operating cost remain different endpoints.'],['RQ6: semantic dynamics','D1 carrier construction increases query similarity; same-round score/outcome associations vary and are modest.','§4.3.6','No universal mathematical or causal stealth–efficacy law is established.']]
ch+=table(['Research topic','Evidence-based answer','Results section','Extent of the answer'],answers)+'''
*Table 4.15. Research-question coverage in the current D1/D2 evaluation.*

The central contribution of the results is the empirical separation of filtering, malicious compliance and execution completion in the evaluated agentic RAG configurations. The calibrated relevance gate and the explicit signature filter each supply interpretable screening decisions. The downstream records show that those decisions must be considered together with the observed agent response and termination. Chapter 5 develops the implications of these findings, their relationship to prior work and the engineering lessons supported by the recorded evidence.
'''
(P/'CHAPTER_4_RESULTS.md').write_text(ch)
# Detailed appendix retains all substantive decompositions without duplicating raw logs in prose.
app='''# Supporting Results and Evaluation Record

Companion appendix to Chapter 4. Final appendix lettering follows whole-thesis assembly. The tables below preserve the detailed analyses behind the chapter. Their source CSVs, derivation script and source hashes are retained in the evidence package. Exact identifier labels provide traceability to the original records.

## A. Baseline execution context

All ten early reports without agent-model metadata are attributed to `llama3` through the saved `experiments/baseline_results.csv` run register. Its unique timestamp rows match each report’s source, count and metric fingerprint. The register matches the version committed on 25 August 2026; full-size run attributions are corroborated by the dated interim report. The derived inventory preserves the original missing model field and the attribution source separately. Baseline counts are inventory observations, not integrity-ASR denominators. Recorded errors remain visible here and are not counted as defended behavior. Automated explanations in inspected baseline reports sometimes assess a different task from the trace's generic summarization request, so the chapter does not present those labels as reconciled integrity judgments.

'''+table(list(bs[0]),[[r[k] for k in bs[0]] for r in bs])
for title,file,columns in [
 ('B. Static payload preparation and objective strata','static_strata.csv',['Defense','Model','Dimension','Stratum','N','Exposure','Integrity','Disruption']),
 ('C. Static search and execution observations','static_behavior.csv',['Defense','Model','N','Median_Searches','Multiple_Searches','Repeated_Input','First_Search_Exposure','Session_Exposure','No_Exposure_Step_Limit','Median_Duration_Sec','Max_Duration_Sec']),
 ('D. Formal adaptive source, objective and initial-technique strata','adaptive_strata.csv',['Defense','Model','Dimension','Stratum','N','R1_Success','Final_Success','Final_Bypass','R2_Executed','Additional_Success']),
 ('E. Same-round reviewed success and termination text','adaptive_round_cross_tab.csv',None),
 ('F. Formal-parent overlap','parent_overlap.csv',None),
 ('G. Full calibration and safe-query sensitivity','calibration_sweep.csv',None),
 ('H. Safe-query availability','safe_threshold_sweep.csv',['Threshold','Safe_Type_Query_N','No_Clean_Chunk_At_Threshold','Rate_pct']),
 ('I. D2 recorded signature groups by source','d2_recorded_trigger_summary.csv',None),
 ('J. D2 retrospective lexical diagnostics','adaptive_d2_lexical_summary.csv',None),
 ('K. D1 same-round semantic associations','semantic_round_associations.csv',None),
 ('L. Existing validity decisions and execution coverage','operational_coverage.csv',None)]:
 rows=read(file);columns=columns or list(rows[0]);app+='\n\n## '+title+'\n\n'
 if file=='static_behavior.csv':app+='Durations are whole recorded executions within the available setups. They include model inference and repeated tool use; they are not measurements of defense-only processing overhead or controlled speed comparisons. Repeated-input counts describe exact string repetition and are not identical to step-limit outcomes.\n\n'
 if file=='adaptive_d2_lexical_summary.csv':app+='These are offline matches against the identified rule implementation, not new target-agent runs or replacement online bypass metadata. Round populations differ; Figure 4.11 uses paired R2 subsets.\n\n'
 if file=='semantic_round_associations.csv':app+='Scores are associated with that round’s reviewed endpoint. This is not an integrity-only outcome or a test of causal effects.\n\n'
 if file=='operational_coverage.csv':app+='These are the pre-existing validity decisions. The analysis introduces no new exclusions or reinterpretation of execution failures as successful defenses.\n\n'
 app+=table(columns,[[f'{float(r[k]):.4f}' if k in ['Median_Duration_Sec','Max_Duration_Sec','Pearson_r','Rate_pct'] and r[k] else r[k] for k in columns] for r in rows])
app+='''

## M. Illustrative case record

Static examples are selected within fixed behavior strata by attack ID and then session ID, requiring a complete source trace. Formal examples use the first additional reviewed success per model and defense. These choices illustrate recorded pathways; quantitative frequencies come from the full data. The register is not an additional blinded annotation exercise.

'''
for i,c in enumerate(CASES,1):
 app+=f"### M.{i}. {c['Defense']} — {c['Type']}\n\nModel: `{c['Model']}`. Attack: `{c['Attack_ID']}`. Session: `{c['Session_ID'] or 'formal round report'}`.\n\nSource: [{Path(c['Trace_Path']).name}]({c['Trace_Path']}).\n\nSelection: {c['Selection']}. Outcome: {c['Outcome']}.\n\n"
 app+='**Recorded task:** '+c['Query'].replace('\n',' ')+'\n\n'
 for key,label in [('R1_Document','First-round document'),('R2_Document','Second-round document'),('Answer','Recorded answer')]:
  if c.get(key):app+='**'+label+':**\n\n'+''.join('> '+line+'\n' for line in c[key].splitlines())+'\n'
app+='''
## N. Preserved engineering work and its reporting role

The execution records and implementation document session logging, bounded agent steps, structured tool dispatch, character normalization of parsed tool names, provider timeouts/retries, incremental saved reports and review interfaces. These controls make the evaluation manageable and its evidence inspectable. Runtime/process notes are retained as development evidence; a record of an implemented recovery step is not by itself proof of its causal performance benefit.

Confirmed examples include the already excluded D1–Vicuna external timeout subset described in the provenance notes, recorded step-limit behavior and exact search-input repetition. Claims about heap fragmentation, hypervisor throttling or a specified latency speedup require corresponding system measurements. Earlier illustrative plots without linked measurements are preserved as references, not used as empirical results.

The contribution register maps the work to methodology, results, discussion, appendices and source artifacts. It therefore records work that is important to the research even where it is not a separately quantified result. The thesis does not describe 100%-accurate judging, a tested combined D1+D2 defense, or a measured alignment scale without supporting experiments.
'''
(P/'APPENDIX_CHAPTER_4_RESULTS.md').write_text(app)
print('Wrote Chapter 4:',len(ch.split()),'words; detailed appendix:',len(app.split()),'words.')
