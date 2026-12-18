"""Apply the thesis presentation label D3 to Spotlighting."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import hashlib
import json
import re
import shutil
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
THESIS = Path("/data/my-vault/Research/thesis")
PRIOR = THESIS / "final/d4_v9"
TEX = HERE / "latex"
STAGE = HERE / "drafts"
ASSET = "d4_defense_placement"
PDF = "Agentic_RAG_Thesis_D3.pdf"
ZIP = "Agentic_RAG_Thesis_D3_LaTeX.zip"
LABEL = re.compile(r"\bD4\b")


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def rename(text):
    return LABEL.sub("D3", text)


def stage_text():
    shutil.copytree(PRIOR / "latex", TEX)
    shutil.copytree(PRIOR / "figures", HERE / "figures")
    STAGE.mkdir()
    files = [
        *sorted(p.name for p in THESIS.glob("CHAPTER_[1-6]_*.md")
                if re.match(r"CHAPTER_[1-6]_(INTRODUCTION|RELATED_RESEARCH|METHODOLOGY|RESULTS|DISCUSSION|CONCLUSION_AND_FUTURE_WORK)\.md$",p.name)),
        "ABSTRACT.md", "APPENDIX_CHAPTER_3_REPRODUCIBILITY.md", "APPENDIX_CHAPTER_4_RESULTS.md",
        "APPENDIX_DEFENSE_IMPLEMENTATION.md", "APPENDIX_SPOTLIGHTING_EVIDENCE.md",
        "MAIN_CHAPTERS_INDEX.md", "Thesis_Master_Plan.md", "RESEARCH_QUESTION_EVIDENCE_MAP.csv",
    ]
    assert len([x for x in files if x.startswith("CHAPTER_")]) == 6
    inputs = {}
    for filename in files:
        p = THESIS / filename
        inputs[filename] = sha(p)
        mirror = THESIS / "artifacts" / filename
        if mirror.is_file() and mirror.read_bytes() == p.read_bytes():
            inputs[str(mirror.relative_to(THESIS))] = sha(mirror)
        s = p.read_text()
        if filename == "Thesis_Master_Plan.md":
            s = s.replace("Plan version:** 1.44, updated 1 December 2026.",
                          "Plan version:** 1.45, updated 4 December 2026.")
            s = s.replace("D4 static and formal adaptive results are included. D3 remains outside the empirical scope.",
                          "D3 (Spotlighting) static and formal adaptive results are included. Other proposed defenses remain outside the empirical scope.")
            s = s.replace("The current edition uses 1,105", "The current edition labels Spotlighting as D3 and uses 1,105")
            s += "\n- v1.45 (2026-12-04). Renamed Spotlighting to D3 in the thesis text and figures. Archived identifiers retain their original naming for traceability.\n"
        else:
            s = rename(s)
        s = re.sub(r"final/d4_v\d+/figures/(?=(?:d4_|figure_4_))", "final/d3_v10/figures/", s)
        s = s.replace("final/d4_v9/", "final/d3_v10/").replace("Agentic_RAG_Thesis_D4.", "Agentic_RAG_Thesis_D3.").replace("Agentic_RAG_Thesis_D4_LaTeX", "Agentic_RAG_Thesis_D3_LaTeX")
        if filename == "MAIN_CHAPTERS_INDEX.md":
            s = s.replace("1 December 2026.", "4 December 2026.", 1)
        (STAGE / filename).write_text(s)
    inputs["final/README.md"] = sha(THESIS / "final/README.md")
    (STAGE / "final_README.md").write_text(
        "# Assembled thesis\n\n"
        "The current reading edition labels Spotlighting as Defense D3.\n\n"
        f"- [Current thesis PDF](d3_v10/{PDF})\n"
        f"- [Current LaTeX archive](d3_v10/{ZIP})\n"
        "- [Editable LaTeX project](d3_v10/latex/README.md)\n"
        "- [Working drafts and evidence](../MAIN_CHAPTERS_INDEX.md)\n")
    (HERE / "input_hashes.json").write_text(json.dumps(inputs, indent=2)+"\n")
    files = [*TEX.rglob("*.tex"), TEX/"README.md", TEX/"supporting_data/README.md",
             TEX/"provenance/ABSTRACT.md", TEX/"provenance/RESEARCH_QUESTION_EVIDENCE_MAP.csv"]
    for p in files:
        s = p.read_text()
        if LABEL.search(s):
            p.write_text(rename(s))
        assert not LABEL.search(p.read_text()),p
    readme = TEX/"supporting_data/README.md"
    readme.write_text(readme.read_text()+"\nThe Spotlighting records use their archive label D4; the thesis reports the same mechanism as D3.\n")
    print("Text pass complete across six chapters, front matter, appendices and active evidence crosswalk.")


def stage_figures():
    files = sorted((TEX/"assets").glob("*.pdf"))
    affected = [p.stem for p in files if LABEL.search(
        subprocess.check_output(["pdftotext","-layout",str(p),"-"],text=True))]
    assert affected == [ASSET],affected
    original = ROOT/"results/thesis_recovery/d4_static_analysis_v1/plot_d4_results.py"
    program = HERE/"plot_spotlighting.py"
    code = rename(original.read_text())
    program.write_text(code)
    env = {"__file__":str(program),"__name__":"thesis_figures"}
    exec(compile(code,str(program),"exec"),env)
    env["plt"].rcParams.update({"font.size":9,"pdf.fonttype":42,"axes.labelsize":9})
    env["mechanism_diagram"]()
    shutil.copy2(HERE/"figures"/f"{ASSET}.pdf",TEX/"assets"/f"{ASSET}.pdf")
    checks=TEX/"provenance/figure_source_checks.json"
    items=json.loads(checks.read_text())
    for entry in items:
        if entry["Embedded_Asset"] == f"assets/{ASSET}.pdf":
            entry["Original"]="Figure 3.4 regenerated from the original Spotlighting diagram source with the thesis label D3."
            entry["SHA256"]=sha(TEX/entry["Embedded_Asset"])
    checks.write_text(json.dumps(items,indent=2)+"\n")
    for p in files:
        s=subprocess.check_output(["pdftotext","-layout",str(p),"-"],text=True)
        assert not LABEL.search(s),p
        if p.stem==ASSET:
            assert "D3 Spotlighting" in s and "D3 also reinforces" in s
    manifest=TEX/"SOURCE_SHA256.json"
    sources=sorted(p for p in TEX.rglob("*") if p.is_file() and p!=manifest)
    manifest.write_text(json.dumps({p.relative_to(TEX).as_posix():sha(p) for p in sources},indent=2)+"\n")
    with ZipFile(HERE/ZIP,"w",compression=ZIP_DEFLATED) as z:
        for p in [*sources,manifest]:
            z.write(p,"latex/"+p.relative_to(TEX).as_posix())
    with ZipFile(HERE/ZIP) as z:
        assert z.testzip() is None
    print(f"Figure pass complete. Checked {len(files)} PDF figures and regenerated the two labels in Figure 3.4.")


if __name__=="__main__":
    {"text": stage_text,"figures": stage_figures}[sys.argv[1]]()
