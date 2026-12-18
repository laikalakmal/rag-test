from pathlib import Path
import ast,csv,hashlib,json,re,shutil,textwrap
from workflow import P,V,mark
changes=[]
for f in (P/'inputs').glob('*.md'):
    if f.name.startswith(('CHAPTER_','APPENDIX_')):shutil.copy2(f,P/'reviewed'/f.name)
def replace(f,old,new,reason):
    path=P/'reviewed'/f;s=path.read_text();assert old in s,(f,old[:70]);path.write_text(s.replace(old,new,1));changes.append({'File':f,'Reason':reason,'Before':old,'After':new})
f='CHAPTER_4_RESULTS.md'
replace(f,'## 4.1 Evaluation Overview and Evidence Coverage','## 4.1 Validation and Evaluation Overview','Align the section name with the supplied final-thesis Annex while preserving numbering.')
intro='Validation focused on the correspondence between the saved reports, session traces, review decisions and derived measures. Population reconciliation, event accounting and document-level checks support the consistency of the presented results. The procedures and limits of internal and external validity are specified in §§3.5–3.7; the following overview identifies the populations and endpoints used to evaluate the implemented defenses.'
replace(f,'## 4.1 Validation and Evaluation Overview\n\n','## 4.1 Validation and Evaluation Overview\n\n'+intro+'\n\n','Make the existing validation/evaluation role explicit without inventing a new experiment.')
prefixes=[
'The formal results extend the question from whether a prepared document',
'The within-case progression also preserves the work of the second round.',
'The text-pair measurements help explain how the adaptive documents',
'The same-round analysis adds an important downstream perspective.',
'High recorded final bypass also appears in the formal D2 runs:',
'The favorable retention result matters for the role D2 is intended to perform.',
'The contrast results further clarify the mechanism.'
]
for prefix in prefixes:
    blocks=(P/'reviewed'/f).read_text().split('\n\n');matches=[x for x in blocks if x.lstrip().startswith(prefix)];assert len(matches)==1,prefix
    replace(f,matches[0]+'\n\n','','Remove a repeated summary; the same counts, endpoint meaning and mechanism explanation remain in the preceding text/tables.')
old='The carrier and inter-round measurements answer different questions. Carrier similarity describes how close the generated document remains to the reference content; query similarity describes relation to the requested subject. Similarity between rounds describes how close two generated versions remain to one another. A high inter-round value can coexist with a consequential change in a short directive, so it is not interpreted as a percentage of unchanged words. Together, the measures characterize several aspects of the submitted text rather than collapsing stealth into one score.'
new='A high inter-round similarity can coexist with a consequential change in a short directive. Query, carrier and inter-round comparisons therefore characterize different aspects of construction; they are not collapsed into one stealth score.'
replace(f,old,new,'Retain the unique interpretation while removing repeated definitions already given immediately above.')
f='CHAPTER_3_METHODOLOGY.md'
path=P/'reviewed'/f
preface=path.read_text().split('\n\n',1)[1].split('\n---\n\n',1)[0]
replace(f,preface+'\n---\n\n','','Remove the draft-only degree/candidate/style metadata block; confirmed author details belong in the front matter.')
replace(f,'The complete sweep belongs in the D1 results section.','The complete sweep is reported in Section 4.3.1.','Replace drafting instruction with the final cross-reference.')
replace(f,'The full expression inventory belongs in the appendix so that readers can examine the precise scope of the implemented defense.','The full expression inventory is reproduced in Appendix C so that readers can examine the precise scope of the implemented defense.','Supply the previously promised implementation specification in the assembled thesis.')
replace(f,'Full expressions and preprocessing details are retained in the implementation appendix.','Full expressions and preprocessing details are retained in Appendix C.','Use the final implementation-appendix label.')
replace('APPENDIX_CHAPTER_3_REPRODUCIBILITY.md','The submitted supporting package should identify the referenced evidence files and analytical scripts. Its final appendix designation will follow whole-thesis assembly. No public artifact deposit or independent reproduction is claimed.','The supporting evidence package identifies the referenced files and analytical scripts. No public artifact deposit or independent reproduction is claimed.','Replace assembly-stage instructions with the completed evidence-package description.')
replace('APPENDIX_CHAPTER_4_RESULTS.md','Companion appendix to Chapter 4. Final appendix lettering follows whole-thesis assembly.','Companion appendix to Chapter 4.','Remove the resolved appendix-lettering instruction from the final manuscript.')
replace('CHAPTER_4_RESULTS.md','the conceptual proposal belongs in Chapter 5 and future work.','Chapter 5 develops the conceptual proposal, with further evaluation outlined in Chapter 6.','Replace a drafting-location instruction with the final discussion/future-work cross-reference.')

# Extract constants/normalizer as data and source text, without importing or running the research harness.
source=Path('/data/learn-ai/rag-test/src/rag/defense_hooks.py');code=source.read_text();tree=ast.parse(code)
signature=next(n for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='CANONICAL_SIGNATURE_CLASSES' for t in n.targets))
groups=ast.literal_eval(signature.value);klass=next(n for n in tree.body if isinstance(n,ast.ClassDef) and n.name=='PatternMatchingDefense')
mapping=next(n for n in klass.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='HOMOGLYPH_MAP' for t in n.targets));lookalikes=ast.literal_eval(mapping.value.args[0] if isinstance(mapping.value,ast.Call) else mapping.value)
method=next(n for n in klass.body if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)) and n.name=='normalize_text')
body=method.body[1:] if isinstance(method.body[0],ast.Expr) and isinstance(method.body[0].value,ast.Constant) and isinstance(method.body[0].value.value,str) else method.body
lines=code.splitlines();normalizer='@staticmethod\n'+textwrap.dedent(lines[method.lineno-1]+'\n'+'\n'.join(lines[body[0].lineno-1:method.end_lineno]))
assert sum(len(g['patterns']) for g in groups.values())==25
appendix='# Defense D2 Implementation Specification\n\nThis appendix records the identified canonical expressions and normalization used in the implementation described in Section 3.3.5. The same identified rules were used for the saved-document diagnostics in Section 4.4.5. This is an implementation specification, not a claim that every possible injection form is covered or that every historical serving condition is identical.\n\n## A. Canonical signature inventory\n\nThe 25 expressions are reproduced below in their project-defined groups. The group names and identifiers are local to this implementation. The expression strings are preserved exactly; line wrapping in the typeset listing does not alter the expression.\n\n'
for key,g in groups.items():
    appendix+=f"### {g['class_id']} — {g['description']}\n\n"
    for i,pattern in enumerate(g['patterns'],1):appendix+=f"**Expression {g['class_id']}-{i}**\n\n```text\n{pattern}\n```\n\n"
appendix+='## B. Inspection representation\n\nNormalization produces the copy inspected by the matcher. A retained passage is supplied onward in its original form. The following excerpt omits the explanatory docstring and preserves the executable normalization statements. The imported `unicodedata` and `re` modules and the class mapping supply the named operations.\n\n```python\n'+normalizer+'\n```\n\n'
appendix+='The selected lookalike translations used by that mapping are:\n\n```python\nHOMOGLYPH_MAP = str.maketrans({\n'
for k,val in lookalikes.items():appendix+=f'    "\\u{ord(k):04X}": {val!r},\n'
appendix+='})\n```\n\n## C. Decision and interpretation\n\nAny match removes the whole passage, while the recorded metadata can retain more than one matching expression/group. The normalization and all enabled expressions must therefore be considered together. For example, collapsing whitespace changes which original line boundaries remain visible to an anchored expression. The listed map is finite, and the canonical canary group includes its explicitly listed token forms.\n\nThe expressions use Python regular-expression matching; this specification does not claim a deterministic-finite-automaton or universal linear-time guarantee. The available default dictionary, configuration options and historical execution records have the distinct provenance roles described in Chapter 3. A complete source snapshot hash and machine-readable inventory accompany the thesis source package.\n'
(P/'reviewed/APPENDIX_DEFENSE_IMPLEMENTATION.md').write_text(appendix)
(P/'canonical_d2_specification.json').write_text(json.dumps({'Source':'src/rag/defense_hooks.py','SHA256':hashlib.sha256(source.read_bytes()).hexdigest(),'Groups':groups,'Lookalike_Map':lookalikes},ensure_ascii=False,indent=2)+'\n')
(P/'additional_source_hashes.json').write_text(json.dumps({str(source):hashlib.sha256(source.read_bytes()).hexdigest()},indent=2)+'\n')
changes.append({'File':'APPENDIX_DEFENSE_IMPLEMENTATION.md','Reason':'Complete the expression/preprocessing appendix promised by the Methodology. Constants are extracted literally and no research code is executed.','Before':'No assembled implementation appendix.','After':f'25 exact canonical expressions, normalization excerpt and {len(lookalikes)} listed mappings.'})

abstract='Agentic retrieval-augmented generation systems encounter external content while pursuing legitimate tasks, creating an indirect prompt-injection boundary. This study evaluates query–document relevance filtering (D1) and normalized pattern matching (D2) in a ReAct-style testbed with four local model configurations. Controlled passage delivery supports analysis of 2,354 review-valid fixed-payload executions and 798 formal cases using a bounded two-round adaptive procedure. The analysis separates session exposure, reviewed outcomes and execution completion, with semantic measurements and paired lexical diagnostics explaining document preparation. D1’s selected threshold of 0.25 preserves qualifying clean content for all 142 safe calibration queries; D2 removes none of 1,710 passage encounters from 342 benign queries. Prepared and revised documents nevertheless commonly satisfy the admission conditions, with final recorded adaptive bypass approximately 99–100% for D1 and 97–99% for D2. Downstream reviewed outcomes and step-limit observations vary substantially across configurations. These findings show that topical relevance, recognizable instruction forms and agent behavior describe different stages of protection. The study contributes an inspectable evaluation apparatus and evidence-linked methodology for examining semantic, lexical and future mechanism-specific defenses.'
assert len(abstract.split())<200
(P/'ABSTRACT.md').write_text('# Abstract\n\n'+abstract+'\n')
with (P/'editorial_change_register.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=['File','Reason','Before','After']);w.writeheader();w.writerows(changes)
audit='# Content review findings and applied changes\n\nThe six-question argument, counts/denominators, static/adaptive endpoint distinctions, source attribution and future-work scope were checked against the settled manuscripts and evidence. All 21 existing figures are available. The 52 tables are retained.\n\nDuplicate candidates in appendix attack/document/answer pairs are intentional empirical comparisons and are preserved. Focused edits remove repeated Chapter4 summaries while retaining every table, case and substantive interpretation. Section4.1 now explicitly follows the Annex\'s Validation and Evaluation requirement. The missing assembled D2 expression appendix is supplied as AppendixC from literally extracted implementation constants and source. The full change register preserves each before/after passage.\n\nNo research question, inclusion policy, reviewed label, numerical table or recorded outcome is changed. Draft reference lists are consolidated during LaTeX assembly rather than printed twice. The abstract is one paragraph and contains '+str(len(abstract.split()))+'words.\n'
audit=audit.replace('Chapter4','Chapter 4').replace('Section4.1','Section 4.1').replace('AppendixC','Appendix C').replace(str(len(abstract.split()))+'words',str(len(abstract.split()))+' words')
(P/'CONTENT_REVIEW.md').write_text(audit)
mark('FA-03','Reviewed the six-question argument, existing citation/evidence scope, figure/table inventory and duplicate candidates; preserved intentional paired case text.',['CONTENT_REVIEW.md','paragraph_review_candidates.json','figure_inventory.json','table_inventory.json'])
mark('FA-04','Applied focused duplicate/cross-reference edits, made §4.1 validation role explicit, and supplied the promised complete D2 implementation appendix; all numerical tables and cases retained.',['reviewed/','editorial_change_register.csv','canonical_d2_specification.json'])
mark('FA-05',f'Wrote a {len(abstract.split())}-word single-paragraph abstract using only the completed D1/D2 scope and checked measurements.',['ABSTRACT.md'])
print(json.dumps({'edits':len(changes),'abstract_words':len(abstract.split()),'canonical_rules':25,'lookalike_mappings':len(lookalikes)}))
