# Chapter 4 replacement for d3_v10

The chapter uses the current thesis preamble, three revised research questions and the reviewed static and formal adaptive populations. Tables and figures use the thesis numbering system: the review figures 4.A–4.H correspond to Figures 4.1–4.8, and review tables 4.A–4.D correspond to Tables 4.1–4.4. The standalone PDF starts its page numbering at 1. The full thesis supplies continuous page numbers.

## Integration

Work in a copy of the d3_v10 LaTeX directory. Copy the supplied chapters/chapter_4.tex and assets/results_ch4/ into the corresponding locations. The existing main.tex already includes this chapter. Run python3 update_v10_references.py /path/to/latex-copy to retarget incoming links in the other chapters and appendices, then build with latexmk -xelatex main.tex. The helper checks that each affected source matches the released version before applying its reference updates. The chapter and these link changes were compiled together in a separate copy of d3_v10.

## Editorial alignment before submission

The existing introduction, discussion and conclusion still use the earlier six-question structure. Align the abstract, Chapters 1, 3, 5 and 6, and the appendix descriptions with the three chapter questions and the controller-confirmed integrity endpoint before submitting the full thesis. In particular, the earlier adaptive reviewed-success measure can include step-limit outcomes. Chapter 4 reports completed integrity compromises and terminations separately. Appendix B includes several breakdowns under the earlier measure. Label those explicitly wherever retained. The cross-reference helper only updates pointers; these substantive revisions require a separate editorial pass.
