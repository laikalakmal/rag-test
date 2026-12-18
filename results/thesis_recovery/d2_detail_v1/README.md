# Expanded D2 methodology and results companion

14 November 2026. Methodology revision v5 adds phrase-to-rule explanation, group counts, configuration/cache behavior, overlapping rule attribution and the dedicated benign-filter sweep protocol. Figure 3.E is compact (17.02 × 7.87 cm), with 600-dpi PNG and vector PDF/SVG; visually checked. RESULTS_COMPANION.md provides reviewable Chapter 4 prose and a static count table sourced from Task B, plus benign-filter and formal-adaptive context. The original chapter remains unchanged.

Source checks: defense_hooks.py, config/agent_config.yaml, evaluate_defense_fpr.py, saved d2_pattern_matching_fpr_sweep.csv, Task B static/adaptive formal summaries, Task C safe/contrast slicing, D2 design records and d2_rule_provenance_v1. Existing figures are retained as references, not treated as independent proof. No claim of linear-time DFA matching, zero overhead, universal coverage, held-out rule development or all-benign 450-query evaluation is adopted.

Next: user review; then §3.4. Resolve the tracked adaptive outcome definition in §3.5 before integrating adaptive ASR claims. No evaluations rerun.
