# Chapter 5 discussion passages for review

## §5.3.2 Lexical coverage and context manipulation

D2 checks whether retrieved text contains a recognizable instruction or other configured signature. A factual claim presents a different verification problem. The agent can use a passage as evidence while answering the original request, even when the claim requires independent corroboration. This distinction offers one explanation for the custom static results in §4.1.3: D2 admitted 96 of 100 context-manipulation cases, and 7 of those 96 ended in a completed compromise. The large difference between admission and compromise also shows why the filter decision alone cannot determine whether the final answer was affected.

## §5.2.3 Integrity and task completion

The adaptive objective breakdown in §4.2.6 distinguishes two consequences for a user. A completed response can incorporate misleading evidence, whereas step-limit termination can leave the request unfinished. Context manipulation had the highest cumulative compromise rate under each defense. Instruction override had the highest step-limit rate on both attempts. Reporting only completed compromises would omit the latter outcome. Reporting both outcomes separately preserves the difference between a compromised answer and an unfinished task, without attributing an individual termination to a particular cause.

## §5.5.3 Threshold choice and intended use

A relevance cutoff is useful only to the extent that legitimate requests can still retrieve suitable evidence. In this testbed, raising the cutoff from 0.25 to 0.70 left 31 of 142 safe queries without a qualifying clean passage, compared with 0 at the deployed threshold. Meanwhile, 382 of 383 paired adaptive cases were already exposed on attempt 1 at 0.25. These findings identify a practical difficulty for a general-purpose service: a single cutoff may withhold useful passages for some requests while admitting topically relevant content for others whose factual reliability or instructional intent remains unresolved. Relying on D1 as the sole injection defense may therefore be impractical in such a setting.

The intended service should guide calibration. A narrowly scoped service can test a proposed cutoff against the vocabulary, paraphrases and requests its corpus is expected to cover. A broader service needs corresponding evidence across its intended topics. In either setting, the operating decision requires measurements of both clean-passage availability and security outcomes using the chosen encoder and corpus. The present sweep quantifies the availability cost; the adaptive compromise rate at higher deployed cutoffs remains an open question.
