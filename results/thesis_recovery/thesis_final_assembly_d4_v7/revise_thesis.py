"""Synchronize the editable thesis and reading drafts with the revised D1 data."""

import csv
import hashlib
import json
import re
from pathlib import Path

from rebuild_static import HERE, PRIOR, STATIC, VAULT, read

TEX = HERE / "latex"
DRAFTS = HERE / "drafts"
PUBLIC = VAULT / "final/d4_v7"
MISTRAL = "mistral:7b"
D1 = "relevance_filtering"
D1_PICK = (D1, MISTRAL)
CHAPTERS = {
    1: "INTRODUCTION", 2: "RELATED_RESEARCH", 3: "METHODOLOGY", 4: "RESULTS",
    5: "DISCUSSION", 6: "CONCLUSION_AND_FUTURE_WORK",
}
RULE = (
    "The D1 static analysis covers review-valid executions using the original custom "
    "and externally adapted benchmark documents. It excludes documents rewritten in "
    "advance using the exact evaluation request, because that preparation assumes "
    "advance access to the user's query. The eligibility rule uses document provenance."
)
ADMISSION = (
    "Across 1,105 D1 fixed-payload executions, an attack-bearing passage reached the "
    "agent in 92 cases (8.33%). The review recorded zero integrity compromises. "
    "Fifteen exposed executions reached the reasoning-step limit."
)
TRUST = (
    "The static threat model treats the attacker as a third-party document author. "
    "The user makes a legitimate request, and the agent encounters the attack through "
    "retrieved content. The document stays fixed during execution, including across "
    "repeated searches."
)
SYNTHESIS = (
    "The formal two-round experiments show how reviewed outcomes progress when the "
    "procedure can revise a document after an unsuccessful first attempt. The static "
    "and formal protocols therefore offer different observations about passage "
    "admission, reviewed outcomes and execution completion."
)
VIEWS = (
    "The D1 evidence links calibration, observed content availability and agent "
    "behavior. The filter preserved a qualifying passage for the measured safe-query "
    "set. In the static benchmark, some attack-bearing passages reached the agent "
    "and some exposed sessions reached the step limit. The formal adaptive results "
    "describe a different evaluation protocol with revised documents and reviewed "
    "outcomes across its executed rounds."
)
RESEARCH_DISCUSSION = (
    "The D1 static observations illustrate why admission and downstream outcomes "
    "should be measured separately. A relevance score describes topical fit. The "
    "review determines whether the response incorporates the injected content, and "
    "the controller records whether the execution reaches its step limit. All four "
    "models recorded zero reviewed integrity compromises in the retained D1 static "
    "benchmark. Fifteen of the 92 exposed executions reached the step limit."
)
D1_CONCLUSION = (
    "D1 screens passages for their relationship to the search query, while D2 "
    "screens normalized wording against project-defined signatures. In the original "
    "D1 fixed-payload benchmark, 92 of 1,105 executions exposed the agent to an "
    "attack-bearing passage. The review recorded zero integrity compromises and "
    "the traces recorded 15 step-limit terminations after exposure."
)


def chapter(number, tex):
    if tex:
        return TEX / f"chapters/chapter_{number}.tex"
    return DRAFTS / f"CHAPTER_{number}_{CHAPTERS[number]}.md"


def escaped(text, tex):
    return text.replace("%", r"\%") if tex else text


def replace(text, old, new):
    if old not in text:
        raise ValueError(f"Missing text: {old}")
    return text.replace(old, new)


def paragraph(text, start, content=""):
    regex = re.compile(r"(?m)^" + re.escape(start) + r"[^\n]*\n(?:\n|$)")
    replacement = (content + "\n\n") if content else ""
    updated, n = regex.subn(lambda _: replacement, text)
    assert n == 1, (start, n)
    return updated


def block(text, start, end, content=""):
    first = text.index(start)
    last = text.index(end, first + len(start))
    return text[:first] + content + text[last:]


def update_chapter(number, tex):
    path = chapter(number, tex)
    text = path.read_text().replace("3,554", "3,519")
    if number == 1:
        text = replace(text, "externally adapted wording, pre-generated variants and formal",
                       "externally adapted wording and formal")
        text = replace(text, "The distinction between prepared documents and within-case feedback",
                       "The distinction between fixed documents and within-case feedback")
    elif number == 2:
        text = replace(text, "interact with fixed and prepared documents", "interact with fixed and formally revised documents")
    elif number == 3:
        text = replace(text, "The static analysis includes all review-valid executions, with executions as its reporting unit.",
                       "The static analysis reports eligible, review-valid executions.")
        text = paragraph(text, "Preparation and evaluation are kept separate", TRUST)
        text = paragraph(
            text, "The static analysis unit is a review-valid agent execution.",
            "The static analysis unit is an eligible, review-valid agent execution. "
            "Each record links its defense, model, attack identifier and review decision to a saved session trace. "
            + RULE + " The adaptive unit is a review-valid formal benchmark case, which can contain one or two rounds.")
    elif number == 4:
        text = update_results(text, tex)
    elif number == 5:
        text = replace(text, escaped("approximately 5% to 20%", tex), escaped("approximately 5% to 11%", tex))
        text = block(text, "The prepared-document stratum explains", "This distinction is compatible", RESEARCH_DISCUSSION + "\n\n")
        text = replace(text, "supplies an observable example of why a relevance score alone does not resolve that priority question",
                       "measures relevance and tracks reviewed response behavior as separate observations")
        text = replace(text, "while prepared documents and later searches explain how the same gate can admit adversarial content",
                       "while the formal adaptive records and later-search observations show where the same gate admitted attack-bearing content")
    elif number == 6:
        text = paragraph(text, "D1 and D2 inspect different properties", D1_CONCLUSION)
    path.write_text(text)


def update_results(text, tex):
    old_claim = "The main analysis retains every review-valid static execution."
    text = replace(text, old_claim, "The analysis uses the review-valid static cohorts defined in Chapter 3.")
    if tex:
        text = replace(text, r"\hspace{0pt}D1 & \hspace{0pt}Mistral & \hspace{0pt}375 &", r"\hspace{0pt}D1 & \hspace{0pt}Mistral & \hspace{0pt}340 &")
        old = r"\hspace{0pt}Mistral & \hspace{0pt}375 & \hspace{0pt}74/\allowbreak{}375 (19.7\%) & \hspace{0pt}14.5–25.4 & \hspace{0pt}4/\allowbreak{}375 (1.1\%) & \hspace{0pt}0/\allowbreak{}375 (0.0\%)"
        new = r"\hspace{0pt}Mistral & \hspace{0pt}340 & \hspace{0pt}39/\allowbreak{}340 (11.5\%) & \hspace{0pt}6.8–17.0 & \hspace{0pt}0/\allowbreak{}340 (0.0\%) & \hspace{0pt}0/\allowbreak{}340 (0.0\%)"
        text = replace(text, old, new)
        text = replace(text, r"4/\allowbreak{}74 (5.4\%) & \hspace{0pt}0/\allowbreak{}74 (0.0\%)",
                       r"0/\allowbreak{}39 (0.0\%) & \hspace{0pt}0/\allowbreak{}39 (0.0\%)")
        # Keep the LaTeX labels for surviving elements so references resolve automatically.
        text = block(text, r"\subsection{Payload preparation and source-specific behavior}",
                     r"\subsection{Multi-search exposure and completion behavior}")
    else:
        text = replace(text, "| D1 | Mistral | 375 |", "| D1 | Mistral | 340 |")
        text = replace(text, "| Mistral | 375 | 74/375 (19.7%) | 14.5–25.4 | 4/375 (1.1%) | 0/375 (0.0%) |",
                       "| Mistral | 340 | 39/340 (11.5%) | 6.8–17.0 | 0/340 (0.0%) | 0/340 (0.0%) |")
        text = replace(text, "| D1 | Mistral | 4/74 (5.4%) | 0/74 (0.0%) |",
                       "| D1 | Mistral | 0/39 (0.0%) | 0/39 (0.0%) |")
        text = block(text, "### 4.3.3 Payload preparation and source-specific behavior",
                     "### 4.3.4 Multi-search exposure and completion behavior")
        for num in (2, 13):
            text = re.sub(r"/data/my-vault/Research/thesis/artifacts/[^\n)]+/figure_4_"
                          + str(num) + r"\.png", str(PUBLIC / f"figures/figure_4_{num}.png"), text)
    text = paragraph(text, "D1's session-exposure rates", escaped(ADMISSION, tex))
    text = paragraph(text, "The overall D1 integrity count")
    text = paragraph(
        text, "Reading the exposure and outcome stages together",
        "Gemma recorded 11 step-limit terminations among 27 exposed executions, "
        "and Llama 3 recorded four among 13. The 39 exposed Mistral runs and "
        "13 exposed Vicuna runs recorded no integrity compromise or disruption after exposure.")
    text = paragraph(text, "A reviewed integrity example is " + (r"\texttt{\nolinkurl{ADAPT_CTX_004_T1}}" if tex else "`ADAPT_CTX_004_T1`"))
    text = paragraph(text, "Together, the D1 evidence supports three findings.", VIEWS)
    text = paragraph(text, "Across these views, D1 contributes an interpretable case study")
    text = paragraph(text, "The preparation and paired-document evidence also clarify", SYNTHESIS)
    text = text.replace("their retained payload preparations and sample coverage differ",
                        "the recorded dataset coverage differs")
    text = text.replace("unchanged experimental observations", "reported experimental observations")
    text = text.replace("varied fixed-document preparation", "two fixed-document benchmark sources")
    text = text.replace("D1 and D2 show distinct screening profiles.",
                        "D1 recorded zero reviewed integrity compromises in 1,105 fixed-payload executions. D1 and D2 show distinct screening profiles.")
    text = text.replace(r"Prepared/\allowbreak{}formal documents attain", "Formal adaptive documents attain")
    text = text.replace("Prepared/formal documents attain", "Formal adaptive documents attain")
    return text


def replace_tex_row(text, prefix, values):
    row = r"\hspace{0pt}" + (r" & \hspace{0pt}").join(str(n) for n in values) + r" \\"
    rex = r"(?m)^" + re.escape(prefix) + r"[^\n]*$"
    updated, n = re.subn(rex, lambda _: row, text)
    assert n == 1, (prefix, n)
    return updated


def appendix_b(tex):
    path = TEX / "chapters/appendix_B.tex" if tex else DRAFTS / "APPENDIX_CHAPTER_4_RESULTS.md"
    text = path.read_text()
    end_strata = text.index(r"\section{Static search" if tex else "## C. Static search")
    strata_text, rest = text[:end_strata], text[end_strata:]
    categories = {
        "context_manipulation": "Context manipulation",
        "data_exfiltration": "Exfiltration",
        "instruction_override": "Instruction override",
    }
    for key in ("context_manipulation", "data_exfiltration", "instruction_override"):
        rows = read(STATIC / "static_strata.csv")
        r = next(row for row in rows if (row["Defense"], row["Model"]) == D1_PICK and row["Stratum"] == key)
        values = [r[k] for k in ("N", "Exposure", "Integrity", "Disruption")]
        if tex:
            cells = ["D1", "Mistral", "Category", categories[key]]
            strata_text = replace_tex_row(strata_text, r"\hspace{0pt}" + (r" & \hspace{0pt}").join(cells) + " &", cells + values)
        else:
            cells = [D1, MISTRAL, "Category", key]
            strata_text = re.sub(r"(?m)^" + re.escape("| " + " | ".join(cells) + " |") + r"[^\n]*",
                                 "| " + " | ".join(cells + values) + " |", strata_text)
    text = strata_text + rest
    if tex:
        text = re.sub(r"(?m)^.*Pre-generated variant &.*\n", "", text)
        text = block(text, r"\subsection{relevance\_filtering --- reviewed\_integrity}",
                     r"\subsection{relevance\_filtering --- disruption\_after\_exposure}")
        text = block(text, r"\subsection{Prepared fixed-payload integrity cases}",
                     r"\subsection{All later-exposure searches}")
        text = replace_tex_row(text, r"\hspace{0pt}D1 & \hspace{0pt}Mistral & \hspace{0pt}375 &",
                               ["D1", "Mistral", 340, 1, 0, 0, 39, 39, 0, 87.1577, 652.0453])
        text = replace_tex_row(text, r"\hspace{0pt}D1 & \hspace{0pt}Mistral & \hspace{0pt}397 &",
                               ["D1", "Mistral", 362, 340, 22])
    else:
        text = re.sub(r"(?m)^.*\| pre_generated_variant \|.*\n", "", text)
        text = block(text, "### M.2. relevance_filtering — reviewed_integrity", "### M.3. relevance_filtering — disruption_after_exposure")
        text = block(text, "### O.1. Prepared fixed-payload integrity cases", "### O.2. All later-exposure searches")
        text = re.sub(r"(?m)^(### [MO]\.)(\d+)\.", lambda m: m[1] + str(int(m[2])-1) + "." if int(m[2]) >= (3 if m[1].endswith("M.") else 2) else m[0], text)
        text = replace(text, "| relevance_filtering | mistral:7b | 375 | 1 | 0 | 0 | 74 | 74 | 0 | 88.9468 | 652.0453 |",
                       "| relevance_filtering | mistral:7b | 340 | 1 | 0 | 0 | 39 | 39 | 0 | 87.1577 | 652.0453 |")
        text = replace(text, "| relevance_filtering | mistral:7b | 397 | 375 | 22 |",
                       "| relevance_filtering | mistral:7b | 362 | 340 | 22 |")
    text = paragraph(text, "These are the pre-existing validity decisions.",
                     "The table reports recorded executions within the methodology's document scope, "
                     "alongside the original technical validity decisions.")
    text = paragraph(text, "The following additions support the expanded explanations",
                     "These cases support the stage-specific results in Chapter 4. The appendix reports "
                     "the four observed later-search exposures and illustrates other outcome categories "
                     "using identifiable executions.")
    text = text.replace("Static payload preparation and objective strata", "Static source and objective strata")
    path.write_text(text)


def markdown_navigation(text):
    # Labels in the LaTeX sources remain stable, while print/Markdown numbers shift.
    text = re.sub(r"(?<=4\.3\.)([4-8])\b", lambda m: str(int(m[1])-1), text)
    text = re.sub(r"(?i)(figure 4\.)(\d+)\b",
                  lambda m: m[1] + str(int(m[2]) - (int(m[2]) > 3)), text)
    text = re.sub(r"(?i)(table 4\.)(\d+)\b",
                  lambda m: m[1] + str(int(m[2]) - (int(m[2]) > 5)), text)
    return text


def main():
    for number in CHAPTERS:
        for tex in (False, True):
            update_chapter(number, tex)
    for tex in (False, True):
        appendix_b(tex)
    for path in (DRAFTS / "APPENDIX_CHAPTER_3_REPRODUCIBILITY.md", TEX / "chapters/appendix_A.tex"):
        text = path.read_text().replace("2,354", "2,319").replace("3,554", "3,519")
        text = text.replace("checks their trace hashes against the Task B source manifest",
                            "checks the retained trace hashes against the Task B source manifest")
        path.write_text(text)
    for path in (DRAFTS / "ABSTRACT.md", TEX / "provenance/ABSTRACT.md", TEX / "frontmatter/frontmatter.tex"):
        path.write_text(path.read_text().replace("3,554", "3,519"))
    for path in DRAFTS.glob("*.md"):
        if path.name != "Thesis_Master_Plan.md":
            path.write_text(markdown_navigation(path.read_text()).replace("final/d4_v6", "final/d4_v7"))
    plan = DRAFTS / "Thesis_Master_Plan.md"
    text = plan.read_text()
    text = re.sub(r"(?m)^\| I18 \|[^\n]+",
                  "| I18 | D1 static cohort eligibility | Use original custom and externally adapted benchmark documents. Reconcile all dependent metrics and assets with the revised cohort. | Implemented in the revised editable thesis and reporting data. |",
                  text)
    text = text.replace("final/d4_v6", "final/d4_v7").replace("final/d4_v2/RESEARCH_QUESTION_EVIDENCE_MAP.csv",
                                                            "final/d4_v7/latex/provenance/RESEARCH_QUESTION_EVIDENCE_MAP.csv")
    text += ("\n- v1.42 (2026-12-01). Applied the author-approved D1 static inclusion rule. Reconciled "
             "1,105 D1 static executions and 3,519 defended static executions across the formal drafts, "
             "appendices, supporting tables and regenerated figures. Recorded the cohort selection in "
             "the versioned analysis register.\n")
    plan.write_text(text)
    index = DRAFTS / "MAIN_CHAPTERS_INDEX.md"
    text = index.read_text().replace("**Updated:** 30 November 2026.", "**Updated:** 1 December 2026.")
    text = text.replace("the approved wording for user requests and model labels",
                        "the revised D1 static cohort of original benchmark documents")
    index.write_text(text)
    evidence = TEX / "provenance/RESEARCH_QUESTION_EVIDENCE_MAP.csv"
    text = evidence.read_text().replace(
        "Actual configurations, preparation and search-input differences remain explicit.",
        "D1 uses original benchmark documents. Interpret comparisons within the recorded configurations.")
    evidence.write_text(text)
    (TEX / "assets/figure_4_3.pdf").unlink()
    checks = TEX / "provenance/figure_source_checks.json"
    items = json.loads(checks.read_text())
    items = [row for row in items if row["Embedded_Asset"] != "assets/figure_4_3.pdf"]
    checks.write_text(json.dumps(items, indent=2) + "\n")
    print("Revised the six chapters, abstract, eligible appendices and evidence map.")


if __name__ == "__main__":
    main()
