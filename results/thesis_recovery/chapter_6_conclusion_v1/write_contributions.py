from workflow import P,mark
body=r'''## 6.2 Contributions and Significance

### 6.2.1 Empirical contribution

The research provides a connected account of semantic and lexical screening under fixed-payload and bounded adaptive indirect injection. Calibration identifies a justified local operating choice; preparation strata show how the document can engage that choice differently; later searches reveal the temporal scope of exposure; and paired revisions connect wording changes to identifiable decisions. Reviewed outputs and termination records then describe the continuation after admission. This combination explains variation that a pooled attack-success figure would conceal.

The semantic and lexical analyses are particularly valuable together. They investigate two different document properties using explicit measurements: query-related representation and recognizable textual forms. The results show how either property can change while downstream behavior remains variable. The study thereby contributes empirical evidence for evaluating a defense according to what it actually observes, alongside the response and completion outcomes that matter to the user.

### 6.2.2 Methodological and engineering contribution

The implemented apparatus makes those relationships observable. Its controller connects generated action requests to actual tool execution, while modular defense hooks retain passage decisions and their supporting metadata. Custom objectives, an external-text adaptation and a bounded rewriting procedure provide varied material with linked case identities. The corpus and model choices make that apparatus practical within the selected computing resources, with their operational rationale documented in Chapter 3.

The analysis preserves the relationship between an execution, a case and a reviewed event. Session-level static exposure follows relevant searches; adaptive progression follows the rounds actually executed; and semantic comparisons align a saved score with its corresponding round. Original judgments and human-confirmed decisions remain traceable. These choices provide a concrete method for examining an iterative system without losing the distinction between what the controller did and how a later review interpreted it.

Versioned tables, case records, source manifests and retained inputs further support analytical reproduction. A reader can inspect the evidence underlying the thesis rather than relying exclusively on a final narrative or chart. This is a reusable research practice for subsequent defenses: preserve mechanism-specific intermediate observations while maintaining compatible outcome definitions and a clear account of the experimental unit.

### 6.2.3 Practical relevance and applicability

For researchers, the work demonstrates the value of recording the full relevant interaction and documenting attack preparation. For system designers, it shows why retaining useful content, handling source authority and completing the authorized task deserve separate attention. For evaluators, it provides examples of how admission, reviewed response and termination can yield different conclusions about the same configuration. These uses connect the implementation effort to decisions that extend beyond one aggregate benchmark score.

| Contribution | Evidence established in this study | Relevance |
|---|---|---|
| Mechanism-specific defense evaluation | D1 calibration and semantic decisions; D2 normalized signature attribution | Explain the property inspected by a defense and the context in which it operates. |
| Preparation and progression analysis | Prepared fixed documents, formal revisions, later-search cases and paired diagnostics | Preserve how an attack reaches the evaluated boundary and changes over the recorded process. |
| Distinct outcome interpretation | Session exposure, reviewed outcomes, step-limit observations and benign-content measurements | Relate security and completion without substituting one endpoint for another. |
| Inspectable experimental apparatus | Modular controller/hooks, linked datasets and records, preserved review provenance and versioned analysis | Support analytical reproduction and extension to additional mechanisms. |

*Table 6.1. Principal contributions and their relevance. The supporting results appear in Chapter 4, with their interpretation in Chapter 5 and implementation/provenance in Chapter 3.*

The significance of the thesis is this integration of implementation and explanation. It provides evidence about the recorded local configurations and a structured way to evaluate similar document/tool boundaries. The contribution remains useful when a future defense transforms or tags content, because its internal handling operation can be documented while response and completion remain explicit assessment dimensions.
'''
(P/'parts/02_contributions.md').write_text(body)
mark('C6-04','Synthesized empirical, methodological/engineering and practical contributions, with a compact evidence-to-value table and applicability grounded in the current apparatus.',['parts/02_contributions.md'])
print('Contribution section words:',len(body.split()))
