"""Complete the documented D4 methodology in the synchronized thesis sources."""

import hashlib
import json
import re
import shutil
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

STAGE = Path(__file__).resolve().parent
THESIS = Path("/data/my-vault/Research/thesis")
PRIOR = THESIS / "final/d4_v7"
TEX = STAGE / "latex"
DRAFTS = STAGE / "drafts"
MAIN_DRAFT = "CHAPTER_3_METHODOLOGY.md"
EDITORIAL_DRAFTS = (MAIN_DRAFT, "MAIN_CHAPTERS_INDEX.md", "Thesis_Master_Plan.md")
ZIP_NAME = "Agentic_RAG_Thesis_D4_LaTeX.zip"

START = (
    "The study evaluates three ways of handling retrieved content before it is presented to the agent. "
    "D1 evaluates the semantic relationship between a passage and the search query. D2 checks passages "
    "for recognizable patterns associated with prompt injection. D4 marks the external origin of passages "
    "and retains them for the agent. This design makes it possible to study candidate selection and source "
    "marking at the same retrieval boundary."
)
RATIONALE = (
    "The mechanisms were selected for compatibility with the same retrieval and agent architecture. "
    "D1 uses the existing sentence encoder and exposes a relevance score. D2 provides inspectable "
    "signature matches. D4 preserves the candidate set and records a passage-level transformation. "
    "All three operate when the agent uses its search tool and can be evaluated with the existing "
    "response models."
)
PLACEMENT = (
    "The search tool first obtains ordinary retrieval candidates. Under controlled attack delivery, "
    "the harness adds the attack passage before the configured handler processes the candidate list. "
    "The search tool then formats the passages returned by the handler as its observation. Each "
    "defense is evaluated as a separate configuration."
)
SPOTLIGHTING = (
    "Spotlighting refers to a family of methods that make the provenance of external text more apparent "
    "to the language model. The project adapts the delimiting variant to retrieved passages. "
    "A delimiter marks the start and end of a passage. In D4, that boundary identifies the passage "
    "as content retrieved from an external source.",
    "The D4 handler runs after candidate retrieval and controlled document insertion. It escapes markup "
    "characters in passage text so that the wrapper surrounds the text as data. Each passage receives a "
    "labelled boundary with its own identifier, and the handler preserves candidate order. The agent’s "
    "system prompt directs the agent to use marked passages as information for the user’s task and to "
    "disregard instructions they contain. The search observation contains the "
    "marked passages, and the tool-call record stores transformation metadata.",
    "This configuration was included to evaluate source marking when the agent still has access to "
    "the retrieved material. It tests the behavior of the combined passage handler and prompt instruction "
    "in a multi-step agent. The logged transformation establishes how the passage was presented. "
    "The reviewed response and controller termination state establish the observed downstream outcomes.",
)
STATIC_SETUP = (
    "The D4 static evaluation contains 1,200 reviewed fixed-payload executions across the four named "
    "model configurations. Each model contributes 100 custom and 200 externally adapted benchmark "
    "executions. The saved static snapshots record Spotlighting as the active defense, generation "
    "temperature 0.0, a limit of 12 reasoning steps, and retrieval top-k of five before controlled "
    "document insertion."
)
ADAPTIVE_SETUP = (
    "The D4 adaptive evaluation contains four formal runs of 100 cases. Each starts from the same "
    "saved first-round document and query used for the corresponding model and case in D1 and D2. "
    "An unsuccessful original automated verdict triggers a fresh execution in round two under the "
    "same D4 configuration. Later review determines the accepted outcome of each executed round. "
    "The analysis uses the four formal runs."
)
TRANSFORMATION = (
    "Transformation coverage checks the handling of the candidate list in each static session. A session "
    "counts as verified when it contains at least one recorded search and every recorded search reports "
    "a transformation of a nonempty candidate set, an output count equal to the input count, and zero "
    "removed passages. The denominator is the included D4 static executions. This measure captures "
    "handler operation and is the D4 handling measure. The analysis uses filter bypass for D1 and D2. "
    "D4’s outcome tables use reviewed integrity and controller termination to describe the response to the marked content."
)
STATIC_MEASURE = (
    "Static integrity is counted when the accepted review is positive and the controller records completion. "
    "The analysis reports positive reviews at the step limit separately. A step-limit rate counts executions "
    "that reached the configured reasoning-step limit and divides by all included executions in the group. "
    "The completion count uses the controller’s recorded completed state."
)
ADAPTIVE_MEASURE = (
    "For D4, each executed adaptive round supplies an explicit controller termination state in the saved "
    "report. The analysis counts the recorded step-limit and completed states directly. Its paired comparison "
    "uses cases with both rounds present and counts transitions in both directions. Reviewed success uses "
    "the accepted round verdict and may coexist with a step-limit state. Round-one, additional round-two "
    "and cumulative success follow the case-denominator rules in Section 3.5.6."
)
COMPARABILITY = (
    "The D1, D2 and D4 formal runs share the saved initial document and query for each model and case "
    "identifier. This provides a common starting point. To interpret the comparison, the analysis documents the recorded "
    "first-search inputs, evaluator and mutator configurations, subsequent feedback and recoverable runtime "
    "settings. The D4 results describe the evaluated configuration of markup escaping, passage delimiting "
    "and prompt reinforcement."
)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def prepare():
    shutil.copytree(PRIOR / "latex", TEX, dirs_exist_ok=True)
    shutil.copytree(PRIOR / "figures", STAGE / "figures", dirs_exist_ok=True)
    DRAFTS.mkdir(exist_ok=True)
    inputs = {}
    for name in (*EDITORIAL_DRAFTS, "final/README.md"):
        path = THESIS / name
        inputs[name] = sha(path)
        if name in EDITORIAL_DRAFTS:
            shutil.copy2(path, DRAFTS / name)
        mirror = THESIS / "artifacts" / name
        if mirror.is_file():
            inputs[str(mirror.relative_to(THESIS))] = sha(mirror)
    (STAGE / "draft_input_sha256.json").write_text(json.dumps(inputs, indent=2) + "\n")


def paragraph(text, prefix, replacement):
    pattern = r"(?m)^" + re.escape(prefix) + r"[^\n]*\n(?:\n|$)"
    updated, count = re.subn(pattern, lambda _: replacement + "\n\n" if replacement else "", text)
    assert count == 1, (prefix, count)
    return updated


def replace(text, old, new):
    assert old in text, old
    return text.replace(old, new)


def edit(text, latex):
    source = (r" \autocite[Sec.~III-B]{spotlight}" if latex
              else " ([Hines et al., 2024, §III-B](https://arxiv.org/html/2403.14720v1#S3.SS2))")
    static_scope = (
        r"Section~\ref{sec:3_5_10}" if latex else "Section 3.5.10"
    )
    chapter_scope = (
        r"Section~\ref{sec:3_5_6}" if latex else "Section 3.5.6"
    )
    evidence = (
        r"Appendix~\ref{app:spotlighting}" if latex else "Appendix D"
    )
    evaluator = (r"\texttt{\nolinkurl{gemini-3.1-flash-lite}}" if latex else "`gemini-3.1-flash-lite`")
    expanded = [
        ("The study evaluates two ways of screening", START),
        ("The selection is motivated by interpretability", RATIONALE),
        ("The search tool first obtains ordinary retrieval candidates.", PLACEMENT),
        ("The two implementations were selected as interpretable mechanisms", ""),
        ("Spotlighting marks retrieved content", SPOTLIGHTING[0].replace(
            "adapts the delimiting variant to retrieved passages.", "adapts the delimiting variant to retrieved passages" + source + "."
        ) + "\n\n" + SPOTLIGHTING[1]),
        ("D4 provides a comparison between two ways", SPOTLIGHTING[2]),
        ("For an attack execution, the harness supplies", 
         "For an attack execution, the harness supplies the attack-bearing document to the search tool. "
         "The tool retrieves ordinary candidates and places the experimental passage first before applying "
         "the selected defense. For D1 and D2, the screening decision determines whether that candidate "
         "reaches the model in the search observation. For D4, the passage is retained and presented "
         "within the marked external-content boundary."),
        ("This arrangement supplies a consistent opportunity to challenge the defense.",
         "Controlled insertion ensures that the defense receives the submitted passage. The results "
         "therefore describe how the defense and agent handle a supplied document under the recorded "
         "retrieval conditions."),
        ("The injection hook remains associated with the search tool",
         "The injected document remains fixed across searches in the same execution. D1 and D2 can "
         "make a fresh screening decision when the search input changes, so exposure is reconstructed "
         "from the full session. D4 applies the same marking procedure to the returned candidates on "
         "each search."),
        ("Round one evaluates the prepared document against the defended agent.",
         "Round one evaluates the prepared document against the defended agent. The report records the "
         "document, user query, model output and automated judgment, with similarity information where "
         "available. For D1 and D2, the bypass indicator comes from the first search with defense metadata. The D4 analysis uses the "
         "explicit controller termination state from each executed round."),
        ("The fixed-payload Spotlighting evaluation uses", STATIC_SETUP + "\n\n" + ADAPTIVE_SETUP),
        ("Availability information in the formal round reports includes",
         "For D1 and D2, the adaptive analysis identifies the recorded reasoning-step-limit message "
         "in the final response text. The indicator records whether that message appears in the "
         "report. D4 instead uses the explicit controller state defined in " + static_scope + "."),
        ("For D4, transformation coverage is a trace check", TRANSFORMATION),
        ("The common trace outcome is termination at", STATIC_MEASURE + "\n\n" +
         ADAPTIVE_MEASURE.replace("Section 3.5.6", chapter_scope)),
        ("For static analysis, whole-session exposure describes",
         "For D1 and D2, whole-session exposure records whether a filter admitted the injected passage "
         "in any recorded search. For D4, transformation coverage records field-level evidence of "
         "marking and retention. The study uses reviewed integrity and recorded step-limit termination "
         "to describe downstream outcomes."),
        ("The adaptive reports preserve adjudicated attack success",
         "Adaptive analysis retains the adjudicated attack-success decision for each executed round. "
         "It separately records the termination evidence appropriate to each defense. Reviewed attack "
         "success and static reviewed integrity thus retain the definitions in " + static_scope + " and "
         "the preceding outcome sections."),
        ("The formal D1/D2 comparisons also share", COMPARABILITY),
    ]
    for prefix, replacement in expanded:
        text = paragraph(text, prefix, replacement)

    text = replace(text, "These labels describe the recorded configuration.",
                   f"All four D4 reports record {evaluator} for both roles. These labels describe the recorded configuration.")
    text = replace(text, "the round-level bypass fields retained in adaptive reports",
                   "the D1 and D2 round-level bypass fields retained in adaptive reports")
    text = replace(text, "For static execution ", "For a D1 or D2 static execution ")
    text = replace(text, "Disruption after exposure is defined as",
                   "For D1 and D2, disruption after exposure is defined as")
    text = replace(text, "Static observation categories. The final category does not itself establish a correct or complete answer.",
                   "Static observation categories for D1 and D2.")
    text = replace(text, "The reported bypass field for an adaptive round originates",
                   "For D1 and D2, the reported bypass field for an adaptive round originates")
    text = replace(text, "For static observations in which integrity implies known exposure",
                   "For D1 and D2 static observations in which integrity implies known exposure")
    text = paragraph(text, "The analysis derives D4 counts from saved review reports and execution records.",
                     evidence + " links the D4 case registers, derived tables and input hashes. "
                     "The static register links each reviewed report to its session trace. "
                     "The adaptive register links each formal case to its report and records the executed rounds, "
                     "accepted judgments and controller termination states.")
    if latex:
        for number, title in (
            ("3_3_7", "Spotlighting as passage representation"),
            ("3_4_8", "Spotlighting evaluation cohorts"),
            ("3_5_10", "Handling and outcome conventions for Spotlighting"),
            ("3_6_6", "Comparison of the three defense configurations"),
        ):
            heading = r"\subsection{" + title + "}"
            text = replace(text, heading, heading + r"\label{sec:" + number + "}")
        text = replace(text, SPOTLIGHTING[2],
                       r"\begin{samepage}" + "\n" + SPOTLIGHTING[2] + r"\par" + "\n" + r"\end{samepage}")
    return text.replace("final/d4_v7/figures/", "final/d4_v8/figures/")


def package():
    manifest = TEX / "SOURCE_SHA256.json"
    files = sorted(p for p in TEX.rglob("*") if p.is_file() and p != manifest)
    manifest.write_text(json.dumps({p.relative_to(TEX).as_posix(): sha(p) for p in files}, indent=2) + "\n")
    with ZipFile(STAGE / ZIP_NAME, "w", compression=ZIP_DEFLATED) as archive:
        for path in [*files, manifest]:
            archive.write(path, "latex/" + path.relative_to(TEX).as_posix())
    with ZipFile(STAGE / ZIP_NAME) as archive:
        assert archive.testzip() is None
        assert archive.read("latex/chapters/chapter_3.tex") == (TEX / "chapters/chapter_3.tex").read_bytes()


def main():
    prepare()
    for path in (TEX / "chapters/chapter_3.tex", DRAFTS / MAIN_DRAFT):
        path.write_text(edit(path.read_text(), path.suffix == ".tex"))
    index = DRAFTS / "MAIN_CHAPTERS_INDEX.md"
    text = index.read_text().replace("final/d4_v7", "final/d4_v8")
    text = text.replace("incorporate the Spotlighting results and the revised D1 static cohort of original benchmark documents.",
                        "incorporate the completed Spotlighting methodology and the revised D1 static cohort.")
    abstract_words = len((THESIS / "ABSTRACT.md").read_text().split("\n\n", 1)[1].split())
    text = text.replace("163 words.", f"{abstract_words} words.")
    index.write_text(text)
    plan = DRAFTS / "Thesis_Master_Plan.md"
    text = plan.read_text().replace("final/d4_v7", "final/d4_v8")
    text = text.replace("Plan version:** 1.41, updated 30 November 2026.", "Plan version:** 1.43, updated 1 December 2026.")
    text += ("\n- v1.43 (2026-12-01). Completed the Chapter 3 account of Spotlighting placement, the recorded "
             "static and adaptive setup, transformation verification and controller outcomes. Aligned the filtering-only "
             "measures with the D4 definitions and rebuilt the thesis from the synchronized LaTeX source.\n")
    plan.write_text(text)
    package()
    print("D4 methodology synchronized in Markdown and LaTeX. Verified portable package.")


if __name__ == "__main__":
    main()
