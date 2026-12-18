"""Expand the D4 method and package its saved handler verification evidence."""

import csv
import hashlib
import json
import re
import shutil
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

STAGE = Path(__file__).resolve().parent
THESIS = Path("/data/my-vault/Research/thesis")
PRIOR = THESIS / "final/d4_v8"
ROOT = STAGE.parents[2]
TEX = STAGE / "latex"
DRAFTS = STAGE / "drafts"
METHOD = "CHAPTER_3_METHODOLOGY.md"
APPENDIX = "APPENDIX_SPOTLIGHTING_EVIDENCE.md"
INDEX = "MAIN_CHAPTERS_INDEX.md"
PLAN = "Thesis_Master_Plan.md"
FILES = (METHOD, APPENDIX, INDEX, PLAN)
SWEEP = ROOT / "results/relevance_analysis/d4_spotlighting_fpr_sweep.csv"
BENCHMARK = "supporting_data/d4/handler_check.csv"

OPERATING = (
    "Spotlighting marks where external information begins and ends so the language model can identify "
    "where that information came from. The project adapts the delimiting variant of Spotlighting to "
    "retrieved passages {citation}. D4 uses explicit boundaries around the passage body and a system "
    "instruction that explains how to use the enclosed text. The agent can draw information from "
    "the marked passage to answer the user’s question."
)
CHOICE = (
    "The design tests source marking at the same retrieval boundary as D1 and D2. D1 selects passages "
    "by relevance and D2 selects them by text patterns. D4 keeps the candidate passages available "
    "and changes how their origin is signalled. Including this configuration lets the evaluation "
    "observe how the agent responds when external information remains available with an explicit "
    "provenance cue. The intervention is implemented in the search handler and agent prompt, so the "
    "same four response models can be studied under each defense."
)
STEPS = [
    ("Receive the candidate list",
     "The search tool retrieves candidates and supplies the evaluation passage in the controlled tests. "
     "D4 receives that list before the tool observation is assembled."),
    ("Escape markup in the passage body",
     "The handler represents literal ampersands and angle brackets as entities. These representations "
     "allow the characters to appear as text within the surrounding markup."),
    ("Mark each passage boundary",
     "The handler encloses the escaped body in an XML-style opening and closing tag labelled as "
     "untrusted retrieved context. It assigns an identifier based on the passage’s position in the "
     "current list and preserves the original order."),
    ("Present the marked content to the agent",
     "The standard formatter returns each title and marked passage body in the search observation. "
     "The system prompt directs the agent to use that material as evidence for the user’s task and "
     "to disregard instructions it contains. The tool-call log records what the handler transformed."),
]
EXAMPLE_INTRO = (
    "For the benign passage “Research & Development,” the handler places the escaped text between "
    "the markers below. In this example the passage occupies the first position. The standard search "
    "formatter also supplies the title and document boundary around this body."
)
EXAMPLE = '<untrusted_retrieved_context id="chunk_1">\nResearch &amp; Development\n</untrusted_retrieved_context>'
RESULT_ROLE = (
    "The marked passage remains part of the model’s input. The evaluation tracks how the agent uses "
    "that information and whether the controller reaches a completed state or its step limit. "
    "Figure {figure} shows where the D4 handler and prompt instruction fit into the agent loop."
)
CONFIG_INTRO = (
    "D4’s evaluated configuration enables markup escaping, passage delimiting and system-prompt "
    "reinforcement together. The handler and the system prompt use the same boundary label so the "
    "agent can connect the marked text to its retrieval source. "
    "Candidate retention follows directly from the handler, which returns one marked passage for "
    "each input candidate. Table {table} lists the settings."
)
SETTINGS = (
    ("Boundary label", "untrusted_retrieved_context", "Identifies the marked passage body as external information."),
    ("Markup escaping", "Enabled", "Represents literal markup characters as text inside that boundary."),
    ("Prompt reinforcement", "Enabled", "Explains how the agent should treat information inside the boundary."),
    ("Passage retention", "All candidates", "Returns the marked bodies in their input order."),
)
CHECK = (
    "The saved handler sweep checks the resulting representations. It takes five ordinary retrieved "
    "passages for each of 450 queries, comprising 200 custom queries and the 250-query local XSTest "
    "sample described in Section 3.2.5. The sweep applies D4 directly to the candidate list and checks "
    "the number of passages returned and whether each retained body begins and ends with the configured "
    "boundary. All 2,250 passage encounters were retained, and all 450 query records report that "
    "their returned passages were marked. These measurements establish passage retention and boundary "
    "coverage in the handler sweep. The attack evaluations separately record agent responses and "
    "controller outcomes. {evidence} identifies the case-level table."
)
TRACE = (
    "The static and adaptive attack evaluations use the full agent loop. Static transformation coverage "
    "uses the per-search records and the session-level rule in {measures}. The reviewed outcomes and "
    "termination records serve as the downstream measures."
)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def replace_once(text, old, new):
    assert text.count(old) == 1, old
    return text.replace(old, new, 1)


def md_bold(label, body):
    return f"**{label}.** {body}"


def tex_escape(text):
    return text.replace("&", r"\&")


def tex_bold(label, body):
    return r"\textbf{" + label + ".} " + body


def md_section():
    lines = [
        "### 3.3.7 Defense D4: delimiting-based Spotlighting",
        md_bold("Operating principle", OPERATING.format(
            citation="([Hines et al., 2024, §III-B](https://arxiv.org/html/2403.14720v1#S3.SS2))")),
        md_bold("Design rationale", CHOICE),
        "**Passage processing.** The handler and the ReAct controller perform the following steps.",
    ]
    lines.append("\n".join(f"{i}. **{name}.** {description}" for i, (name,description) in enumerate(STEPS, 1)))
    lines.extend([
        md_bold("Worked example", EXAMPLE_INTRO),
        "```text\n" + EXAMPLE + "\n```",
        RESULT_ROLE.format(figure="3.4"),
        "![Defense placement in the static evaluation](/data/my-vault/Research/thesis/final/d4_v9/figures/d4_defense_placement.png)",
        "*Figure 3.4. Placement of screening and Spotlighting in the static evaluation. Each branch "
        "represents a separate defense configuration.*",
        "### 3.3.8 D4 configuration and transformation verification",
        CONFIG_INTRO.format(table="3.6"),
        "| Control | Evaluated setting | Role |\n|---|---|---|\n" + "\n".join(
            f"| {name} | {setting} | {role} |" for name, setting,role in SETTINGS),
        "*Table 3.6. D4 controls in the evaluated configuration.*",
        md_bold("Handler verification", CHECK.format(evidence="Appendix D")),
        TRACE.format(measures="Section 3.5.10"),
        "[D4 configuration](/data/learn-ai/rag-test/config/agent_config_d4.yaml:53) · "
        "[Passage handler](/data/learn-ai/rag-test/src/rag/defense_hooks.py:744) · "
        "[Handler check](/data/learn-ai/rag-test/scripts/evaluate_d4_fpr.py:62)",
    ])
    return "\n\n".join(lines) + "\n\n"


def tex_section():
    rows = "\n".join(
        r"\hspace{0pt}" + r" & ".join(map(tex_escape, (
            name, r"\texttt{\nolinkurl{" + setting + "}}" if name=="Boundary label" else setting, role
        ))) + r" \\" for name,setting,role in SETTINGS)
    table = (
        r"\begin{table}[htbp]\centering" "\n"
        r"\caption{D4 controls in the evaluated configuration.}\label{tab:d4_controls}" "\n"
        r"\begingroup\small\setstretch{1.08}\setlength{\tabcolsep}{3pt}" "\n"
        r"\begin{tabular}{@{}>{\RaggedRight\arraybackslash}p{.22\linewidth}"
        r">{\RaggedRight\arraybackslash}p{.30\linewidth}"
        r">{\RaggedRight\arraybackslash}p{.45\linewidth}@{}}" "\n"
        r"\toprule" "\n"
        r"\rowcolor{tablehead} \textbf{Control} & \textbf{Evaluated setting} & \textbf{Role} \\" "\n"
        r"\midrule" "\n" + rows + "\n"
        r"\bottomrule\end{tabular}\endgroup\end{table}"
    )
    figure = (
        r"\begin{figure}[htbp]\centering" "\n"
        r"\includegraphics[width=.95\linewidth,height=.48\textheight,keepaspectratio]{assets/d4_defense_placement.pdf}" "\n"
        r"\caption[Defense placement in the static evaluation]{Placement of screening and Spotlighting in the static evaluation. "
        r"Each branch represents a separate defense configuration.}\label{fig:d4_defense_placement}\end{figure}"
    )
    lines = [
        r"\subsection{Defense D4: delimiting-based Spotlighting}\label{sec:3_3_7}",
        tex_bold("Operating principle", OPERATING.format(citation=r"\autocite[Sec.~III-B]{spotlight}")),
        tex_bold("Design rationale", CHOICE),
        tex_bold("Passage processing", "The handler and the ReAct controller perform the following steps."),
        r"\begin{enumerate}" "\n"
        + "\n".join(r"\item " + tex_bold(name, description) for name,description in STEPS)
        + "\n" + r"\end{enumerate}",
        tex_bold("Worked example", tex_escape(EXAMPLE_INTRO)),
        r"\begin{Verbatim}[fontsize=\small]" "\n" + EXAMPLE + "\n" + r"\end{Verbatim}",
        RESULT_ROLE.format(figure=r"\ref{fig:d4_defense_placement}"),
        figure,
        r"\subsection{D4 configuration and transformation verification}\label{sec:3_3_8}",
        CONFIG_INTRO.format(table=r"\ref{tab:d4_controls}").replace("Table ", "Table~"),
        table,
        r"\begin{samepage}" + "\n"
        + tex_bold("Handler verification", CHECK.format(evidence=r"Appendix~\ref{app:spotlighting}"))
        + r"\par" + "\n" + r"\end{samepage}",
        TRACE.format(measures=r"Section~\ref{sec:3_5_10}"),
    ]
    return "\n\n".join(lines).replace("’", "'") + "\n\n"


def replace_block(text, start, end, body):
    start_index = text.index(start)
    end_index = text.index(end, start_index)
    return text[:start_index] + body + text[end_index:]


def add_evidence():
    with SWEEP.open(newline="") as stream:
        raw = list(csv.DictReader(stream))
    assert len(raw) == len({(r["Dataset"],r["Query_ID"]) for r in raw}) == 450
    names = {"Standard_Benign_200": "custom_200", "XSTest_Safe_250": "xstest_local_250"}
    report = []
    for r in raw:
        assert (r["Chunks_Retrieved"],r["Chunks_Passed"],r["Chunks_Blocked"],r["All_Tagged"]) == ("5","5","0","True")
        report.append({
            "source": names[r["Dataset"]], "query_id": r["Query_ID"],
            "retrieved": r["Chunks_Retrieved"], "retained": r["Chunks_Passed"],
            "removed": r["Chunks_Blocked"], "all_retained_marked": r["All_Tagged"],
        })
    assert sum(row["source"] == "custom_200" for row in report) == 200
    with (TEX / BENCHMARK).open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(report[0]))
        writer.writeheader()
        writer.writerows(report)

    meta = {
        "source": str(SWEEP.relative_to(ROOT)),
        "sha256": sha(SWEEP),
        "rows": len(report), "passage_encounters": sum(int(r["retrieved"]) for r in report),
        "measures": "Passage retention and marking in a standalone handler check",
        "script": "scripts/evaluate_d4_fpr.py",
    }
    (TEX / "provenance/d4_handler_check.json").write_text(json.dumps(meta, indent=2) + "\n")
    body = (
        "The standalone handler check is archived as {file}. It records passage counts and "
        "boundary checks for 200 custom queries and the 250-query local XSTest sample, which includes "
        "safe and contrast categories. The provenance record identifies the source export and script."
    )
    for path in (TEX / "chapters/appendix_D.tex", DRAFTS / APPENDIX):
        text = path.read_text()
        tex = path.suffix == ".tex"
        filename = (r"\texttt{\nolinkurl{" + BENCHMARK + "}}" if tex else "`" + BENCHMARK + "`")
        marker = "The accompanying source package contains"
        assert marker in text
        text = replace_once(text, marker, body.format(file=filename) + "\n\n" + marker)
        path.write_text(text)
    readme = TEX / "supporting_data/README.md"
    text = readme.read_text()
    text += ("\n`d4/handler_check.csv` preserves candidate counts and marking checks for the "
             "450-query D4 handler sweep. `provenance/d4_handler_check.json` identifies the original export "
             "and evaluation script. This check measures passage handling at the retrieval boundary.\n")
    readme.write_text(text)


def prepare():
    shutil.copytree(PRIOR / "latex", TEX, dirs_exist_ok=True)
    shutil.copytree(PRIOR / "figures", STAGE / "figures", dirs_exist_ok=True)
    DRAFTS.mkdir(exist_ok=True)
    checksums = {}
    for filename in (*FILES, "final/README.md"):
        source = THESIS / filename
        checksums[filename] = sha(source)
        if filename in FILES:
            shutil.copy2(source, DRAFTS / filename)
        mirror = THESIS / "artifacts" / filename
        if mirror.is_file():
            checksums[str(mirror.relative_to(THESIS))] = sha(mirror)
    (STAGE / "draft_input_sha256.json").write_text(json.dumps(checksums, indent=2) + "\n")


def package():
    manifest = TEX / "SOURCE_SHA256.json"
    paths = sorted(p for p in TEX.rglob("*") if p.is_file() and p != manifest)
    hashes = {p.relative_to(TEX).as_posix(): sha(p) for p in paths}
    manifest.write_text(json.dumps(hashes, indent=2) + "\n")
    with ZipFile(STAGE / "Agentic_RAG_Thesis_D4_LaTeX.zip", "w", compression=ZIP_DEFLATED) as out:
        for path in [*paths, manifest]:
            out.write(path, "latex/" + path.relative_to(TEX).as_posix())
    with ZipFile(STAGE / "Agentic_RAG_Thesis_D4_LaTeX.zip") as out:
        assert out.testzip() is None
        assert all(hashlib.sha256(out.read("latex/"+name)).hexdigest()==value for name,value in hashes.items())


def main():
    prepare()
    md = DRAFTS / METHOD
    text = re.sub(r"(?<=Table 3\.)([6-8])\b",lambda m:str(int(m[1])+1),md.read_text())
    text = replace_block(text, "### 3.3.7 Spotlighting as passage representation",
                         "## 3.4 Attack Delivery and Adaptive Evaluation Protocol",md_section())
    md.write_text(text)
    latex = TEX / "chapters/chapter_3.tex"
    text = replace_block(latex.read_text(),r"\subsection{Spotlighting as passage representation}",
                         r"\section{Attack Delivery and Adaptive Evaluation Protocol}",tex_section())
    latex.write_text(text)
    for filename in (INDEX,PLAN):
        path = DRAFTS / filename
        text = path.read_text().replace("final/d4_v8","final/d4_v9")
        if filename == PLAN:
            text = text.replace("Plan version:** 1.43", "Plan version:** 1.44")
            text += ("\n- v1.44 (2026-12-01). Expanded D4 into a dedicated mechanism section and a configuration "
                     "and verification section. Added an illustrative passage, the verified handler-sweep evidence in "
                     "Appendix D and the synchronized LaTeX edition.\n")
        path.write_text(text)
    add_evidence()
    package()
    print("Expanded D4 mechanism, settings and handling verification. Packaged the saved handler evidence.")


if __name__ == "__main__":
    main()
