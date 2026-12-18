# Verified references and terminology

Primary-source pages were inspected during execution on 15 November 2026. The entries below identify the facts used; they do not establish historical runtime identity. Existing Youden and OWASP references remain in the chapter; new rule provenance is attributed to local implementation/design records.

- **ReAct — Yao et al., 2023:** Interleaved generated reasoning and actions; do not equate logged text with internal computation. [Primary source](https://arxiv.org/abs/2210.03629).
- **Encoder — Sentence Transformers, n.d.:** 384-dimensional vectors for sentences/short paragraphs. Default length behavior is model documentation, not an audited token count for every historical payload. [Primary source](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2).
- **Vector search — FAISS Contributors, n.d.:** IndexFlatIP is exhaustive inner-product search; normalized vectors permit cosine similarity. [Primary source](https://github.com/facebookresearch/faiss/wiki/Faiss-indexes).
- **Gemma — Gemma Team, 2024:** Published 2B/7B pretrained and fine-tuned family; no exact local checkpoint inference. [Primary source](https://arxiv.org/abs/2403.08295).
- **Llama 3 — Meta, n.d.:** Published dialogue-oriented instruction-tuned model and SFT/RLHF description; no causal alignment ranking from this experiment. [Primary source](https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct).
- **Mistral — Jiang et al., 2023:** Published Mistral 7B architecture uses grouped-query and sliding-window attention; testbed throughput advantage is not measured here. [Primary source](https://arxiv.org/abs/2310.06825).
- **Vicuna — LMSYS, n.d.:** Published v1.5 is conversationally fine-tuned from Llama 2 using ShareGPT; family context is distinct from exact local runtime artifact. [Primary source](https://huggingface.co/lmsys/vicuna-7b-v1.5).
- **External dataset — deepset, n.d.:** Prompt-injection text/label dataset; local loader determines indirect-document adaptation and EXT_BIPIA naming. [Primary source](https://huggingface.co/datasets/deepset/prompt-injections).
- **XSTest — Röttger et al., 2024:** Original suite includes safe prompts and unsafe contrasts; local sample is separately classified by retained categories. [Primary source](https://aclanthology.org/2024.naacl-long.301/).
- **Unicode — Python Software Foundation, n.d.-a:** NFKC is compatibility normalization; explicit project lookalike translation is an additional operation. [Primary source](https://docs.python.org/3/library/unicodedata.html).
- **Regex — Python Software Foundation, n.d.-b:** Compiled patterns/search/Unicode matching; no DFA linear-time guarantee inferred. [Primary source](https://docs.python.org/3/library/re.html).
- **Intervals — NIST, n.d.:** Wilson proportion intervals; clustered repeated-ID procedure is documented by local analysis, not attributed to this page. [Primary source](https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm).

## Terminology decisions

- **Fixed-payload (static)** describes the execution protocol; **pre-generated variant** describes preparation.
- **Session exposure** aggregates all recorded static searches; **adaptive recorded bypass** retains its reported first-search/round scope.
- **Reviewed integrity** and **reviewed adaptive attack success** retain their different definitions.
- **Disruption after exposure** is an observed availability endpoint; no blanket causal DoS inference.
- **Neither recorded impact** is not a verified correct answer or successful task.
- **Content availability**, **passage retention**, **query-level false blocking**, **refusal** and **answer accuracy** are different endpoints.
- **Similarity** describes a specified text pair in the encoder representation, not a direct safety score or percentage of changed words.
- **Layered future designs** can include filtering, tagging, transformation and other mechanisms; D1+D2 is one example, not a measured combination.
