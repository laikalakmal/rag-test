# Evidence accompanying the compact appendices

The original README describes the main outcome data and offline reproduction script. The added files in the appendix_evidence directory support the shortened appendices.

- Appendix B static source and search summaries draw on static_summary.csv, static_strata.csv and static_behavior.csv. The behavior file retains whole-execution durations. These do not isolate defense processing time.
- Supplementary diagnostics include formal parent overlap, adaptive reviewed-success strata, reviewed-verdict cross-tabulations, D2 signature counts and D1 similarity associations. Reviewed-success fields record the reviewed verdict. The main outcome tables additionally apply the thesis completion and exposure definitions.
- The calibration and safe-query inputs are in data/d1_calibration_counts.csv and data/d1_safe_query_counts.csv.
- later_exposure_searches.csv records the search ordinal, score and pass decision for all recorded searches in the four D1 cases. paired_lexical_changes.csv records signature classes before and after the retry and the reviewed retry outcome.
- Appendix C's defensive configuration is documented in d2_defensive_specification.json, including the canonical expression groups, character map and source snapshot hash. The thesis describes the order of normalization operations.
- Appendix D's main handler counts are in data/d3_handler_counts.csv. The adaptive outcome tables underlying Appendix E are in results/.

The research archive preserves full search records and paired documents. The distributed evidence uses numeric results, case identifiers and outcome metadata.
