---
name: retrieval-design
description: Designs retrieval for RAG over customer content – chunking, metadata, hybrid search, reranking, permission filters and retrieval evals. Use when answers must be grounded in customer documents or data.
license: MIT
---

# Retrieval design

When a grounded assistant gives a wrong answer, the cause is usually that the right passage never reached the model. Retrieval is a search problem first. This skill designs it like one, with its own evaluation before any prompt is tuned.

## Inputs

Read `engagement/data-readiness.md` (what the content looks like), `engagement/architecture.md` and `ENGAGEMENT.md`. Get a sample of real questions – at least 30 – from users or logs. Use `references/retrieval-options.md` for the choices below.

## Steps

1. **Inventory the corpus:** sources, document types, volume, languages, update frequency, who owns each source and who may see what.
2. **Decide what a retrievable unit is.** Choose a chunking approach per document type – structure-aware (headings, sections, table rows) before fixed-size. Consider small chunks for matching with their parent section returned for context. Keep tables, lists and code blocks intact.
3. **Design the metadata** every chunk carries: source, title, section path, date, version, language, document type, and the access-control attributes needed to filter by user. Metadata is what makes filtering, freshness and citations possible.
4. **Choose the search:** keyword (BM25), dense vectors, or hybrid. Default to hybrid for enterprise content: product codes, policy numbers and names need exact matching that embeddings miss. Add a reranker when the top results are close but out of order.
5. **Enforce permissions at query time** with filters on the access attributes, using the end user's identity. Never rely on the prompt to hide content the user may not see.
6. **Plan freshness:** how new and changed documents are re-indexed, how deleted ones are removed, and how long a change takes to become searchable.
7. **Evaluate retrieval on its own** before touching generation. Label the right passages for the sample questions and measure hit rate at k (is a right passage in the top k) and mean reciprocal rank, per slice. Set a target with the customer. These cases join the golden set via `golden-dataset`.
8. **Plan "not found".** Decide the score threshold or check that triggers "I could not find this" or escalation, and test it with questions the corpus cannot answer.
9. Write `engagement/retrieval.md` from `assets/retrieval-design-template.md` and record the main choices as decision records.

## Rules

- Measure, then tune. Change one setting at a time (chunk size, k, hybrid weight, reranker) and re-run the retrieval eval.
- Citations must point to the exact source and section the answer came from.
- Index only what the solution needs. Sensitive fields found by `data-readiness-audit` are dropped or masked before indexing.

## Done when

- [ ] Chunking and metadata are defined per document type
- [ ] Search approach, k and reranking are chosen with reasons
- [ ] Permission filtering is designed on the user's identity
- [ ] Retrieval hit rate at k is measured on labelled questions and meets the agreed target
- [ ] Re-indexing and deletion are designed with a freshness target

## Next

`eval-contract` to add end-to-end answer quality; `model-selection` for embedding and generation models.
