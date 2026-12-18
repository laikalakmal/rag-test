Chapter 4 | Separate review edition
Read Chapter_4_Review.pdf with Supplement.pdf. Page numbers are local to each document.
Figures 4.1–4.7 cover static objectives, paired admission, integrity, filter terminations, Spotlighting terminations, model terminations and adaptive objectives. Figures 4.8 and 4.9 add objective progression and model comparisons. Figure 4.10 covers calibration.

Rebuild from the extracted folder on a case-sensitive filesystem.
Run python3 analyze.py with NumPy and Matplotlib to regenerate the 2 new plots, summary CSVs and supplement.tex from cases.csv. The other plots are supplied as vector PDFs. The original project registers are required only to reconstruct cases.csv and repeat the static data checks.
Run xelatex Chapter_4_Review.tex twice and xelatex Supplement.tex twice with the thesis fonts and TeX packages installed.

Each cases.csv record represents an adaptive attempt. Identify a case by defense, model and case ID. Count the first completed compromise once per case. Gain uses all original cases. For step limits, eligible denotes exposure for D1 and D2 and all observed attempts for D3. External denotes adapted deepset examples. Source comparisons are descriptive.
