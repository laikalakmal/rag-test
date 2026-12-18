# Agentic RAG thesis supplementary materials

This package accompanies M. D. C. Lakmal's undergraduate thesis, *Evaluating Adaptive Prompt Injection Attacks and Defense Mechanisms in Agentic RAG Systems*, University of Ruhuna, 2026. It contains derived evidence for relevance filtering (D1), normalized pattern matching (D2), and Spotlighting (D3).

The records cover 3,519 eligible static executions and 1,198 eligible adaptive cases across four local model configurations. The adaptive cases comprise 2,353 executed attempts, including 1,155 retries. The package also contains calibration and benign passage-handling counts, plus a register of 12 illustrative cases. Originals are retained in the research archive.

## Reproduce the tables

Run the script with Python 3 from the extracted directory.

    python3 scripts/reproduce.py

The script rebuilds the seven CSVs in [results](results/). To write to a different directory, use:

    python3 scripts/reproduce.py --output /path/to/output

The analysis uses the Python standard library and the CSV files provided here. It requires neither a running model nor access to the original research workspace. The script derives results from saved classifications. Reproducing the original evaluation or reassessing reviewer judgments would require the original research records.

[Data dictionary](DATA_DICTIONARY.md) describes the inputs, denominators and generated outputs. When citing this material, use the release tag associated with the thesis.
