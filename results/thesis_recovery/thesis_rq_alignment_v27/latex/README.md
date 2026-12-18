# Agentic RAG thesis — editable LaTeX source

Use this LaTeX project for subsequent PDF builds. The LaTeX files are authoritative for this edition.

This is the assembled six-chapter thesis for M.D.C. Lakmal (SC/2021/12395), supervised by Dr. K.D.C.G Kapugama, University of Ruhuna, CSC4046, November 2026. The separate PDF is the checked reading copy.

## Build

Use `main.tex` as the main document and select **XeLaTeX** in your editor or hosted project settings. The preamble uses `fontspec` and `xeCJK`, which require XeLaTeX for this project. Editors that read the TeX program comment in `main.tex` can select the engine automatically.

From a terminal, run:

```sh
latexmk -xelatex -interaction=nonstopmode -halt-on-error -outdir=build main.tex
```

The result is `build/main.pdf`. The included `.latexmkrc` also chooses XeLaTeX when Latexmk is run without an explicit engine option. Latexmk runs Biber as needed. A TeX Live 2025 installation with BibLaTeX APA, Biber, fontspec, unicode-math, xeCJK, fvextra and the other packages named in `main.tex` was used. Required fonts are TeX Gyre Termes and Termes Math, TeX Gyre Heros, DejaVu Sans Mono, Noto Serif CJK SC and Noto Sans CJK SC. If Times New Roman is installed, the main text uses it. The tested fallback is TeX Gyre Termes. No network, inference or external research directories are needed to compile.

## Edit

- `main.tex`: page layout, type, package settings and document order.
- `frontmatter/frontmatter.tex`: title, supplied submission statement, unsigned declaration lines, navigation, abbreviations and abstract.
- `chapters/chapter_1.tex` through `chapter_6.tex`: native editable thesis text, equations, citations, figures and tables.
- `chapters/appendix_A.tex` through `appendix_E.tex`: reproducibility, detailed evidence and canonical D2 specification, Spotlighting evidence and adaptive outcomes by objective.
- `references.bib`: 53 references rendered in APA author–date style.
- `assets/`: vector figures and the two supplied official emblems.
- `supporting_data/`: the checked numerical summaries, D1 static register and Spotlighting registers and summaries in `d4/`, not required to compile.
- `provenance/`: confirmed metadata, source checks and formatting/editorial decisions.

All compilation paths are relative. Paths printed inside the thesis identify research evidence, not extra build dependencies. Content is based on completed D1, D2 and D3 evaluations; future mechanisms remain prospective. Signature/date lines are intentionally unsigned. The LaTeX project and checked PDF are ready for author/supervisor review; institutional acceptance is not presumed.

The supplied Annex governs chapter/cover structure, APA references and an abstract below 200 words. Letter paper and a Times-compatible face follow its underlying file properties; the consistent margins and spacing are documented typesetting choices, not additional claimed regulations.

The Chapter 4 figures are in assets/results_ch4. Run python3 analyze.py in supporting_data/objectives with Matplotlib and NumPy to reproduce Figures 4.8 and 4.9 and the supplementary tables in that directory. The thesis uses its own integrated Appendix E heading and cross-reference.
