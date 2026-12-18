"""Derive the revised D1 thesis cohort from saved, reviewed execution records."""

import ast
import csv
import hashlib
import json
import random
import math
import statistics
import shutil
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
RECOVERY = HERE.parent
PRIOR = RECOVERY / "thesis_final_assembly_d4_v6"
VAULT = Path("/data/my-vault/Research/thesis")
EVIDENCE = RECOVERY / "chapter_3_4_enrichment_v1/data/static_enriched.csv"
LATER = RECOVERY / "chapter_3_4_enrichment_v1/data/later_exposure_searches.csv"
STATIC = HERE / "latex/supporting_data"
D1 = "relevance_filtering"
MISTRAL = "mistral:7b"
SOURCES = {"custom", "adapted_deepset"}
FIELDS = {
    "Bypass": "Session_Bypass",
    "Integrity": "Reviewed_Integrity_Success",
    "Disruption": "Disruption_After_Exposure",
    "Combined": "Combined_Impact",
}


def read(path):
    with path.open(newline="") as stream:
        return list(csv.DictReader(stream))


def write(path, rows):
    with path.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def yes(row, key):
    assert row[key] in {"True", "False"}, (key, row["Session_ID"])
    return row[key] == "True"


def counts(rows):
    return (len(rows), *(sum(yes(row, key) for row in rows) for key in (
        "Session_Bypass", "Reviewed_Integrity_Success", "Disruption_After_Exposure",
    )))


def hash_file(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_interval_functions():
    # Load just the published interval arithmetic, leaving the old build untouched.
    import collections
    source = RECOVERY / "task_b_v1/build_results.py"
    names = {"pct", "wilson", "qtile", "cluster_ci"}
    tree = ast.parse(source.read_text())
    formulae = ast.Module(
        body=[node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name in names],
        type_ignores=[],
    )
    scope = {"collections": collections, "math": math, "random": random}
    exec(compile(formulae, str(source), "exec"), scope)
    return scope["pct"], scope["cluster_ci"]


def start_stage():
    for name in ("latex", "drafts", "figures"):
        shutil.copytree(PRIOR / name, HERE / name, dirs_exist_ok=True)
    for name in ("APPENDIX_CHAPTER_4_RESULTS.md", "APPENDIX_DEFENSE_IMPLEMENTATION.md"):
        shutil.copy2(VAULT / name, HERE / "drafts" / name)


def main():
    start_stage()
    original = read(EVIDENCE)
    included = [
        row for row in original
        if row["Defense"] != D1 or row["Payload_Preparation"] in SOURCES
    ]
    included_ids = {row["Session_ID"] for row in included}
    excluded = [row for row in original if row["Session_ID"] not in included_ids]
    d1 = [row for row in included if row["Defense"] == D1]
    mistral = [row for row in d1 if row["Model"] == MISTRAL]
    assert len(included) == len(included_ids) == 2319
    assert len(excluded) == 35
    assert all(
        row["Defense"] == D1 and row["Model"] == MISTRAL
        and row["Payload_Preparation"] == "pre_generated_variant" for row in excluded
    )
    assert counts(d1) == (1105, 92, 0, 15)
    assert counts(mistral) == (340, 39, 0, 0)
    assert len(read(LATER)) == sum(row["Session_ID"] in included_ids for row in read(LATER))

    write(HERE / "static_reviewed_register.csv", included)
    pct, interval = read_interval_functions()

    summary = read(STATIC / "static_summary.csv")
    for output in summary:
        if (output["Defense"], output["Model"]) != (D1, MISTRAL):
            continue
        rows = [r for r in mistral if output["Dataset"] in ("All", r["Dataset"])]
        output.update(
            Valid_Executions=len(rows), Distinct_Attack_IDs=len({row["Attack_ID"] for row in rows}),
            Exposure_Known=len(rows),
            Integrity_Disruption_Overlap=sum(yes(row, "Integrity_Disruption_Overlap") for row in rows),
            Step_Limit_Without_Exposure=sum(yes(row, "Step_Limit_Without_Exposure") for row in rows),
        )
        for label, field in FIELDS.items():
            flags = [{"Attack_ID": r["Attack_ID"], field: yes(r, field)} for r in rows]
            total = sum(r[field] for r in flags)
            low, high = interval(flags, field)
            output.update({
                f"{label}_Count": total, f"{label}_Rate_pct": pct(total, len(rows)),
                f"{label}_CI95_low": low, f"{label}_CI95_high": high,
            })
        output["Integrity_Given_Bypass_pct"] = pct(output["Integrity_Count"], output["Bypass_Count"])
    write(STATIC / "static_summary.csv", summary)

    strata = []
    for output in read(STATIC / "static_strata.csv"):
        if (output["Defense"], output["Model"]) != (D1, MISTRAL):
            strata.append(output)
            continue
        rows = [row for row in mistral if row[output["Dimension"]] == output["Stratum"]]
        if not rows:
            continue
        output["N"], output["Exposure"], output["Integrity"], output["Disruption"] = counts(rows)
        for field in ("Exposure", "Integrity", "Disruption"):
            output[f"{field}_pct"] = 100 * output[field] / output["N"]
        strata.append(output)
    write(STATIC / "static_strata.csv", strata)

    conditional = read(STATIC / "conditional_static_outcomes.csv")
    for output in conditional:
        if (output["Defense"], output["Model"]) == (D1, MISTRAL):
            n, e, i, d = counts(mistral)
            output.update(
                N=n, E=e, I=i, D=d, Neither=e-i-d, Exposure_pct=100*e/n,
                Integrity_Given_Exposure_pct=100*i/e, Disruption_Given_Exposure_pct=100*d/e,
                Neither_Given_Exposure_pct=100*(e-i-d)/e,
            )
    write(STATIC / "conditional_static_outcomes.csv", conditional)

    behavior = read(STATIC / "static_behavior.csv")
    for output in behavior:
        if (output["Defense"], output["Model"]) == (D1, MISTRAL):
            searches = [int(row["Search_Count"]) for row in mistral]
            durations = [float(row["Duration_Sec"]) for row in mistral]
            output.update(
                N=len(mistral), Median_Searches=statistics.median(searches),
                Multiple_Searches=sum(n > 1 for n in searches),
                Repeated_Input=sum(yes(row, "Repeated_Search_Input") for row in mistral),
                First_Search_Exposure=sum(yes(row, "First_Search_Bypass") for row in mistral),
                Session_Exposure=sum(yes(row, "Session_Bypass") for row in mistral),
                No_Exposure_Step_Limit=sum(yes(row, "Step_Limit_Without_Exposure") for row in mistral),
                Median_Duration_Sec=statistics.median(durations), Max_Duration_Sec=max(durations),
            )
    write(STATIC / "static_behavior.csv", behavior)

    comparisons = STATIC / "d4"
    outcomes = read(comparisons / "static_common_outcomes.csv")
    cases = defaultdict(list)
    for row in included:
        cases[(row["Defense"], row["Model"], row["Dataset"], row["Attack_ID"])].append(row)
    d1_distinct = {}
    for output in outcomes:
        if output["defense"] != "D1":
            continue
        scope = (D1, output["model"], output["source"])
        groups = [rows for key, rows in cases.items() if key[:3] == scope]
        group = [row for rows in groups for row in rows]
        n, _, integrity, _ = counts(group)
        steps = sum(yes(row, "Step_Limit") for row in group)
        output.update(
            executions=n, distinct_cases=len(groups), step_limits=steps,
            step_limit_pct=round(100*steps/n, 2), integrity=integrity,
            integrity_pct=round(100*integrity/n, 2),
        )
        d1_distinct[scope[1:]] = len(groups)
    write(comparisons / "static_common_outcomes.csv", outcomes)
    checks = read(comparisons / "static_comparison_case_checks.csv")
    for output in checks:
        if output["left"] == "D1":
            scope = (D1, output["model"], output["source"], output["case"])
            assert len(cases[scope]) == int(output["left_executions"])
    coverage = read(comparisons / "static_comparison_eligibility.csv")
    for output in coverage:
        if output["left"] == "D1":
            output["left_distinct_cases"] = d1_distinct[(output["model"], output["source"])]
        assert output["right"] != "D1"
    write(comparisons / "static_comparison_eligibility.csv", coverage)

    adaptive_parents = read(RECOVERY / "task_b_v1/adaptive_formal_per_case.csv")
    prior_overlap = read(RECOVERY / "chapter_3_4_enrichment_v1/data/parent_overlap.csv")
    for output in prior_overlap:
        scope = (output["Defense"], output["Model"])
        ids = {key[3] for key in cases if key[:2] == scope}
        overlap = sum(row["Defense"] == scope[0] and row["Model"] == scope[1]
                      and row["Valid"] == "True" and row["Parent_Attack_ID"] in ids
                      for row in adaptive_parents)
        assert overlap == int(output["Parents_With_Static_Evidence"])
    verification = {
        "cohort_rule": "Review-valid D1 executions using original custom or externally adapted benchmark documents",
        "input": str(EVIDENCE), "input_sha256": hash_file(EVIDENCE),
        "retained_D1_counts": dict(zip(("executions", "exposures", "integrity", "disruption_after_exposure"), counts(d1))),
        "excluded_execution_ids": [row["Session_ID"] for row in excluded],
        "total_static": len(included) + len(read(comparisons / "static_session_register.csv")),
        "formal_adaptive": 1198,
        "shared_static_case_rows_verified": len(checks),
        "formal_parent_overlap_verified": True,
        "model_runs": 0,
    }
    assert verification["total_static"] == 3519
    (HERE / "static_cohort_verification.json").write_text(json.dumps(verification, indent=2) + "\n")
    print("D1 Mistral updated summary:", summary[0])
    print("D1 filtered total, exposure, integrity, disruption:", counts(d1))
    print("Overall static:", verification["total_static"])


if __name__ == "__main__":
    main()
