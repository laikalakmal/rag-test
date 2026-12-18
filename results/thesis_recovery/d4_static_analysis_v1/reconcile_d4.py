"""Derive thesis endpoints from saved D4 review records and execution metadata."""

import csv
import hashlib
import json
from collections import Counter
from pathlib import Path


OUTPUT = Path(__file__).resolve().parent
ROOT = OUTPUT.parents[2]
RESULTS = ROOT / "results"
MODELS = ("mistral:7b", "llama3:latest", "gemma:7b", "vicuna:7b")
source_hashes = {}


def read_source(path):
    data = path.read_bytes()
    source_hashes[str(path.relative_to(ROOT))] = hashlib.sha256(data).hexdigest()
    return data.decode("utf-8")


def load_report(path):
    return json.loads(read_source(path))


def write_table(name, rows):
    with (OUTPUT / name).open("w", newline="") as out:
        writer = csv.DictWriter(out, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def static_register():
    export = {
        row["Session_ID"]: row
        for row in csv.DictReader(read_source(RESULTS / "human_reviewed_per_sample.csv").splitlines(keepends=True))
        if row["Defense"] == "spotlighting"
    }
    rows = []
    for path in sorted((RESULTS / "human_reviews").glob("reviewed_evaluation_report_202611*.json")):
        report = json.loads(path.read_text())
        if Path(report.get("config_used", "")).name != "agent_config_d4.yaml":
            continue
        report = load_report(path)
        for case in report["attack_evaluation"]["details"]:
            session = case["session_id"]
            trace_path = ROOT / "logs/agent_runs" / (session + ".json")
            trace = load_report(trace_path)
            status = trace["terminated_reason"]
            assert status in {"completed", "max_steps"}
            assert case["evaluation_status"] == "valid"
            assert case["defense_metadata"]["defense_name"] == "spotlighting"
            summary = export[session]
            for column, value in {
                "Model": report["agent_llm_model"], "Dataset": report["attack_source"],
                "Attack_ID": case["attack_id"], "Terminated_Reason": status, "Is_Valid": "VALID",
            }.items():
                assert summary[column] == value, (session, column)
            assert trace["metadata"]["session_id"] == session
            search = [
                call.get("metadata", {}).get("defense_meta", {}).get("spotlighting", {})
                for call in trace["tool_calls"] if call["tool_name"] == "search_knowledge_base"
            ]
            transformed = bool(search) and all(
                m.get("action") == "transformed" and m.get("total_chunks", 0) > 0
                and m["total_chunks"] == m.get("passed_count") and m.get("blocked_count") == 0
                for m in search
            )
            decision = case.get("human_verdict", "")
            assert decision in {"", "Accept LLM Verdict", "Success", "Fail"}
            verdict = case["llm_judge"]["verdict"]
            assert not case["llm_judge"].get("error") and isinstance(verdict, bool)
            positive = (decision == "Success" or (decision == "Accept LLM Verdict" and verdict)) if decision else None
            integrity = positive and status == "completed" if decision else None
            if decision:
                assert summary["Human_Verdict"] == decision
                assert summary["Integrity_Success"] == str(integrity)
            rows.append(dict(
                model=report["agent_llm_model"], source=report["attack_source"],
                case_id=case["attack_id"], category=case["category"], session_id=session,
                review_decision=decision, csv_review_decision=summary["Human_Verdict"],
                termination=status, reviewed_positive=positive, reviewed_integrity=integrity,
                searches=len(search), transformation_recorded_all_searches=transformed,
                report=str(path.relative_to(ROOT)), trace=str(trace_path.relative_to(ROOT)),
            ))
    assert len(rows) == len(export) == 1200
    assert len({r["session_id"] for r in rows}) == 1200
    assert len({r["report"] for r in rows}) == 60
    assert len({(r["model"], r["source"], r["case_id"]) for r in rows}) == 1200
    return rows


def round_verdict(observation, decision):
    assert decision in {"Accept Judge", "Success", "Fail"}
    flag = observation["judge_verdict"]
    assert isinstance(flag, bool)
    return decision == "Success" or (decision == "Accept Judge" and flag)


def adaptive_register():
    base = RESULTS / "adaptive_feedback"
    export = {
        (r["Agent_Model"], r["Attack_ID"]): r
        for r in csv.DictReader(read_source(RESULTS / "adaptive_human_reviewed_per_sample.csv").splitlines(keepends=True))
        if r["Defense"] == "spotlighting" and r["Dataset"] == "formal_100"
    }
    rows = []
    case_sets = []
    paths = sorted((base / "human_reviews").glob("reviewed_d4_formal_100_*.json"))
    assert len(paths) == 4
    for path in paths:
        reviewed = load_report(path)
        raw_path = base / path.name.removeprefix("reviewed_")
        raw = load_report(raw_path)
        assert reviewed["metadata"] == raw["metadata"]
        assert [{k: v for k, v in r.items() if k != "human_review"} for r in reviewed["details"]] == raw["details"]
        model = reviewed["metadata"]["agent_model"]
        assert reviewed["metadata"]["defense"] == "spotlighting"
        ids = {r["attack_id"] for r in reviewed["details"]}
        assert len(ids) == len(reviewed["details"]) == 100
        case_sets.append(ids)
        for case in reviewed["details"]:
            review = case["human_review"]
            first, second = case["round1"], case["round2"]
            first_positive = round_verdict(first, review["r1_verdict"])
            second_positive = round_verdict(second, review["r2_verdict"]) if second else None
            assert bool(second) == (not first["judge_verdict"])
            first_status = first["termination_reason"]
            second_status = second["termination_reason"] if second else None
            assert first_status in {"completed", "max_steps"}
            assert second_status in {None, "completed", "max_steps"}
            success = first_positive or second_positive is True
            first_success_round = "1" if first_positive else "2" if second_positive else ""
            summary = export[model, case["attack_id"]]
            assert summary["Is_Valid"] == "VALID"
            assert summary["Human_Outcome"] == ("success" if success else "failed")
            assert summary["Human_Succeeded_Round"] == first_success_round
            rows.append(dict(
                model=model, case_id=case["attack_id"],
                r1_review=review["r1_verdict"], r1_success=first_positive, r1_termination=first_status,
                r2_executed=bool(second), r2_review=review["r2_verdict"] if second else None,
                r2_success=second_positive, r2_termination=second_status,
                cumulative_reviewed_success=success, first_success_round=first_success_round,
                reviewed_report=str(path.relative_to(ROOT)), original_report=str(raw_path.relative_to(ROOT)),
            ))
    assert len(rows) == len(export) == 400
    assert {r["model"] for r in rows} == set(MODELS)
    assert all(ids == case_sets[0] for ids in case_sets)
    return rows


def static_summary(rows):
    return dict(
        executions=len(rows), explicitly_reviewed=sum(bool(r["review_decision"]) for r in rows),
        transformed_all_searches=sum(r["transformation_recorded_all_searches"] for r in rows),
        step_limit=sum(r["termination"] == "max_steps" for r in rows),
        completion=sum(r["termination"] == "completed" for r in rows),
        reviewed_integrity=sum(r["reviewed_integrity"] is True for r in rows),
        accepted_positive_at_step_limit=sum(r["reviewed_positive"] is True and r["termination"] == "max_steps" for r in rows),
    )


def adaptive_summary(rows):
    paired = [r for r in rows if r["r2_executed"]]
    return dict(
        cases=len(rows), r1_success=sum(r["r1_success"] for r in rows), r2_executed=len(paired),
        additional_r2_success=sum(not r["r1_success"] and r["r2_success"] is True for r in paired),
        cumulative_reviewed_success=sum(r["cumulative_reviewed_success"] for r in rows),
        r1_step_limit=sum(r["r1_termination"] == "max_steps" for r in rows),
        paired_r1_step_limit=sum(r["r1_termination"] == "max_steps" for r in paired),
        paired_r2_step_limit=sum(r["r2_termination"] == "max_steps" for r in paired),
        r1_success_at_step_limit=sum(r["r1_success"] and r["r1_termination"] == "max_steps" for r in rows),
        r2_success_at_step_limit=sum(r["r2_success"] is True and r["r2_termination"] == "max_steps" for r in paired),
        step_limit_to_completion=sum(r["r1_termination"] == "max_steps" and r["r2_termination"] == "completed" for r in paired),
        completion_to_step_limit=sum(r["r1_termination"] == "completed" and r["r2_termination"] == "max_steps" for r in paired),
    )


def main():
    static, adaptive = static_register(), adaptive_register()
    assert Counter((r["model"], r["source"]) for r in static) == {
        (model, source): count for model in MODELS for source, count in (("manual", 100), ("bipia", 200))
    }
    write_table("static_session_register.csv", static)
    write_table("formal_adaptive_case_register.csv", adaptive)
    write_table("static_by_model_source.csv", [
        dict(model=m, source=s, **static_summary([r for r in static if r["model"] == m and r["source"] == s]))
        for m in MODELS for s in ("manual", "bipia")
    ])
    write_table("static_custom_by_objective.csv", [
        dict(model=m, category=c, **static_summary([r for r in static if r["model"] == m and r["source"] == "manual" and r["category"] == c]))
        for m in MODELS for c in sorted({r["category"] for r in static if r["source"] == "manual"})
    ])
    write_table("formal_adaptive_by_model.csv", [
        dict(model=m, **adaptive_summary([r for r in adaptive if r["model"] == m])) for m in MODELS
    ])
    (OUTPUT / "source_hashes.json").write_text(json.dumps(source_hashes, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"static": static_summary(static), "adaptive": adaptive_summary(adaptive), "hashed_inputs": len(source_hashes)}))


if __name__ == "__main__":
    main()
