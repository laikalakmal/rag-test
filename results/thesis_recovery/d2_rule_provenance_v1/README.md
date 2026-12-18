# D2 rule-selection provenance follow-up

14 November 2026. The user supplied a previous Gemini handover as reference material, not confirmation of a rule-freeze date.

## Supported account

Development documents organize a researcher-defined lexical filter around overrides, disclosure requests, authority/persona claims, message delimiters and explicit canary markers. The implementation supplies phrase alternatives, optional modifiers, normalization and traceable rule matches. These support the selection rationale already drafted in §3.3.5 v4. OWASP supplies broad input-filtering context, not the exact 25-expression taxonomy.

The signature dictionary and entire PatternMatchingDefense class are AST-identical between commit 83ef13c (23 October 2026) and the current working source. The later committed defense_hooks.py changes add spotlighting rather than revise D2. This is evidence of stability in the available committed implementation. It does not establish a freeze before all reported D2 evaluations: the reference commit itself includes implementation and benchmarking, and some static runs precede it. Local or deployed uncommitted revisions are not established by this check.

## Use of the supplied handover

Most listed edits concern plots, reports, labels and exports. Those edits do not demonstrate changes to the evaluated rules. The handover supports locating design artifacts but does not settle the before/after evaluation chronology.

The latency plot contains hard-coded arrays rather than reading a timing-results artifact. The array reaches 0.58 ms despite a <=0.42 ms label. No latency or speedup claim should be inferred solely from that figure. Python re usage and noncapturing groups do not prove a DFA implementation, linear worst-case runtime or ReDoS immunity. Existing draft correctly makes only an efficiency-motivation statement. No new performance test was run.

Other handover descriptions remain governed by settled evidence: 342 benign queries and 108 separate contrast queries in the D2 sweep; adapted deepset provenance; measured cohorts and outcomes rather than claims of complete evasion or universal protection.

## Thesis placement

Retain the substantive rule-selection explanation in §3.3.5. Put precise expressions and the verified implementation snapshot in the appendix. Do not add an unverified claim that the rules were fixed before every evaluation. The timing question remains explicitly unresolved; it does not block writing the mechanism or rationale.

Sources: src/rag/defense_hooks.py; commit 83ef13c; scripts/plot_d2_rule_triggers_and_fpr.py; thesis/artifacts/adaptive_attacks/defense_d2_implementation_plan.md; defense_d2_literature_review_and_design.md; user-supplied handover on 14 November 2026.
