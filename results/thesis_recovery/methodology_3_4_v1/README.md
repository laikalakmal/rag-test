# Methodology §3.4 — protocol review draft

14 November 2026. Seven subsections cover threat capabilities, controlled delivery, formal benchmark construction, initial generation, feedback, second-round mutation and formal-run/review provenance. Figure 3.F is a compact 17.02 × 8.13 cm workflow, exported as 600-dpi PNG and vector PDF/SVG and visually inspected.

## Evidence checks

verify_protocol.py reads the seed benchmark, Task B case inventory and all eight formal reviewed reports without importing the agent or contacting services. All 800 records obey the original-judge stopping rule; 798 are review-valid under existing exclusions. Paired D1/D2 initial documents and queries match for every model. protocol_coverage.csv preserves run-specific judge/mutator labels and executed second-round counts. validation.json records seed category/technique distributions and generation rounds; source_manifest.json records hashes.

## Important distinctions incorporated

- Initial generation uses up to two attempts; target evaluation has at most two rounds; second-round mutation permits up to three candidates in the available source. Provider retries are not attack rounds.
- Two saved initial documents fall below the 0.40 target, consistent with a best-candidate fallback. The draft therefore uses target, not an unconditional benchmark acceptance guarantee.
- Initial attack framing is not automatically the final technique after feedback mutation.
- Automated verdicts governed execution; later human review did not retroactively change the stopping sequence.
- Current source includes later D4-specific guidance and termination fields absent from some formal D1/D2 reports. The draft restricts empirical scope to D1/D2 and does not project those newer fields into older records.
- Code describes prompt contents and supported fallback behavior. A full per-request API/model trace is not claimed from report-level labels.
- The helper resets sessions between rounds. Forced rank-one injection tests the screening boundary rather than natural corpus retrieval probability.

## Next step

Review this draft, then §3.5: operational outcome definitions, static session exposure versus adaptive recorded bypass, reviewed success versus integrity and disruption, denominators and uncertainty. I15 remains an explicit definition task rather than a request for broad human re-review. No new experiment is needed for this writing step.
