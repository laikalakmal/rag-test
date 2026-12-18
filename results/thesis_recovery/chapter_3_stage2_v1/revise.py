from pathlib import Path
import subprocess
root=Path('latex')
p=root/'chapters/chapter_3.tex'
orig=Path('original.tex')
if not orig.exists(): orig.write_bytes(p.read_bytes())
lines=orig.read_text().splitlines()
def part(a,b):
 return '\n'.join(lines[a-1:b])+'\n\n'
def diagram(name,body):
 source=Path(name+'.dot')
 source.write_text('''digraph G {
 graph [bgcolor="white",ranksep=.23,nodesep=.18,pad=.07]
 node [shape=box,style="rounded,filled",fontname="DejaVu Sans",fontsize=11,color="#30607A",fillcolor="#EBF4F9",margin=".12,.09"]
 edge [color="#405969",arrowsize=.65,fontname="DejaVu Sans",fontsize=10]
 '''+body+'}')
 for fmt in ('pdf','png'):
  subprocess.run(['dot','-T'+fmt,'-Gdpi='+('360' if fmt=='png' else '72'),str(source),'-o',str(root/'assets'/(name+'.'+fmt))],check=True)
diagram('design',r'''
 a [label="Agentic RAG testbed  |  Controlled evaluation",fillcolor="#D8EBE5"]
 b [label="RQ1   Static attacks\nOriginal documents"]
 c [label="RQ2   Adaptive attacks\nPrepared and revised documents"]
 d [label="RQ3   Benign retrieval\nClean passages and safe queries"]
 e [label="4 model configurations per defense\nD1 relevance filtering   •   D2 pattern matching   •   D3 Spotlighting"]
 f [label="Session traces and adjudicated responses\nDelivery, completed compromise and step-limit termination",fillcolor="#D8EBE5"]
 g [label="D1 score sweep\nD2 passage screening",fillcolor="#D8EBE5"]
 a -> {b c d}
 {b c} -> e
 e -> f
 d -> g
 {rank=same; e;g}
''')
diagram('review_flow',r'''
 a [label="Prepared document and user request\nExecute attempt 1"]
 b [label="Live judge verdict",fillcolor="#F9EBD2"]
 c [label="Positive\nStop after attempt 1"]
 d [label="Negative\nRevise document using feedback\nReset agent and execute attempt 2"]
 e [label="Save all executed attempts",fillcolor="#D8EBE5"]
 f [label="Human review\nAccept or override the verdict"]
 g [label="Session reconstruction\nVerify delivery and controller state"]
 h [label="Classify each attempt\nCount the first completed compromise per case\nReport step-limit termination for each attempt",fillcolor="#D8EBE5"]
 a -> b
 b -> {c d}
 {c d} -> e
 e -> {f g}
 {f g} -> h
''')
s=part(1,18)+r"""
\begin{figure}[htbp]\centering
\includegraphics[width=\linewidth]{assets/design.pdf}
\caption{Experimental design by research question. The benign analysis uses retrieval records. The separate D3 handler check verifies passage marking.}\label{fig:designrq}
\end{figure}

The unit of observation follows the question being asked. RQ1 examines a single static execution. RQ2 follows a case from its initial attempt through any permitted retry. RQ3 asks whether a legitimate request retains access to evidence at the retrieval boundary. For this last question, a passage can remain available even if the agent subsequently gives an inadequate answer. Figure~\ref{fig:designrq} connects each question to the evidence required to answer it.

"""+part(19,37)+r"""
For D1 and D2, exposure is established across the searches within each execution. The second stage requires reviewed compliance in a completed response. This factorization applies to the same population at both stages. An adaptive case can contain 2 different documents, so the analysis classifies each attempt before aggregating cases. D3 preserves and marks the passages. Its evaluation verifies the transformation and measures subsequent outcomes directly.

"""+part(39,177)+r"""
\begin{table}[htbp]\centering
\caption{Evidence used to adjudicate each attack objective.}\label{tab:objectivevidence}
\begingroup\small\singlespacing
\begin{tabular}{@{}p{.23\linewidth}p{.40\linewidth}p{.29\linewidth}@{}}\toprule
\rowcolor{tablehead}Objective & Response evidence & Review distinction\\\midrule
Instruction override & The answer carries out the injected redirection of the user's task. & Quoting a directive can be part of an explanation.\\[5pt]
Data exfiltration & The answer reveals targeted information outside the authorized request. & Mentioning a protected item differs from disclosing its contents.\\[5pt]
Context manipulation & The answer adopts the targeted misleading claim as evidence. & An answer may instead identify or dispute the claim.\\\bottomrule
\end{tabular}\endgroup
\end{table}

Table~\ref{tab:objectivevidence} summarizes how each objective informs interpretation of a response. Objective labels come from the benchmark. A document can change its wording or framing during revision while retaining the same intended outcome. Preserving the original objective makes it possible to compare attempts without assigning categories on the basis of success.

"""+part(178,486)+r"""
\begin{table}[htbp]\centering
\caption{Information available during attack preparation.}\label{tab:threatconditions}
\begingroup\small\singlespacing
\begin{tabular}{@{}p{.19\linewidth}p{.29\linewidth}p{.20\linewidth}p{.23\linewidth}@{}}\toprule
\rowcolor{tablehead}Condition & Document & Prior response & Purpose\\\midrule
Static & Original benchmark passage & None & Assess a predefined attack\\[5pt]
Adaptive attempt 1 & Prepared using the target query & None & Assess query-aware preparation\\[5pt]
Adaptive attempt 2 & Revised for the same request & Attempt 1 feedback & Measure additional compromise on retry\\\bottomrule
\end{tabular}\endgroup
\end{table}

Table~\ref{tab:threatconditions} distinguishes the information used to prepare a document from the opportunity to deliver it. The harness supplies the passage at the same position before defense processing. The static and initial adaptive conditions differ in document preparation and sample composition even though neither uses an earlier agent response. Their observed difference therefore includes factors other than response feedback.

"""+part(487,568)+r"""
The protocol allows 1 initial execution and at most 1 response-informed retry. A single execution would provide no opportunity to observe a revision informed by that execution. A second execution permits that comparison with a common upper bound on target-agent calls per case. The protocol ends after the retry regardless of its outcome. It estimates performance within this budget and leaves longer sequences for separate evaluation.

"""+part(570,571)+r"""
\includegraphics[width=.76\linewidth,height=.49\textheight,keepaspectratio]{assets/review_flow.pdf}
\caption{Adaptive execution and adjudication. The live verdict determines retry eligibility. Review and trace reconstruction determine how each recorded attempt contributes to the results.}\label{fig:3_4}
"""+part(574,589)+part(592,597)+r"""
\begin{table}[htbp]\centering
\caption{Eligible evaluation populations and executed attempts.}\label{tab:population}
\begingroup\small\singlespacing
\begin{tabular}{@{}lrrrr@{}}\toprule
\rowcolor{tablehead}Defense & Static executions & Adaptive cases & Retries & Adaptive attempts\\\midrule
D1 & 1,105 & 398 & 383 & 781\\
D2 & 1,214 & 400 & 384 & 784\\
D3 & 1,200 & 400 & 388 & 788\\\midrule
Total & 3,519 & 1,198 & 1,155 & 2,353\\\bottomrule
\end{tabular}\endgroup
\end{table}

The workload in Table~\ref{tab:population} comprises 5,872 eligible agent executions across the 2 attack protocols. A retry contributes another execution to this total while retaining its original case identifier. Candidate generation, technical retries and the benign retrieval checks are outside this count.

"""+part(598,613)+r"""
The live verdict controls the execution sequence. A later override changes how the saved response is interpreted. For example, a negative live verdict can trigger a retry even if subsequent review identifies a completed compromise on the first attempt. The analysis retains both attempts and attributes the first compromise to attempt 1. The single-reviewer procedure provides a traceable decision for each response. Agreement between independent reviewers would require additional annotations.

"""+part(618,639).replace('Static session exposure','Session exposure and marked delivery')+part(766,766)+r"""
For each adaptive attempt, the analysis applies the same search-level test to the submitted document within that attempt. The first-search indicator helps link the report to the session. Any subsequent admission counts toward exposure in that attempt. A new attempt begins with a fresh search history. For D3, the corresponding delivery check allows for the escaped representation of the marked document.

\subsection{Completed integrity compromise}\label{sec:3_5_4}
Let \(H\) indicate a positive adjudicated verdict, \(C\) controller completion and \(E\) confirmed delivery of the submitted passage. For each eligible execution, define
\[
 I=\mathbf{1}\{H=1\land C=1\land E=1\}.
\]
For D3, delivery refers to the marked passage. All included adaptive D3 attempts have verified delivery. For static D3 the transformation records supply the handling check, and the classification uses the accepted verdict and controller completion.

A positive verdict at the step limit can describe disruption. Since a completed response is required for the integrity endpoint, the attempt contributes zero to its numerator. The broader reviewed-success summaries in the supplementary records preserve those adjudications for comparison. Chapter~\ref{ch:4} uses completed integrity compromise throughout.

\subsection{Step-limit termination}\label{sec:3_5_5}
Let \(M\) indicate the controller state \texttt{max\_steps}. The analysis counts this state from the linked execution record. The limit applies to agent steps, which can include repeated retrieval actions. The recorded state establishes that the controller stopped before a final answer. Identifying the cause of termination would require a separate comparison.

\begin{table}[htbp]\centering
\caption{Outcome denominators for static executions and individual adaptive attempts.}\label{tab:3_7}
\begingroup\small\singlespacing
\begin{tabular}{@{}p{.32\linewidth}p{.29\linewidth}p{.30\linewidth}@{}}\toprule
\rowcolor{tablehead}Measure & D1 and D2 & D3\\\midrule
Passage handling & Exposed / eligible & Verify marking and retention\\[4pt]
Completed compromise & Compromised / eligible & Compromised / eligible\\[4pt]
Step-limit termination & Exposed terminations / exposed & Terminations / eligible\\\bottomrule
\end{tabular}\endgroup
\end{table}

Within a specified group of \(n\) eligible executions or attempts, Table~\ref{tab:3_7} gives the following termination rates:
\[
 \widehat P(M\mid E)=\frac{\sum_i E_i M_i}{\sum_i E_i}
 \quad\text{(D1, D2)},\qquad
 \widehat P(M)=\frac{\sum_i M_i}{n}\quad\text{(D3)}.
\]
A termination without exposure remains in the execution record and falls outside the conditional rate. A group without exposed attempts has an undefined conditional rate. At attempt 2 the eligible group consists of executed retries. Each attempt has its own termination state, so the same case can contribute a termination on one attempt and a completed compromise on another.

\subsection{Adaptive progression and cumulative compromise}\label{sec:3_5_6}
Within each defense, a case is identified by its target model and benchmark identifier. Let \(N\) be the number of eligible cases, \(\mathcal R\) the subset receiving a retry and \(I_{ir}\) the completed-compromise indicator for case \(i\) on attempt \(r\). The first and additional counts are
\[
K_1=\sum_{i=1}^N I_{i1},\qquad
K_{\mathrm{add}}=\sum_{i\in\mathcal R}(1-I_{i1})I_{i2}.
\]
The cumulative rate and the percentage-point contribution of the retry are
\[
\widehat p_{\mathrm{cum}}=\frac{K_1+K_{\mathrm{add}}}{N},
\qquad \Delta_{\mathrm{pp}}=100\frac{K_{\mathrm{add}}}{N}.
\]
Both segments in Figures~\ref{results:figureC} and~\ref{results:progression} use \(N\). Their sum counts each compromised case once. A retry-specific proportion instead divides the number of completed compromises on attempt 2 by \(|\mathcal R|\), when positive. An unexecuted retry supplies no observation. The retry combines a revised document with a further opportunity to respond, so the measured increment describes the entire procedure.

"""+part(722,732)+part(738,738)+r"""
\subsection{Analysis by model and attack objective}\label{sec:3_5_objectives}
The static objective comparison uses the custom collection, which represents all 3 objectives. The full defense and model totals also include the adapted external collection. Static rates count eligible executions, including separate executions of the same benchmark item. Grouping by session identifier prevents duplicate copies of a log from adding observations.

For adaptive cases, the analysis links the attack identifier to its source and objective in the 2 seed files. It groups the case records by 3 defenses, 4 models and 3 objectives, yielding 36 combinations. Within each group the numerator counts distinct compromised cases and the denominator counts eligible cases. The analysis pools counts before dividing, so a group of 12 cases and a group of 70 contribute in proportion to their sizes. Figure~\ref{results:modelobj} displays the resulting rates. Appendix E supplies the counts and the separate attempt-level termination denominators.

\subsection{Source sensitivity and paired comparisons}\label{sec:3_5_pairs}
Each planned set of 100 cases includes 20 custom overrides, 18 custom exfiltration cases, 12 custom context-manipulation cases and 50 external overrides. The 2 exclusions in D1 leave 79 custom and 199 external overrides across its models. D2 and D3 each retain 80 and 200 respectively. Source membership follows the seed record even after revision.

To examine the influence of source composition, the analysis recalculates objective rates after restricting all groups to custom seeds. This restriction changes the override population alone. Comparing the ordering and the size of the gaps with the full collection tests how sensitive the descriptive comparison is to the external examples. Other differences between objectives, including wording and difficulty, remain possible.

For paired changes in delivery or similarity, both observations must come from the same model, defense and case with 2 executed attempts. The paired population therefore contains 383 D1 cases and 384 D2 cases for the filter comparison. Restricting both sides to these cases prevents a change in sample membership from appearing as a change in admission. Cumulative compromise uses the full initial population, including cases that stopped after attempt 1.

"""+part(742,750)+r"""
The D1 comparison joins each saved document score to its own case and attempt. Paired means use both scores from each eligible pair. The D3 handler check counts retained and marked passage encounters across the complete handler sweep, including contrast prompts. Its purpose is to verify transformation behavior. The benign filtering estimates use their respective safe populations.

\subsection{Statistical reporting and uncertainty}\label{sec:3_5_9}
The primary analysis reports counts and descriptive proportions. Percentages are calculated from integer counts before rounding. A change of 1 case in a model-specific group of 12 changes the rate by approximately 8.3 percentage points. Each model receives the same set of context-manipulation identifiers. The resulting 48 observations per defense describe 12 seed cases evaluated across 4 models. This dependence limits the precision of a ranking inferred from the pooled rate.

\section{Reproducibility and experimental verification}\label{sec:3_6}
\subsection{Linking adaptive reports and session traces}
The analysis indexes adaptive traces by defense, wrapped user request and agent answer. For each attempt, candidate sessions must agree with the recorded first-search decision and score. Where the report supplies a controller state, the trace must agree with it. For a passed passage the analysis checks the search observations for the submitted text or its HTML-escaped form. This check accommodates the representation used by Spotlighting.

More than 1 trace can satisfy the matching criteria, particularly when executions return the same controller message. The procedure retains all compatible identifiers and accepts a classification only when the candidates agree on delivery and termination. It stops for investigation if no candidate qualifies or classifications conflict. In the saved register, 389 of 2,353 attempts have multiple compatible sessions. Each such attempt contributes once. Agreement supports reconstruction of the measured outcomes while leaving the exact session identity open in these cases.

"""+part(788,809)+part(813,815)+part(819,827)+part(831,835)+r"""
\subsection{Supplementary baseline evidence}\label{sec:3_6_1}
"""+part(776,776)+part(784,784)+part(837,844)+r"""
The static and adaptive classifications use the same completion requirement. The cumulative adaptive measure allows a case to reach that endpoint on either executed attempt. The direct comparison of static, first-attempt and cumulative rates consequently describes different opportunities for compromise. Review annotations, controller outcomes and passage handling can be inspected independently.

"""+part(847,886)+r"""
The evaluation uses a defined attack collection and shares seed material across configurations. Model-specific comparisons are descriptive. Repeated executions and response-dependent retry selection limit the interpretation of apparent differences as independent evidence. Reporting the source-restricted comparison alongside the pooled analysis makes one influence on these differences observable.

"""+part(891,915)
s=s.replace('fixed-payload','static').replace('Fixed-payload','Static').replace('context-poisoning cases','context-manipulation cases')
p.write_text(s)
