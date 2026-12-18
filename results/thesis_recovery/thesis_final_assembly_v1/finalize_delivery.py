"""Install the checked book and reconcile living project records."""
from pathlib import Path
import csv,hashlib,json,shutil
from workflow import P,V,mark,sync

def sha(f):return hashlib.sha256(Path(f).read_bytes()).hexdigest()
validation=json.loads((P/'validation.json').read_text())
assert validation['status']=='pass'
portable=json.loads((P/'portable_build_validation.json').read_text())
assert portable['status']=='pass'
final=V/'final';source=final/'latex'
pdf=final/'Agentic_RAG_Thesis.pdf';archive=final/'Agentic_RAG_Thesis_LaTeX.zip'
assert archive.exists()
shutil.copy2(P/'latex/build/main.pdf',pdf)

# Do not overwrite independent user edits made since the input snapshot.
for f in (P/'reviewed').glob('*.md'):
    target=V/f.name;old=P/'inputs'/f.name
    if old.exists() and target.exists():assert target.read_bytes() in (old.read_bytes(),f.read_bytes()),str(target)
    shutil.copy2(f,target);shutil.copy2(f,V/'artifacts'/f.name)
shutil.copy2(P/'ABSTRACT.md',V/'ABSTRACT.md')
shutil.copy2(P/'ABSTRACT.md',V/'artifacts/ABSTRACT.md')

master=V/'Thesis_Master_Plan.md';s=master.read_text()
if '**Plan version:** 1.36' not in s:
    assert '**Plan version:** 1.35' in s
    s=s.replace('**Plan version:** 1.35','**Plan version:** 1.36',1)
    s=s.replace('Use an evidence-led writing order and Markdown working drafts, followed by submission-format preparation after content review.','Use an evidence-led writing order and Markdown working manuscripts. The completed review and submission-layout assembly are now available as the user-selected LaTeX source and compiled PDF.',1)
    s=s.replace('Use six chapters and APA references, following `thesis_format.md`. Write the abstract last, below 200 words.','Use six chapters and APA references, following the supplied `Annex_04_Final_THESIS_Format.docx`; `thesis_format.md` remains an earlier extracted guide. The completed single-paragraph abstract is 171 words.',1)
    s=s.replace('Complete working chapter; content review and final typesetting pending','Reviewed and included in the compiled LaTeX/PDF assembly')
    s=s.replace('Enriched chapter complete; content review and final typesetting pending','Enriched text reviewed and included in the compiled assembly')
    s=s.replace('Enriched draft ready for review','Enriched text reviewed and included in the compiled assembly')
    s=s.replace('Main chapters drafted; front matter and submission layout remain','171-word abstract, confirmed front matter, three appendices and checked layout complete')
    s=s.replace('| F1 | Abstract, appendices and final consistency checks | E2 | In progress | FA-01–13: review, abstract/front matter and user-selected LaTeX/PDF assembly under the supplied Annex04. |','| F1 | Abstract, appendices and final consistency checks | E2 | Ready for your review | FA-01–13 complete: 198-page PDF, portable LaTeX source, 171-word abstract, confirmed front matter, 52 APA references, 21 figures, 52 tables and three appendices. All protected sources match; actual source ZIP builds independently. |')
    marker='\n## 5. Issue register'
    decisions='''
| D23 | 2026-11-15 | Assemble the thesis in LaTeX and deliver a compiled PDF with portable source | User explicitly selected LaTeX instead of Word. The supplied Annex governs structure and cover; practical type/margin choices are separately recorded. |
| D24 | 2026-11-15 | Use proposal metadata and November 2026 on the cover | User authorized proposal/interim details and explicitly confirmed the final date. The submitted proposal supplies M.D.C. Lakmal, SC/2021/12395 and Dr. K.D.C.G Kapugama; no signature or endorsement is invented. |
'''
    s=s.replace(marker,'\n'+decisions+marker,1)
    s=s.replace('Implemented; final submission layout pending','Implemented; final LaTeX/PDF layout checked')
    s=s.replace('Verified figures drafted; final page layout pending','Final 21-figure assembly source-verified and page layout checked')
    start=s.index('## 7. Current next action');end=s.index('## 8. Change log',start)
    s=s[:start]+'''## 7. Current next action

**Whole-thesis review, abstract/front matter and final LaTeX assembly are complete.** FA-01–13 are complete in [the plan](FINAL_ASSEMBLY_PLAN.md) and [task record](FINAL_ASSEMBLY_TASKS.md). The current assembled version is [the 198-page PDF](final/Agentic_RAG_Thesis.pdf), with [portable LaTeX source](final/Agentic_RAG_Thesis_LaTeX.zip) and the editable project at `final/latex/`. [The main index](MAIN_CHAPTERS_INDEX.md) links the reviewed root manuscripts, bibliography, abstract and three appendices.

The book follows the supplied Annex's cover/structure and APA requirements. The single-paragraph abstract has 171 words. Confirmed front matter uses M.D.C. Lakmal, SC/2021/12395, Dr. K.D.C.G Kapugama and November 2026. Type, spacing and margins are recorded in the format profile, distinguishing explicit requirements from practical typesetting decisions. Signature/date lines remain unsigned.

The assembly preserves all approved research questions, empirical outcome tables and cases. Eighteen focused editorial changes remove repeated summaries, replace resolved drafting instructions and add the promised full D2 specification. All 4,666 protected empirical/analysis sources and the implementation-specification source match their recorded hashes. The study retains 2,354 static executions, 798 formal adaptive cases and the 2,270-session descriptive baseline inventory. No evaluation reruns, inference, fresh embeddings, judging or cloud operations occurred.

Validation covers all 21 intended figure sources, 52 tables, 52 APA references, navigation, metadata, PDF content and all-page geometry. All 198 pages were inspected in rendered overviews, with full-size detail checks; the actual source ZIP was extracted into a fresh folder and compiled with identical page text. The versioned assembly package retains before/after edits, input snapshots and detailed checks.

**Next action: author/supervisor review of the assembled thesis.** Record requested content or formatting adjustments here and regenerate the source/PDF together. This completed artifact is not a claim of institutional acceptance. Additional defenses remain prospective until separately evaluated; D3/D4 results are outside the current empirical scope.

'''+s[end:]
    s+='\n- v1.36 (2026-11-15): Completed FA-01–13: reviewed all six chapters, made 18 registered editorial/integration changes without altering numerical tables or approved questions, prepared the 171-word abstract and confirmed front matter, and assembled the 198-page LaTeX/PDF thesis under Annex04. Integrated 52 APA references, 21 source-verified figures, 52 tables and three appendices including the exact D2 expression inventory. Inspected page overviews and full-size details, resolved assembly defects, verified 4,666 protected source hashes and independently rebuilt the actual portable source ZIP. Root manuscripts, source/PDF and living records are aligned; ready for author/supervisor review.\n'
    master.write_text(s)

index='''# Current thesis: assembled version and working manuscripts

**Updated:** 15 November 2026. Whole-thesis content review, abstract/front matter and LaTeX layout are complete. The checked reading copy is [the thesis PDF](final/Agentic_RAG_Thesis.pdf). Its editable typesetting source is [the portable LaTeX ZIP](final/Agentic_RAG_Thesis_LaTeX.zip), also available in `final/latex/` with build instructions. The assembled book is ready for author/supervisor review.

The root Markdown files below contain the reviewed narrative used in this assembly. Earlier drafts, phase-start snapshots, numerical sources and the exact editorial change register remain in the versioned [assembly package](artifacts/thesis_recovery/thesis_final_assembly_v1/README.md). Regenerate the LaTeX/PDF together after future changes.

| Chapter | Reviewed working manuscript |
|---|---|
| 1 | [Introduction](CHAPTER_1_INTRODUCTION.md) |
| 2 | [Related Research](CHAPTER_2_RELATED_RESEARCH.md) |
| 3 | [Methodology](CHAPTER_3_METHODOLOGY.md) |
| 4 | [Results](CHAPTER_4_RESULTS.md) |
| 5 | [Discussion](CHAPTER_5_DISCUSSION.md) |
| 6 | [Conclusion and Future Work](CHAPTER_6_CONCLUSION_AND_FUTURE_WORK.md) |

- [Abstract](ABSTRACT.md): 171 words.
- [Appendix A: reproducibility](APPENDIX_CHAPTER_3_REPRODUCIBILITY.md).
- [Appendix B: detailed results and cases](APPENDIX_CHAPTER_4_RESULTS.md).
- [Appendix C: canonical D2 specification](APPENDIX_DEFENSE_IMPLEMENTATION.md).
- [Active bibliography](MASTER_BIBLIOGRAPHY.md): 52 checked references, rendered in APA style in the book.
- [Living master plan](Thesis_Master_Plan.md): version 1.36; FA-01–13 complete.

The final-format authority is the supplied Annex04. Personal details follow the proposal and November 2026 was confirmed by the author. Signature/date lines are unsigned. Author/supervisor approval remains separate from completed artifact preparation.
'''
(V/'MAIN_CHAPTERS_INDEX.md').write_text(index)
notice='> **Reviewed LaTeX/PDF assembly complete — 15 November 2026:** The current [198-page thesis PDF](final/Agentic_RAG_Thesis.pdf) and [portable LaTeX source](final/Agentic_RAG_Thesis_LaTeX.zip) include all six reviewed chapters, confirmed November 2026 front matter, a 171-word abstract, 52 APA references, 21 verified figures, 52 tables and three appendices. [The assembly package](artifacts/thesis_recovery/thesis_final_assembly_v1/README.md) preserves snapshots, 18 registered editorial changes, layout checks and the independent source-ZIP rebuild. Master plan v1.36 records FA-01–13 complete. Approved RQs, numerical outcomes and all 4,666 protected sources remain unchanged. Earlier development notes below remain reference material; the reviewed manuscripts and assembled book govern current thesis content.\n\n'
for name in ['CONSOLIDATED_RESEARCH_DECISIONS.md','Thesis_Content_Analysis.md']:
    f=V/name;t=f.read_text()
    if not t.startswith('> **Reviewed LaTeX/PDF assembly complete'):f.write_text(notice+t)

(final/'README.md').write_text('''# Assembled thesis

- `Agentic_RAG_Thesis.pdf`: checked 198-page reading copy.
- `Agentic_RAG_Thesis_LaTeX.zip`: portable editable source, bibliography, all figures/emblems, 17 supporting CSV summaries and provenance notes.
- `latex/`: unpacked source project; see its README for the build command.

Prepared using the supplied Annex04 and confirmed proposal metadata with November 2026. This version is ready for author/supervisor review. Signature/date lines remain unsigned. The living master plan and versioned assembly package record the completed checks and preserved source evidence.
''')
delivery=P/'deliverables';delivery.mkdir(exist_ok=True)
for f in [pdf,archive]:shutil.copy2(f,delivery/f.name)
hashes={str(f):sha(f) for f in [pdf,archive,*sorted(source.rglob('*'))] if f.is_file()}
(P/'final_artifact_hashes.json').write_text(json.dumps(hashes,indent=2)+'\n')
(final/'SHA256.json').write_text(json.dumps({f.name:sha(f) for f in [pdf,archive]},indent=2)+'\n')
completion={'status':'complete; ready for author/supervisor review','date':'2026-11-15','master_plan_version':'1.36','tasks_completed':[f'FA-{i:02}' for i in range(1,14)],'pages':198,'abstract_words':171,'references':52,'figures':21,'tables':52,'appendices':3,'registered_editorial_changes':18,'protected_source_files':4666,'model_evaluation_reruns':0,'pdf':str(pdf),'source_zip':str(archive),'source_project':str(source),'layout_review':'Full-document overviews plus 18 full-size page checks and all-page geometry validation.','portable_build':'Actual source ZIP extracted and built in a fresh directory; all page text matches.'}
(P/'completion.json').write_text(json.dumps(completion,indent=2)+'\n')
(P/'README.md').write_text('''# Whole-thesis review and LaTeX assembly — complete

The user selected LaTeX and supplied Annex04. This version completes FA-01–13 and prepares the assembled thesis for author/supervisor review. The authoritative reading/source outputs are in `/data/my-vault/Research/thesis/final/` and mirrored in this package's `deliverables/`.

The 198-page book contains six chapters, a 171-word abstract, confirmed front matter, 52 APA references, 21 source-verified figures, 52 tables and three appendices. The editable source includes all assets and 17 checked supporting CSV summaries; the actual distributed ZIP was compiled independently from a fresh directory with matching page text.

`inputs/` preserves original manuscripts and guidance; `reviewed/` preserves the edited narrative; `editorial_change_register.csv` records 18 focused changes; `FORMAT_REQUIREMENTS_AND_DECISIONS.md` separates explicit university instructions from inherited file properties and typesetting decisions. `LAYOUT_REVIEW.md`, `render_review.json`, `portable_build_validation.json` and `validation.json` record checks. `source_manifest.json` protects 4,666 prior sources; the implementation hash/inventory supports the exact D2 appendix. `final_artifact_hashes.json` verifies delivery copies and every portable source file.

All approved RQs, reviewed outcomes, population definitions, numerical tables and detailed cases remain unchanged. No evaluation reruns, inference, new embeddings, judging, cloud jobs, invented acknowledgements or signatures were used. The raw evidence and earlier versioned drafts remain preserved. The code-side package retains rendered review pages and compiler logs; bulky review/compile intermediates are omitted from the vault mirror and source ZIP.
''')
(P/'CHANGE_SUMMARY.md').write_text('''# Final review and assembly changes

Completed content review and final LaTeX/PDF formatting under the supplied Annex04. Used the confirmed proposal metadata and November 2026. Added the 171-word single-paragraph abstract, title/submission/declaration front matter, contents, lists, abbreviations, 52-entry native APA bibliography and full D2 implementation appendix.

Eighteen registered edits remove repeated result summaries, clarify the required Validation and Evaluation overview, replace resolved drafting instructions with final references and complete the promised implementation detail. All original numerical table lines and empirical cases remain. No RQ, eligibility rule, reviewed classification or outcome was changed.

Typesetting preserves 21 intended vector figures, 52 tables, native equations and three lettered appendices. Short main tables stay together; long tables repeat headers; six appendix pages use landscape. Visual QA corrected three image-path token collisions and appendix-title labels; independent figure-source checks now cover all 21 assets. All 198 pages were checked in rendered overviews with 18 full-size detail checks and zero geometry flags. The actual source ZIP builds independently with identical page text.

Master plan v1.36, the main index, root reviewed manuscripts, abstract, appendices and legacy-reference notices are aligned. The completed artifact is ready for author/supervisor review, with intentionally unsigned signature/date lines.
''')
mark('FA-12','Verified all protected sources, approved RQs, unchanged numerical tables, 171-word abstract, confirmed metadata, references, all figure sources and independent source-ZIP compilation.',['validation.json','portable_build_validation.json','final_artifact_hashes.json'])
plan=(P/'FINAL_ASSEMBLY_PLAN.md').read_text().replace('**State:** in progress.','**State:** complete; ready for author/supervisor review.')
plan=plan.replace('every rendered page visually inspected','all pages inspected in rendered overviews with full-size detail checks')
(P/'FINAL_ASSEMBLY_PLAN.md').write_text(plan)
mark('FA-13','Delivered the checked PDF and portable editable source; aligned reviewed manuscripts, abstracts/appendices, master plan v1.36 and completion/index records.',['completion.json','deliverables/','/data/my-vault/Research/thesis/final/'])
sync()
print(json.dumps(completion))
