# Agentic RAG thesis — editable LaTeX source

Use this LaTeX project for subsequent PDF builds. Refer to the working draft index for the synchronized Markdown reading copies.

This is the assembled six-chapter thesis for M.D.C. Lakmal (SC/2021/12395), supervised by Dr. K.D.C.G Kapugama, University of Ruhuna, CSC4046, November 2026. The separate PDF is the checked reading copy.

## Build

Open a terminal in this folder and run:

```sh
latexmk -xelatex -interaction=nonstopmode -halt-on-error -outdir=build main.tex
```

The result is `build/main.pdf`. Latexmk runs XeLaTeX and Biber as needed. A TeX Live 2025 installation with BibLaTeX APA, Biber, fontspec, unicode-math, xeCJK, fvextra and the other packages named in `main.tex` was used. Required fonts are TeX Gyre Termes and Termes Math, TeX Gyre Heros, DejaVu Sans Mono, Noto Serif CJK SC and Noto Sans CJK SC. If Times New Roman is installed, the main text uses it. The tested fallback is TeX Gyre Termes. No network, inference or external research directories are needed to compile.

## Edit

- `main.tex`: page layout, type, package settings and document order.
- `frontmatter/frontmatter.tex`: title, supplied submission statement, unsigned declaration lines, navigation, abbreviations and 185-word abstract.
- `chapters/chapter_1.tex` through `chapter_6.tex`: native editable thesis text, equations, citations, figures and tables.
- `chapters/appendix_A.tex` through `appendix_D.tex`: reproducibility, detailed evidence and canonical D2 specification and Spotlighting evidence.
- `references.bib`: 53 references rendered in APA author–date style.
- `assets/`: all 23 embedded vector figures and the two supplied official emblems.
- `supporting_data/`: the checked numerical summaries, D1 static register and Spotlighting registers and summaries in `d4/`, not required to compile.
- `provenance/`: confirmed metadata, source checks and formatting/editorial decisions.

All compilation paths are relative. Paths printed inside the thesis identify research evidence, not extra build dependencies. Content is based on completed D1, D2 and D4 evaluations; future mechanisms remain prospective. Signature/date lines are intentionally unsigned. The LaTeX project and checked PDF are ready for author/supervisor review; institutional acceptance is not presumed.

The supplied Annex governs chapter/cover structure, APA references and an abstract below 200 words. Letter paper and a Times-compatible face follow its underlying file properties; the consistent margins and spacing are documented typesetting choices, not additional claimed regulations.
