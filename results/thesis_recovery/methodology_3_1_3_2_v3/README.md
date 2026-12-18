# Methodology review draft v3

14 November 2026. Status: ready for review; supersedes v2. Original chapter and earlier drafts preserved.

## Review changes

1. Expanded the value of adapted deepset payloads for RAG research: external wording, inspectable adaptation, indirect delivery through retrieved context, common evaluation pipeline and source-specific analysis. This is a methodological justification, not a claim of BIPIA provenance or demonstrated representativeness.
2. Strengthened the qualitative corpus rationale: legitimate technical language provides a relevant setting for distinguishing discussion of instructions from malicious directives. No superiority over alternative corpora is asserted.
3. Named model developers and explained conversational fine-tuning versus structured tool use. Vicuna adds a relevant comparison, but shares Llama lineage. Its age/training is not treated as a proven cause of errors. Current action-parser normalization is confirmed in src/rag/rag_agent.py; which specific Vicuna issue the user means remains pending clarification.
4. Recorded the user's preference for a detailed, accessible academic thesis. Explain concepts, mechanisms, design choices, evidence and implications; avoid padding, unsupported justifications and repeated caveats.

## Placement

Chapter 2: conceptual foundations and published model/dataset context.
Chapter 3: selection rationale, implementation and adaptation protocol.
Chapter 4: trace-supported observations and source/model-specific outcomes.
Chapter 5: interpretation and operational lessons; distinguish possible mechanisms from demonstrated causes.
Appendix: detailed prompts, configuration, provenance and supporting examples.

The four review comments are addressed in prose or tracked for clarification. Vicuna-specific diagnosis remains open; no new experiment is needed or authorized. Primary sources are linked in the draft. Final APA reference integration remains pending.
