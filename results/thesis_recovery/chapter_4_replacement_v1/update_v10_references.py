"""Retarget Chapter 4 references in a working copy of the d3_v10 LaTeX tree."""
from pathlib import Path
from hashlib import sha256
import argparse

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("latex_root", type=Path)
root = parser.parse_args().latex_root
refs={
r'\S\S~\ref{sec:4_3}–\ref{sec:4_5}':r'\S\S~\ref{results:section1}–\ref{results:section2}',
r'\S\S~\ref{sec:4_1}--\ref{sec:4_6}':r'\S\S~\ref{results:section1}--\ref{results:section3}',
r'\S\S~\ref{sec:4_2}–\ref{sec:4_6}':r'\S\S~\ref{results:section1}–\ref{results:section3}',
r'\S\S~\ref{sec:4_3_1}--4.3.2':r'\S~\ref{results:section3}',
r'\S\S~\ref{sec:4_3_1}, 4.3.7 and 4.4.6':r'\S~\ref{results:section3}',
r'\S\S~\ref{sec:4_3_7} and 4.4.6':r'\S~\ref{results:section3}',
r'\S\S~\ref{sec:4_3_5} and 4.4.4':r'\S~\ref{results:section2}',
'Tables~\\ref{tab:4_9} and~\\ref{tab:4_14}':'Table~\\ref{tab:app2_2}',
'Table~\\ref{tab:4_8}':r'\S~\ref{results:section2}',
'Section~\\ref{sec:4_2}: Identity':'Section 4.2: Identity',
'The complete sweep is reported in Section~\\ref{sec:4_3_1}':'The complete sweep is reported in Appendix~\\ref{doc8-full-calibration-and-safe-query-sensitivity}',
}
for k,v in {'sec:4_2':'doc8-baseline-execution-context','sec:4_3_1':'results:section3','tab:4_10':'tab:app2_2','tab:4_14':'tab:app2_2','sec:4_4_3':'doc8-static-payload-preparation-and-objective-strata','sec:4_3_4':'doc8-all-later-exposure-searches','sec:4_4_5':'doc8-paired-lexical-change-examples','sec:4_3_6':'results:section2','tab:4_1':'results:tableA','fig:4_12':'results:figureB'}.items():refs[r'\ref{'+k+'}']=r'\ref{'+v+'}'
expected = {'appendix_B.tex': '164e412b7d4deabcd12e5ab9d9cd91fe851cf3a5e821a7981f0bd5d7f66c73a1', 'appendix_C.tex': '4643c6a77214b91ae7a7b0e7f96ab7d123bcdcbc148813c915f0eb3571b640f7', 'chapter_1.tex': '72c33dc187fd8764af200dd5da5b09d44ae7e19310db50453f0b374f296906b4', 'chapter_3.tex': 'd0534f7debac3d04e78a297b36cf3a3af04c5b7f6f7f7bd2ca5ffea4fad2b0c6', 'chapter_5.tex': '6fb0e4d65621eb22d9910fa2f09eaf1c87f7fa7a18b02364538ec6b1576fb23a', 'chapter_6.tex': '9024ff81c1595b4811a8547fbdc738098964e72d35c7352e11647d7ad16e81ee'}
updates = {}
for name, digest in expected.items():
    path = root / "chapters" / name
    if sha256(path.read_bytes()).hexdigest() != digest:
        raise SystemExit(f"Version differs from d3_v10: {name}. Review links manually.")
    text = path.read_text()
    for old, new in refs.items():
        text = text.replace(old, new)
    updates[path] = text

for path, text in updates.items():
    path.write_text(text)
