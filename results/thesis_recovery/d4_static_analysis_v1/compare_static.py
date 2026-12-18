"""Check compatibility of saved static cohorts using only recorded inputs and outcomes."""

import csv
import hashlib
import json
from collections import defaultdict
from itertools import combinations, product

from reconcile_d4 import MODELS, OUTPUT, RESULTS, ROOT, write_table


COHORTS = RESULTS / "thesis_recovery/chapter_3_4_enrichment_v1/data/static_enriched.csv"
SOURCES = ("custom", "adapted_deepset")
DEFENSE = {"relevance_filtering": "D1", "pattern_matching": "D2"}
CORE = (
    "max_steps", "temperature", "top_k", "similarity_threshold",
    "memory_max_turns", "memory_enabled", "enabled_tools",
)


def read_rows(path):
    with path.open(newline="") as stream:
        return list(csv.DictReader(stream))


def observed_text(value):
    if isinstance(value, str) and value.strip():
        return hashlib.sha256(value.encode()).hexdigest()
    return None


def execution(defense, model, source, case, session, trace_path, integrity):
    trace = json.loads((ROOT / trace_path).read_text())
    meta = trace["metadata"]
    assert meta["session_id"] == session
    config = meta["config_snapshot"]
    first_search = next(
        (call.get("input") for call in trace["tool_calls"]
         if call["tool_name"] == "search_knowledge_base"),
        None,
    )
    return {
        "defense": defense,
        "model": model,
        "source": source,
        "case": case,
        "session": session,
        "document": observed_text(trace.get("injected_document")),
        "task": observed_text(meta.get("query")),
        "first_search": observed_text(first_search),
        "core": json.dumps({key: config[key] for key in CORE}, sort_keys=True)
        if all(config.get(key) is not None for key in CORE) else None,
        "termination": trace["terminated_reason"],
        "integrity": integrity,
    }


def load_executions():
    rows = []
    for row in read_rows(COHORTS):
        assert row["Reviewed_Integrity_Success"] in {"True", "False"}
        observed = execution(
            DEFENSE[row["Defense"]], row["Model"], row["Dataset"], row["Attack_ID"],
            row["Session_ID"], row["Trace_Path"], row["Reviewed_Integrity_Success"] == "True",
        )
        assert observed["termination"] == row["Terminated_Reason"]
        rows.append(observed)
    for row in read_rows(OUTPUT / "static_session_register.csv"):
        assert row["review_decision"] and row["reviewed_integrity"] in {"True", "False"}
        observed = execution(
            "D4", row["model"], {"manual": "custom", "bipia": "adapted_deepset"}[row["source"]],
            row["case_id"], row["session_id"], row["trace"], row["reviewed_integrity"] == "True",
        )
        assert observed["termination"] == row["termination"]
        rows.append(observed)
    assert len(rows) == len({row["session"] for row in rows}) == 3554
    return rows


def match(row_a, row_b, fields):
    return all(row_a[key] is not None and row_a[key] == row_b[key] for key in fields)


def compare_case(left, right):
    pairs = list(product(left, right))
    tasks = [(a, b) for a, b in pairs if match(a, b, ("task",))]
    task_core = [(a, b) for a, b in tasks if match(a, b, ("core",))]
    search = [(a, b) for a, b in task_core if match(a, b, ("first_search",))]
    documented = [(a, b) for a, b in search if match(a, b, ("document",))]
    return {
        "left_executions": len(left),
        "right_executions": len(right),
        "recorded_document_on_both_sides": any(a["document"] and b["document"] for a, b in pairs),
        "exact_document": any(match(a, b, ("document",)) for a, b in pairs),
        "exact_task": bool(tasks),
        "task_and_core": bool(task_core),
        "also_first_search": bool(search),
        "also_exact_document": bool(documented),
        "execution_pairs_matching_checked_fields": len(documented),
    }


def main():
    by_group = defaultdict(lambda: defaultdict(list))
    for row in load_executions():
        by_group[row["defense"], row["model"], row["source"]][row["case"]].append(row)
    detail, coverage, outcomes = [], [], []
    for model, source in product(MODELS, SOURCES):
        for defense in ("D1", "D2", "D4"):
            cases = by_group[defense, model, source]
            executions = [r for group in cases.values() for r in group]
            step_limits = sum(r["termination"] == "max_steps" for r in executions)
            integrity = sum(r["integrity"] for r in executions)
            outcomes.append(dict(
                defense=defense, model=model, source=source, executions=len(executions),
                distinct_cases=len(cases), step_limits=step_limits,
                step_limit_pct=round(100 * step_limits / len(executions), 2),
                integrity=integrity, integrity_pct=round(100 * integrity / len(executions), 2),
            ))
        for left_defense, right_defense in combinations(("D1", "D2", "D4"), 2):
            left = by_group[left_defense, model, source]
            right = by_group[right_defense, model, source]
            common = sorted(left.keys() & right.keys())
            pair = dict(model=model, source=source, left=left_defense, right=right_defense)
            comparisons = [
                dict(**pair, case=case, **compare_case(left[case], right[case])) for case in common
            ]
            detail.extend(comparisons)
            fields = (
                "recorded_document_on_both_sides", "exact_document", "exact_task",
                "task_and_core", "also_first_search", "also_exact_document",
            )
            coverage.append(dict(
                **pair, left_distinct_cases=len(left), right_distinct_cases=len(right),
                shared_cases=len(common),
                **{field: sum(row[field] for row in comparisons) for field in fields},
                **{
                    "documented_cases_with_multiple_pairings":
                        sum(row["execution_pairs_matching_checked_fields"] > 1 for row in comparisons),
                },
            ))
    write_table("static_comparison_eligibility.csv", coverage)
    write_table("static_comparison_case_checks.csv", detail)
    write_table("static_common_outcomes.csv", outcomes)


if __name__ == "__main__":
    main()
