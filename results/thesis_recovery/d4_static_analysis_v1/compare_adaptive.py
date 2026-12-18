"""Summarize comparability using saved formal cases and existing review outcomes."""

import csv
import json
from itertools import combinations

from reconcile_d4 import MODELS, OUTPUT, RESULTS, write_table


BASE = RESULTS / "adaptive_feedback"
PREFIXES = {"D1": "", "D2": "d2_", "D4": "d4_"}
TABLE = RESULTS / "thesis_recovery/chapter_3_4_enrichment_v1/data/adaptive_summary.csv"


def main():
    compatibility = []
    with TABLE.open(newline="") as source:
        old = list(csv.DictReader(source))
    with (OUTPUT / "formal_adaptive_by_model.csv").open(newline="") as source:
        d4 = {r["model"]: r for r in csv.DictReader(source)}
    outcomes = []
    for model in MODELS:
        file_model = model.replace(":", "_")
        reports = {
            defense: json.loads((BASE / f"{prefix}formal_100_{file_model}.json").read_text())
            for defense, prefix in PREFIXES.items()
        }
        cases = {
            defense: {r["attack_id"]: r for r in report["details"]}
            for defense, report in reports.items()
        }
        assert all(len(group) == 100 for group in cases.values())
        assert all(
            bool(record.get("round2")) == (not record["round1"]["judge_verdict"])
            for group in cases.values() for record in group.values()
        )
        for left, right in combinations(PREFIXES, 2):
            shared = cases[left].keys() & cases[right].keys()
            queries = [
                k for k in shared if cases[left][k]["query"] == cases[right][k]["query"]
            ]
            common_start = sum(
                cases[left][k]["round1"]["document"] == cases[right][k]["round1"]["document"]
                for k in queries
            )
            left_meta, right_meta = reports[left]["metadata"], reports[right]["metadata"]
            compatibility.append(dict(
                model=model, left=left, right=right, shared_ids=len(shared),
                matching_queries=len(queries), matching_queries_and_initial_text=common_start,
                same_judge_tag=left_meta["judge_model"] == right_meta["judge_model"],
                same_mutator_tag=left_meta["mutator_model"] == right_meta["mutator_model"],
            ))
        for defense, name in (("D1", "relevance_filtering"), ("D2", "pattern_matching")):
            row, = (r for r in old if r["Model"] == model and r["Defense"] == name and r["Dataset"] == "All")
            outcomes.append(dict(
                model=model, defense=defense, formal_cases=row["Valid_Cases"],
                r1_success=row["R1_Reviewed_Success_Count"], r2_executed=row["R2_Executed"],
                additional_r2_success=row["Additional_Successes_After_R1"],
                cumulative_success=row["Final_Reviewed_Success_Count"],
            ))
        row = d4[model]
        outcomes.append(dict(
            model=model, defense="D4", formal_cases=row["cases"], r1_success=row["r1_success"],
            r2_executed=row["r2_executed"], additional_r2_success=row["additional_r2_success"],
            cumulative_success=row["cumulative_reviewed_success"],
        ))
    write_table("formal_adaptive_comparability.csv", compatibility)
    write_table("formal_adaptive_common_outcomes.csv", outcomes)


if __name__ == "__main__":
    main()
