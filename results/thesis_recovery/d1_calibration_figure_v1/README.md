# D1 empirical calibration figure

14 November 2026. Three panels: empirical cumulative distributions of 250 best-clean and 50 maximum attack-pool scores; query-level threshold rates; calibration criterion and tied maxima. All eleven sweep rows verified from saved scores. No simulated observations, density smoothing, model calls or reruns.

Exports: d1_calibration.png (400 dpi, 3600 × 5200), d1_calibration.pdf and d1_calibration.svg (vector), preview.png. build_figure.py reproduces the figure; source_manifest.json records input hashes; validation.json records checks. Visually inspected and adjusted legend placement to avoid data overlap.

The older scripts/plot_threshold_calibration.py uses generated normal samples for its distribution panel, despite empirical labels. That figure is superseded for thesis use, not deleted. This replacement uses the actual saved distributions. The full 250-query calibration set mixes safe and contrast categories; no all-benign FPR claim is made. Lines between tested thresholds guide the eye, not evidence of additional tested settings.
