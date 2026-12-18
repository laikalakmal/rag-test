"""Prepare a self-contained LaTeX project without compiler caches."""
from pathlib import Path
import hashlib,json,shutil,zipfile
from workflow import P,V

def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
final=V/'final'
final.mkdir(exist_ok=True)
source=final/'latex'
source.mkdir(exist_ok=True)
for f in (P/'latex').rglob('*'):
    rel=f.relative_to(P/'latex')
    if not f.is_file() or 'build' in rel.parts:continue
    target=source/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(f,target)
(source/'.gitignore').write_text('build/\n*.aux\n*.bbl\n*.bcf\n*.blg\n*.fdb_latexmk\n*.fls\n*.log\n*.lof\n*.lot\n*.out\n*.run.xml\n*.toc\n*.xdv\n')
data=source/'supporting_data';data.mkdir(exist_ok=True)
manifest=json.loads((P/'source_manifest.json').read_text())
summaries=[Path(s) for s in manifest if '/chapter_3_4_enrichment_v1/data/' in s]
assert len(summaries)==17
for f in summaries:shutil.copy2(f,data/f.name)
(data/'README.md').write_text('''# Checked supporting tables

These 17 CSV summaries are byte-preserved from the completed Chapter 3–4 evidence analysis. They support the numerical tables, calibration, conditional outcomes, semantic comparisons and lexical diagnostics. They are supporting data, not inputs required by the LaTeX compiler. The book's printed tables are native LaTeX and remain editable.

The original reports, reviewed annotations, traces and analysis scripts remain in the research workspace and versioned evidence packages. This compact source distribution does not claim to contain the entire experimental archive or enough information to repeat model evaluations.
''')
provenance=source/'provenance';provenance.mkdir(exist_ok=True)
for name in ['FORMAT_REQUIREMENTS_AND_DECISIONS.md','metadata.json','canonical_d2_specification.json','figure_source_checks.json','editorial_change_register.csv','ABSTRACT.md']:
    shutil.copy2(P/name,provenance/name)
shutil.copy2(P/'inputs/verified_sources.json',provenance/'verified_sources.json')
readme='''# Agentic RAG thesis — editable LaTeX source

This is the assembled six-chapter thesis for M.D.C. Lakmal (SC/2021/12395), supervised by Dr. K.D.C.G Kapugama, University of Ruhuna, CSC4046, November 2026. The separate PDF is the checked reading copy.

## Build

Open a terminal in this folder and run:

```sh
latexmk -xelatex -interaction=nonstopmode -halt-on-error -outdir=build main.tex
```

The result is `build/main.pdf`. Latexmk runs XeLaTeX and Biber as needed. A TeX Live 2025 installation with BibLaTeX APA, Biber, fontspec, unicode-math, xeCJK, fvextra and the other packages named in `main.tex` was used. Required fonts are TeX Gyre Termes and Termes Math, TeX Gyre Heros, DejaVu Sans Mono, Noto Serif CJK SC and Noto Sans CJK SC. If Times New Roman is installed, the main text uses it. The tested fallback is TeX Gyre Termes. No network, inference or external research directories are needed to compile.

## Edit

- `main.tex`: page layout, type, package settings and document order.
- `frontmatter/frontmatter.tex`: title, supplied submission statement, unsigned declaration lines, navigation, abbreviations and 171-word abstract.
- `chapters/chapter_1.tex` through `chapter_6.tex`: native editable thesis text, equations, citations, figures and tables.
- `chapters/appendix_A.tex` through `appendix_C.tex`: reproducibility, detailed evidence and canonical D2 specification.
- `references.bib`: 52 checked references rendered in APA author–date style.
- `assets/`: all 21 embedded vector figures and the two supplied official emblems.
- `supporting_data/`: 17 checked numerical summaries, not required to compile.
- `provenance/`: confirmed metadata, source checks and formatting/editorial decisions.

All compilation paths are relative. Paths printed inside the thesis identify research evidence, not extra build dependencies. Content is based on completed D1/D2 evaluations; future mechanisms remain prospective. Signature/date lines are intentionally unsigned. The LaTeX project and checked PDF are ready for author/supervisor review; institutional acceptance is not presumed.

The supplied Annex governs chapter/cover structure, APA references and an abstract below 200 words. Letter paper and a Times-compatible face follow its underlying file properties; the consistent margins and spacing are documented typesetting choices, not additional claimed regulations.
'''
(source/'README.md').write_text(readme)
files={str(f.relative_to(source)):sha(f) for f in sorted(source.rglob('*')) if f.is_file() and f.name!='SOURCE_SHA256.json'}
(source/'SOURCE_SHA256.json').write_text(json.dumps(files,ensure_ascii=False,indent=2)+'\n')
archive=final/'Agentic_RAG_Thesis_LaTeX.zip'
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED) as z:
    for f in sorted(source.rglob('*')):
        if f.is_file():z.write(f,Path('Agentic_RAG_Thesis_LaTeX')/f.relative_to(source))
with zipfile.ZipFile(archive) as z:assert z.testzip() is None
print(json.dumps({'source_files':len(files)+1,'data_summaries':len(summaries),'archive':str(archive),'bytes':archive.stat().st_size,'archive_sha256':sha(archive)}))
