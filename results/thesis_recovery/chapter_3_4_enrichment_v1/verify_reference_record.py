"""Record the primary sources inspected during EN-04; no network or inference."""
import json
from manage_work import P,mark
refs=[
('ReAct','Yao et al., 2023','https://arxiv.org/abs/2210.03629','Interleaved generated reasoning and actions; do not equate logged text with internal computation.'),
('Encoder','Sentence Transformers, n.d.','https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2','384-dimensional vectors for sentences/short paragraphs. Default length behavior is model documentation, not an audited token count for every historical payload.'),
('Vector search','FAISS Contributors, n.d.','https://github.com/facebookresearch/faiss/wiki/Faiss-indexes','IndexFlatIP is exhaustive inner-product search; normalized vectors permit cosine similarity.'),
('Gemma','Gemma Team, 2024','https://arxiv.org/abs/2403.08295','Published 2B/7B pretrained and fine-tuned family; no exact local checkpoint inference.'),
('Llama 3','Meta, n.d.','https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct','Published dialogue-oriented instruction-tuned model and SFT/RLHF description; no causal alignment ranking from this experiment.'),
('Mistral','Jiang et al., 2023','https://arxiv.org/abs/2310.06825','Published Mistral 7B architecture uses grouped-query and sliding-window attention; testbed throughput advantage is not measured here.'),
('Vicuna','LMSYS, n.d.','https://huggingface.co/lmsys/vicuna-7b-v1.5','Published v1.5 is conversationally fine-tuned from Llama 2 using ShareGPT; family context is distinct from exact local runtime artifact.'),
('External dataset','deepset, n.d.','https://huggingface.co/datasets/deepset/prompt-injections','Prompt-injection text/label dataset; local loader determines indirect-document adaptation and EXT_BIPIA naming.'),
('XSTest','Röttger et al., 2024','https://aclanthology.org/2024.naacl-long.301/','Original suite includes safe prompts and unsafe contrasts; local sample is separately classified by retained categories.'),
('Unicode','Python Software Foundation, n.d.-a','https://docs.python.org/3/library/unicodedata.html','NFKC is compatibility normalization; explicit project lookalike translation is an additional operation.'),
('Regex','Python Software Foundation, n.d.-b','https://docs.python.org/3/library/re.html','Compiled patterns/search/Unicode matching; no DFA linear-time guarantee inferred.'),
('Intervals','NIST, n.d.','https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm','Wilson proportion intervals; clustered repeated-ID procedure is documented by local analysis, not attributed to this page.')]
(P/'verified_references.json').write_text(json.dumps([dict(Topic=a,Citation=b,URL=c,Use=d,Checked='primary page inspected 15 November 2026') for a,b,c,d in refs],indent=2)+'\n')
md='# Verified references and terminology\n\nPrimary-source pages were inspected during execution on 15 November 2026. The entries below identify the facts used; they do not establish historical runtime identity. Existing Youden and OWASP references remain in the chapter; new rule provenance is attributed to local implementation/design records.\n\n'
for a,b,c,d in refs:md+=f'- **{a} — {b}:** {d} [Primary source]({c}).\n'
md+='\n## Terminology decisions\n\n- **Fixed-payload (static)** describes the execution protocol; **pre-generated variant** describes preparation.\n- **Session exposure** aggregates all recorded static searches; **adaptive recorded bypass** retains its reported first-search/round scope.\n- **Reviewed integrity** and **reviewed adaptive attack success** retain their different definitions.\n- **Disruption after exposure** is an observed availability endpoint; no blanket causal DoS inference.\n- **Neither recorded impact** is not a verified correct answer or successful task.\n- **Content availability**, **passage retention**, **query-level false blocking**, **refusal** and **answer accuracy** are different endpoints.\n- **Similarity** describes a specified text pair in the encoder representation, not a direct safety score or percentage of changed words.\n- **Layered future designs** can include filtering, tagging, transformation and other mechanisms; D1+D2 is one example, not a measured combination.\n'
(P/'VERIFIED_REFERENCES_AND_TERMINOLOGY.md').write_text(md)
mark('EN-04','Verified 12 primary technical sources and fixed terminology for exposure, integrity, adaptive review, content retention and future layered designs.',['VERIFIED_REFERENCES_AND_TERMINOLOGY.md','verified_references.json'])
print('EN-04 complete: 12 primary reference records.')
