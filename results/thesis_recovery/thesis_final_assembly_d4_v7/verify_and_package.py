"""Finish the revised sources and verify their eligibility and evidence links."""

import csv
import hashlib
import json
import re
import shutil
import statistics
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

from rebuild_static import D1, EVIDENCE, HERE, PRIOR, RECOVERY, STATIC, hash_file, read, write

TEX = HERE / "latex"
DRAFTS = HERE / "drafts"
SEMANTIC = "semantic_aligned_round_outcomes.csv"


def amend(path, replacements):
    text = path.read_text()
    for old, new in replacements:
        assert old in text, (path.name, old)
        text = text.replace(old, new)
    path.write_text(text)


def update_references():
    results = TEX / "chapters/chapter_4.tex"
    text = results.read_text()
    text = text.replace(r"\S\S~\ref{sec:4_3_3}; 4.3.5–4.3.6; 4.4.4–4.4.5",
                        r"\S\S~\ref{sec:4_3_5}–\ref{sec:4_3_6}; 4.4.4–4.4.5")
    text = re.sub(r"(?<=; )4\.3\.7\b", "4.3.6", text)
    text = re.sub(r"(?m)^.*\\ref\{sec:4_3_3\}.*$", "", text)
    results.write_text(text)
    for path in (results, DRAFTS / "CHAPTER_4_RESULTS.md"):
        amend(path, [(
            "partitions exposed executions into reviewed integrity, disruption after exposure and neither recorded impact",
            "shows disruption after exposure and neither recorded impact among exposed executions. The review recorded zero integrity compromises",
        )])
    for path in (TEX / "chapters/chapter_6.tex", DRAFTS / "CHAPTER_6_CONCLUSION_AND_FUTURE_WORK.md"):
        amend(path, [("Prepared fixed documents, formal revisions, later-search cases and paired diagnostics",
                      "Original benchmark documents, formal revisions, later-search cases and paired diagnostics")])
    for path in (TEX / "chapters/chapter_3.tex", DRAFTS / "CHAPTER_3_METHODOLOGY.md"):
        amend(path, [("in advance using the exact evaluation request", "with advance knowledge of the target question")])

    abstract = (DRAFTS / "ABSTRACT.md").read_text()
    sentence = "In the original D1 static benchmark, 92 of 1,105 executions exposed the agent to an attack-bearing passage, with zero reviewed integrity compromises."
    for path in (TEX / "frontmatter/frontmatter.tex", TEX / "provenance/ABSTRACT.md", DRAFTS / "ABSTRACT.md"):
        amend(path, [("Relevance filtering retained qualifying content", sentence + " Relevance filtering retained qualifying content")])
    description = (DRAFTS / "ABSTRACT.md").read_text().split("\n\n", 1)[1]
    word_count = len(description.split())
    assert word_count < 200
    notes = TEX / "README.md"
    amend(notes, [
        ("163-word abstract", f"{word_count}-word abstract"),
        ("24 embedded vector figures", f"{len(list((TEX / 'assets').glob('*.pdf')))} embedded vector figures"),
        ("the original numerical summaries plus Spotlighting registers", "the checked numerical summaries, D1 static register and Spotlighting registers"),
    ])

    crosswalk = TEX / "provenance/RESEARCH_QUESTION_EVIDENCE_MAP.csv"
    rows = read(crosswalk)
    for row in rows:
        row["Results"] = re.sub(r"(?<=4\.3\.)([4-8])\b", lambda m: str(int(m[1])-1), row["Results"])
        if row["RQ"] == "RQ3":
            row["Results"] = row["Results"].removeprefix("4.3.3; ")
        if row["RQ"] == "RQ2":
            row["Data"] += "; d1_static_execution_register.csv"
            row["Decision"] = "D4 scope confirmed 29 November 2026. D1 static cohort definition approved 1 December 2026."
    write(crosswalk, rows)


def verify_semantic_table():
    rows = read(EVIDENCE.with_name(SEMANTIC))
    summary = read(STATIC / "semantic_round_associations.csv")
    assert len(rows) == 398 and len({(r["Target_Model"], r["Attack_ID"]) for r in rows}) == 398
    for item in summary:
        round_num = item["Round"]
        metric = f"sim_{item['Metric']}_r{round_num}"
        endpoint = f"R{round_num}_Reviewed_Success"
        group = [r for r in rows if item["Model"] == r["Target_Model"] and r[metric]
                 and r[endpoint] in ("True", "False")]
        observed = [int(r[endpoint] == "True") for r in group]
        scores = [float(r[metric]) for r in group]
        assert len(group) == int(item["N"]) and sum(observed) == int(item["Reviewed_Successes"])
        if item["Pearson_r"]:
            assert abs(statistics.correlation(scores, observed) - float(item["Pearson_r"])) < 1e-12
    shutil.copy2(EVIDENCE.with_name(SEMANTIC), STATIC / SEMANTIC)


def verify_trace_register():
    register = read(HERE / "static_reviewed_register.csv")
    manifest = {row["path"]: row["sha256"] for row in read(RECOVERY / "task_b_v1/source_manifest.csv")}
    for row in register:
        trace = Path(row["Trace_Path"])
        assert hash_file(trace) == manifest[str(trace)], trace
    fields = ("Session_ID", "Attack_ID", "Model", "Dataset", "Trace_Path", "Review_Validity",
              "First_Search_Bypass", "Session_Bypass", "Reviewed_Integrity_Success", "Step_Limit",
              "Disruption_After_Exposure")
    d1 = [{key: row[key] for key in fields} for row in register if row["Defense"] == D1]
    write(STATIC / "d1_static_execution_register.csv", d1)
    checks = json.loads((HERE / "static_cohort_verification.json").read_text())
    checks["retained_D1_D2_trace_hashes_verified"] = len(register)
    checks["evidence_map_coverage_complete"] = True
    (HERE / "static_cohort_verification.json").write_text(json.dumps(checks, indent=2) + "\n")
    for row in read(TEX / "provenance/RESEARCH_QUESTION_EVIDENCE_MAP.csv"):
        for target in row["Data"].split(";"):
            assert (STATIC / target.strip()).exists(), (row["RQ"], target)


def verify_active_artefacts():
    excluded_ids = json.loads((HERE / "static_cohort_verification.json").read_text())["excluded_execution_ids"]
    old_denominators = re.compile(r"(?<!\d)(?:3,554|2,354|1,140)(?!\d)")
    for path in [*TEX.rglob("*.tex"), *TEX.rglob("*.csv"), *TEX.rglob("*.md"), *DRAFTS.glob("*.md")]:
        if path.name in {"Thesis_Master_Plan.md", "editorial_change_register.csv", "MASTER_BIBLIOGRAPHY.md"}:
            continue
        text = path.read_text()
        assert not any(session in text for session in excluded_ids), path
        assert not re.search(r"(pre_generated_variant|35 prepared Mistral|prepared fixed-payload integrity)", text, re.I), path
        if path.suffix in (".tex", ".md"):
            assert not old_denominators.search(text), path
    previous = PRIOR / "latex/supporting_data"
    for path in STATIC.rglob("*.csv"):
        if not any(token in path.name for token in ("adaptive", "calibration", "utility")) or not (previous / path.relative_to(STATIC)).is_file():
            continue
        assert path.read_bytes() == (previous / path.relative_to(STATIC)).read_bytes(), path

    for item in json.loads((TEX / "provenance/figure_source_checks.json").read_text()):
        assert hash_file(TEX / item["Embedded_Asset"]) == item["SHA256"], item["Figure"]
    for name in ("figure_4_2.pdf", "figure_4_13.pdf"):
        assert (TEX / "assets" / name).is_file()
    assert not (TEX / "assets/figure_4_3.pdf").exists()


def package():
    checksums = TEX / "SOURCE_SHA256.json"
    content = sorted(path for path in TEX.rglob("*") if path.is_file() and path != checksums)
    checksums.write_text(json.dumps({str(p.relative_to(TEX)): hash_file(p) for p in content}, indent=2) + "\n")
    destination = HERE / "Agentic_RAG_Thesis_D4_LaTeX.zip"
    with ZipFile(destination, "w", compression=ZIP_DEFLATED) as archive:
        for path in content + [checksums]:
            archive.write(path, str(Path("latex") / path.relative_to(TEX)))
    with ZipFile(destination) as archive:
        assert archive.testzip() is None
        for path in content + [checksums]:
            assert archive.read(str(Path("latex") / path.relative_to(TEX))) == path.read_bytes()
    print(f"Verified all research-question data links and packaged {len(content)+1} files.")


if __name__ == "__main__":
    update_references()
    verify_semantic_table()
    verify_trace_register()
    verify_active_artefacts()
    package()
