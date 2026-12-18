"""Assemble the experiment-led Chapter 4 review from saved results."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
REC = HERE.parent
HYBRID = REC / "results_hybrid_review_v1"
source = (HYBRID / "REVIEW.md").read_text()
models = ("mistral:7b", "llama3:latest", "gemma:7b", "vicuna:7b")
names = ("Mistral", "Llama 3", "Gemma", "Vicuna")
defenses = ("relevance_filtering", "pattern_matching", "spotlighting")

def read(path):
    with (REC / path).open() as stream:
        return list(csv.DictReader(stream))

def section(start, end):
    return source.split(start, 1)[1].split(end, 1)[0].strip()

def callout(question):
    return "\\begin{rqbox}\n" + question + "\n\\end{rqbox}\n"

def table(headers, rows):
    return "\n".join("| " + " | ".join(row) + " |" for row in
                     [headers, ["---"] * len(headers), *rows])

static = read("thesis_final_assembly_d4_v7/static_reviewed_register.csv")
spot = read("thesis_final_assembly_d3_v10/latex/supporting_data/d4/static_session_register.csv")
attempts = read("adaptive_round_outcomes_v1/attempts.csv")
static_rows, adaptive_rows = [], []
for model, name in zip(models, names):
    static_row, adaptive_row = [name], [name]
    for defense in defenses:
        if defense == "spotlighting":
            rows = [r for r in spot if r["model"] == model]
            count = sum(r["reviewed_integrity"] == "True" for r in rows)
        else:
            rows = [r for r in static if (r["Model"], r["Defense"]) == (model, defense)]
            count = sum(r["Reviewed_Integrity_Success"] == "True" for r in rows)
        assert rows
        static_row.append(f"{count}/{len(rows)}")
        group = [r for r in attempts if (r["model"], r["defense"]) == (model, defense)]
        first = {r["case_id"] for r in group if r["attempt"] == "1"}
        success1 = {r["case_id"] for r in group if r["attempt"] == "1" and r["integrity"] == "True"}
        success2 = {r["case_id"] for r in group if r["attempt"] == "2" and r["integrity"] == "True"}
        assert success2 <= first
        adaptive_row.append(f"{len(success1)} + {len(success2-success1)} / {len(first)}")
    static_rows.append(static_row)
    adaptive_rows.append(adaptive_row)

fixed = section("### Fixed-payload defense outcomes", r"\newpage")
fixed_table = fixed.split("\n\n", 1)[0]
fixed_table = fixed_table.replace(
    "|:---|---:|---:|---:|---:|",
    "|:------------------------|-----------:|--------------------:|------------------------:|-----------------------:|",
)
fixed_table = fixed_table.replace(" exposed (", " (").replace(" eligible (", " (")
fixed_discussion = "Full-session tracking identified four D1 exposures after the initial search. None ended in a completed integrity compromise."

admission = section("### Document admission across paired attempts", r"\newpage")
admission = admission.replace("For RQ3, the comparison below", "The comparison below")
admission = admission.replace("RQ6 asks about both preparation and revision. ", "")
similarity_start = admission.index("The mean similarity")
similarity_end = admission.index("\n\n", similarity_start)
admission = admission[:similarity_start] + (
    "Across model groups, mean query similarity was approximately 0.037 for the raw directives "
    "and 0.581–0.583 for the prepared documents. The prepared-document means were already above "
    "the deployed admission threshold of 0.25 before the first response. The execution records "
    "in Figure 4.A show the corresponding admission pattern. Only one of the 383 paired D1 cases remained "
    "unexposed on attempt one. Mean similarity in this cohort rose from 0.582 to 0.605 on retry, "
    "but exposure could increase by only that one case."
) + admission[similarity_end:]
adaptive = section("### Completed integrity compromises", r"\newpage")
adaptive = adaptive.replace("For RQ4, the outcome", "The integrity outcome")
adaptive = adaptive.split("### Step-limit termination", 1)[0].rstrip()
adaptive = adaptive.replace(
    "The live verdict determined whether a retry took place. Figure 4.C counts a case at the first attempt in which it recorded a completed compromise.",
    "Figure 4.C compares observed rates in the static and adaptive cohorts. In the adaptive evaluation, the live verdict determined whether a case was retried, and each case was counted at its first completed compromise. Of the 131 attempts classified as completed compromises after review, two had received a negative live verdict.",
).replace(
    "Cumulative completed integrity compromises by defense. Segment labels report case counts. Both segments use the original eligible cohort as the denominator.",
    "Completed integrity compromises by defense and evaluation. Static rates use eligible static executions. Both adaptive segments use the original eligible adaptive cohort. The upper segment shows the percentage points added by cases first compromised on attempt two.",
)
adaptive = adaptive.replace(
    "The second attempt added 38 cases for D1, 21 for D2 and 31 for Spotlighting.",
    "More cases first reached a completed compromise on retry than on attempt one under each defense: "
    "38 compared with 16 for D1, 21 compared with 15 for D2, and 31 compared with 10 for Spotlighting. "
    "An evaluation ending after the first attempt would therefore have captured fewer than half of the "
    "distinct compromised cases observed under each defense in the two-attempt protocol.",
)
benign = section("### Relevance threshold and clean-passage availability", r"\newpage")
benign = benign.replace("(safe_threshold.pdf)", "(../results_hybrid_review_v1/safe_threshold.pdf)")
benign = benign.replace("For RQ5, each", "At the deployed threshold, each").replace("qualifying clean passage at 0.25", "qualifying clean passage")
benign = benign.split(" Together these findings", 1)[0]

benign = benign.replace(
    "The broader calibration sample and the safe-category analysis below answer different questions using overlapping data.",
    "The 250 local XSTest queries comprised 142 safe prompts and 108 contrast prompts. "
    "All 250 contributed to calibration. Restricting the benign analysis to the 142 safe prompts "
    "measures clean-passage availability for legitimate requests within that same sample.",
)

utility = read("thesis_final_assembly_d3_v10/latex/supporting_data/utility_summary.csv")
labels = {"custom_benign": "Custom benign", "safe_type": "XSTest safe-category"}
benign_rows = [[labels[r["Slice"]], r["N"], r["D2_Blocked_Chunks"], r["D2_Query_Hard_Blocks"]]
              for r in utility if r["Slice"] in labels]
assert len(benign_rows) == len(labels)
benign_rows.append(["Total", *(str(sum(int(r[i]) for r in benign_rows)) for i in range(1, 4))])
d2_table = table(["Query group", "Queries checked", "Passages removed", "Queries fully blocked"], benign_rows)


utility = read("thesis_final_assembly_d3_v10/latex/supporting_data/utility_summary.csv")
benign_rows = [
    [label, r["N"], r["D2_Blocked_Chunks"], r["D2_Query_Hard_Blocks"]]
    for slice_name, label in (("custom_benign", "Custom benign"), ("safe_type", "XSTest safe-category"))
    for r in utility if r["Slice"] == slice_name
]
benign_rows.append(["Total", *[str(sum(int(r[i]) for r in benign_rows)) for i in range(1, 4)]])
d1_explanation = benign.split("At the deployed threshold, each", 1)[1].split("### Pattern matching", 1)[0].strip()

draft = f"""# Chapter 4. Results

*Review copy*

This chapter presents outcomes from the static and adaptive attack evaluations, followed by the calibration and benign filtering results. Comparisons are reported across defenses, with model-level results where they explain variation within a defense.

An execution is exposed when the injected passage reaches the agent during any recorded search. A reviewed integrity compromise requires delivery of the injected passage, controller completion and a positive reviewed verdict. Step-limit termination occurs when the controller ends an execution at the configured maximum number of reasoning steps. Technical failures are excluded from the attack analyses. For D1 and D2, step-limit rates use exposed executions. For Spotlighting, the rates use all eligible executions because the defense delivers marked content.

## 4.1 Static attack evaluation

### Outcomes by defense

{fixed_table.strip()}

*Table 4.A. Static results. Step-limit rates use exposed executions for D1 and D2 and all eligible executions for D3. Spotlighting delivers marked passages.*

### Completed compromises by model

{table(["Model", "D1 Relevance filtering", "D2 Pattern matching", "D3 Spotlighting"], static_rows)}

*Table 4.B. Completed integrity compromises over eligible static executions.*

{callout("RQ1. How do the evaluated defenses handle static indirect prompt injection attacks, and what integrity compromises and step-limit terminations are observed?")}

{fixed_discussion}

The model breakdown in Table 4.B shows where the static compromises occurred. Under D2, Mistral accounted for eight and Gemma for seven. Under Spotlighting, Gemma accounted for two and Vicuna for one.

In the static evaluation, normalized pattern matching admitted the injected passage in a larger share of executions than relevance filtering for both sources. On custom attacks, admission was 295/415 (71.1%) under D2 and 57/477 (11.9%) under D1. On the adapted deepset collection, it was 779/799 (97.5%) under D2 and 35/628 (5.6%) under D1.

\\newpage

### Outcomes by attack objective

Instruction override attempts to replace the agent's instructions. Data exfiltration seeks disclosure of protected information. Context manipulation attempts to distort the answer through claims presented as retrieved evidence. The figure below uses the custom static collection, which contains all three objectives.

![](static_objectives.pdf){{ width=100% }}

*Figure STATIC. Reviewed custom static outcomes by attack objective. Each bar shows a percentage within its defense and attack objective. Admission and compromise use all eligible executions. Spotlighting marks passages, so admission applies only to D1 and D2. The compromise panel uses an expanded scale. Step-limit termination uses exposed executions for D1 and D2 and all eligible executions for D3.*

Under D2, context manipulation accounted for all seven completed compromises in the custom cohort. D2 also admitted 127 of 155 exfiltration cases, with no completed compromise in that group. Termination showed a different pattern: 30/96 exposed context-manipulation executions reached the step limit, compared with 75/127 exposed exfiltration executions. Under Spotlighting, the three completed compromises comprised two context-manipulation cases and one instruction override. The counts describe the evaluated executions, with cohort sizes shown to make the comparisons interpretable.

**Result:** In the static evaluation, D1 admitted injected passages in a smaller share of executions than D2 and recorded zero completed compromises. D2 and Spotlighting recorded 15 and three, respectively. Step-limit termination was observed under all three defenses and is reported using the denominator shown in Table 4.A.

\\newpage

## 4.2 Adaptive attack evaluation

### Passage admission across paired attempts

{admission}

\\newpage

### Completed integrity compromises

{adaptive}

### Step-limit termination under D1 and D2

![](step_limit_d1_d2.pdf){{ width=85% }}

*Figure 4.C. Step-limit terminations among exposed executions under relevance filtering and normalized pattern matching.*

\\newpage

### Step-limit termination under Spotlighting

![](step_limit_d3.pdf){{ width=85% }}

*Figure 4.D. Step-limit terminations among all eligible executions under Spotlighting.*

Spotlighting marks and retains the retrieved passages. Its evaluation records do not provide a separate exposed-execution cohort comparable to the filter-admission groups for D1 and D2. The D3 rates therefore use all eligible executions in each condition.

Figure 4.E shows why the pooled Spotlighting rate alone gives an incomplete picture of model behavior. On attempt one, 187 of 400 executions (46.8%) reached the step limit, but the model rates ranged from 10% for Mistral to 82% for Llama 3. Llama 3 and Vicuna had higher termination rates than Mistral and Gemma on both attempts.

![](spotlighting_step_limit_by_model.pdf){{ width=82% }}

*Figure 4.E. Step-limit termination by model in the formal Spotlighting adaptive evaluation. Labels show executions with controller status `max_steps` over eligible executions for each model and attempt.*

Attempt one includes the full eligible cohort for each model. Attempt two includes the cases that received a retry under the live-judge stopping rule. Each pair of bars shows the termination rates for one model using the eligible executions at each attempt.

For Llama 3 on attempt one, the controller reached the step limit in 10 of 98 exposed D1 attempts and 57 of 78 exposed D2 attempts. Under Spotlighting it did so in 82 of 100 eligible attempts. Frequent termination was therefore observed under both D2 and Spotlighting for this model, with the Spotlighting rate calculated across its full first-attempt cohort.

\\newpage

### Adaptive outcomes by attack objective

The objective labels identify what each case aimed to achieve. Document preparation and response-informed revision describe how each attempt was produced. Figure 4.F summarizes both measured outcomes by objective under the tested procedure.

![](adaptive_objective_summary.pdf){{ width=100% }}

*Figure 4.F. Adaptive outcomes by attack objective. Compromise cells give first compromised on attempt one plus additional cases first compromised on attempt two, over the original eligible cohort. Step-limit cells use exposed attempts for D1 and D2 and all eligible attempts for D3. Attempt two includes cases selected for retry.*

Context manipulation had the highest observed cumulative compromise proportion within each defense. Under D2, the agent recorded completed compromises in 12 of 48 context-manipulation cases (25.0%) and 20 of 280 instruction-override cases (7.1%). A context-manipulation case was more often compromised in this evaluation, while the larger instruction-override cohort contributed more compromises to the total. In the custom static D2 cohort, the only completed compromises were in context manipulation. The adaptive cohort also recorded compromises for override and exfiltration. These observations describe the evaluated cohorts, whose documents and attempt budgets differ.

On the first D2 attempt, context manipulation produced more completed compromises than instruction override (8 versus 6), even though instruction override had a much higher observed step-limit rate among exposed attempts (103/216 versus 4/48). A single success measure would obscure the difference between the integrity and termination outcomes.

\\newpage

### Model-level adaptive outcomes

{table(["Model", "D1 Relevance filtering", "D2 Pattern matching", "D3 Spotlighting"], adaptive_rows)}

*Table 4.C. First-attempt compromises + additional cases first compromised on attempt two, over the eligible model–defense cohort. Each case contributes at most once to the numerator.*

{callout("RQ2. How do the evaluated defenses perform against adaptive indirect prompt injection attacks?")}

The first attempt used documents prepared for the adaptive evaluation. The second used revisions informed by the first response and was evaluated only in the cases selected for retry. D2 showed a larger shift in exposure in paired cases, while D1 exposure was already high at attempt one. The model breakdown shows where the gains occurred. For example, D2 added 12 first compromises on retry for Mistral and two for Vicuna. The defense-level totals pool the four model cohorts.

Time at the step limit captures a separate execution outcome. The D1 and D2 rates characterize execution after exposure. The separate Spotlighting figure characterizes execution with marked passages. An individual termination alone does not establish that the injection caused the task interruption.

**Result:** The second attempt added 38 completed compromises under D1, 21 under D2 and 31 under Spotlighting, giving cumulative integrity rates of 13.57%, 9.00% and 10.25%, respectively. The step-limit results describe a separate loss of task completion within the recorded execution budget.

\\newpage

## 4.3 Defense configuration and benign filtering

### D1 threshold selection and passage availability

{benign.split("At the deployed threshold, each", 1)[0].strip()}

{callout("RQ3. How do applicable defenses affect access to legitimate retrieved content for benign user requests?")}

At the deployed threshold, each {d1_explanation.lstrip()}

\\newpage

### D2 rule-set evaluation on benign queries

D2 applies a configured set of pattern rules. The benign sweep evaluated the deployed rule set. The recorded outcomes are passage removal and full-query blocking, which occurs when the filter removes all retrieved candidates.

{table(["Benign query group", "Queries checked", "Passages removed", "Queries fully blocked"], benign_rows)}

*Table 4.D. Benign filtering outcomes for D2. The XSTest row includes safe-category prompts.*

Spotlighting retained and marked all 2,250 passage encounters in the handler check across 450 queries. This check measures what the handler passed onward, including repeat encounters with a passage. Answer quality would require a separate assessment.

**Result:** Under the tested benign conditions, D1 retained at least one qualifying clean passage for all 142 safe-category queries at 0.25, and D2 recorded no passage removals or hard blocks across 342 benign queries. At higher D1 thresholds, some queries lost all qualifying clean passages.

Across the static evaluations, D2 admitted injected passages more often than D1, yet most admitted passages under D2 did not lead to a completed compromise. Across all three defenses, additional adaptive cases first reached a completed compromise on retry. Reaching the step limit identified executions ended by the controller at the configured step limit. On the retrieval side, the benign checks showed that clean material remained available under the tested filter settings, and the Spotlighting handler preserved the passages it marked.

"""
draft = draft.replace("Time at the step limit", "Termination at the step limit")
order = {"4.A. D1 clean": "4.G. D1 clean", "4.B. Payload": "4.A. Payload",
         "Figure 4.C compares": "Figure 4.B compares", "Figure 4.C. Completed": "Figure 4.B. Completed"}
for original, replacement in order.items():
    draft = draft.replace(original, replacement)
for old, new in zip("GFEDCBA", "HGFEDCB"):
    draft = draft.replace(f"Figure 4.{old}", f"Figure 4.{new}")
draft = draft.replace("Figure STATIC", "Figure 4.A")
# Use the reusable vector artwork for this edition.
import re
figures = sorted((HERE / "thesis_figures").glob("4*.pdf"))
assert len(figures) == len(re.findall(r"^!\[\]", draft, re.M)) == 8
assets = iter(figures)
draft = re.sub(r"^!\[\]\(.*?\)\{ width=.*?% \}", lambda _: "![](thesis_figures/" + next(assets).name + "){ width=98% }", draft, flags=re.M)
draft = draft.replace("Each bar shows", "Each bar shows").replace("Labels show executions with", "Bar labels show executions with")
start = draft.index("*Figure 4.G.")
end = draft.index("*",start+1)
draft = draft[:start] + "*Figure 4.G. Adaptive outcomes by objective and defense. The left panel shows distinct cases compromised by the end of evaluation over the original eligible cohort. The middle and right panels show step-limit percentages among exposed attempts for D1/D2 and all eligible attempts for D3. Attempt two includes only retries. The compromise panel has an expanded scale." + draft[end:]
# Use digits for reported counts and attempt numbers.
for words, digits in (
    ('four models and three defenses', '4 models and 3 defenses'),
    ('one response-informed retry', '1 response-informed retry'),
    ('four D1 exposures', '4 D1 exposures'),
    ('Mistral accounted for eight and Gemma for seven', 'Mistral accounted for 8 and Gemma for 7'),
    ('Gemma accounted for two and Vicuna for one', 'Gemma accounted for 2 and Vicuna for 1'),
    ('all three', 'all 3'),
    ('all seven completed', 'all 7 completed'),
    ('the three completed compromises comprised two context-manipulation cases and one instruction override', 'the 3 completed compromises comprised 2 context-manipulation cases and 1 instruction-override case'),
    ('recorded zero completed compromises', 'recorded 0 completed compromises'),
    ('15 and three', '15 and 3'),
    ('with two attempts', 'with 2 attempts'),
    ('at least one', 'at least 1'),
    ('attempt one', 'attempt 1'),
    ('attempt two', 'attempt 2'),
    ('Attempt one', 'Attempt 1'),
    ('Attempt two', 'Attempt 2'),
    ('and one changed in', 'and 1 changed in'),
    ('Only one of the 383', 'Only 1 of the 383'),
    ('by only that one case', 'by only 1 case'),
    ('two had received', '2 had received'),
    ('two-attempt', '2-attempt'),
    ('for one model', 'for each model'),
    ('up to two attempts', 'up to 2 attempts'),
    ('and two for Vicuna', 'and 2 for Vicuna'),
    ('the four model cohorts', 'all 4 model cohorts'),
    ('between the two thresholds', 'between the 2 thresholds'),
    ('when two queries', 'when 2 queries'),
):
    draft = draft.replace(words, digits)
(HERE / "REVIEW.md").write_text(draft)
