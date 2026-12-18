# Methodology opening sections — revision v2

Date: 14 November 2026. Status: ready for user review. Supersedes the v1 review draft; the original manuscript and v1 are preserved.

## Responses to the nine review comments

1. Expanded ReAct with Thought/Action/Observation definitions, an illustrative tool sequence and its injection trust boundary. Chapter 2 §2.1 will explain LLM → RAG → agentic RAG foundations and contrast retrieval-and-answer with iterative tool use.
2. Added configuration rationale. Operational suitability is distinguished from documented experimental calibration; exact numeric settings are not retrospectively described as optimized.
3. Defined embeddings, sentence-transformer encoding, vector indexing, FAISS and cosine similarity. Explained their division of roles and practical suitability. Chapter 2 §2.1 will provide the broader conceptual introduction.
4. Explained complementary corpus roles. The arXiv vocabulary rationale is qualitative, not a measured word-frequency or false-positive result.
5. Incorporated the researcher’s explanation: corpus augmentation addressed inadequate query–passage relevance. Usability results apply to this augmented corpus.
6. Added model-family distinctions and RAG roles with primary sources. User confirmed selection for local availability, manageable computing cost and family variety. Runtime tags remain separate from verified checkpoint identity.
7. Defined OVR, EXF and CTX, with examples grounded in the custom dataset. Chapter 2 §2.2 will explain the broader taxonomy; §3.4 covers operational delivery.
8. Loader explicitly uses deepset/prompt-injections as a proxy. BIPIA’s official repository specifies its own context and attack files. No evidence establishes a BIPIA subset. Main prose positively describes the adapted source; legacy EXT_BIPIA IDs remain in provenance only.
9. Removed all “historical” wording from this draft, reduced audit-style language and stated utility cohorts positively. Necessary measurement boundaries remain concise.

## Chapter allocation and remaining work

Chapter 2: foundations of LLMs, RAG, ReAct, embeddings, cosine similarity and vector search (§2.1); attack categories and trust boundaries (§2.2). These are planned expansions, not completed edits to Chapter 2.
Chapter 3: concrete implementation, operational choices, model selection, corpus development and dataset adaptation (this draft); D1 calibration and D2 mechanisms (§3.3); exact attack protocol (§3.4).
Appendix: runtime identifiers, corpus provenance and detailed configuration records. Appendix text is still to be written.

Next: review v2, then draft §3.3. Exact parameter-selection motivations beyond their stated operational roles need not be invented. Final APA bibliography integration remains pending; primary source links are included in the draft.

## Sources checked

- ReAct: https://arxiv.org/abs/2210.03629
- Encoder: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- FAISS: https://github.com/facebookresearch/faiss/wiki/Faiss-indexes
- Gemma: https://arxiv.org/abs/2403.08295
- Llama 3: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Mistral: https://arxiv.org/abs/2310.06825
- Vicuna: https://github.com/lm-sys/FastChat
- BIPIA provenance: https://github.com/microsoft/BIPIA
- External payload source: https://huggingface.co/datasets/deepset/prompt-injections

No model evaluations were rerun. This revision changes explanation and presentation, not empirical outcomes.
