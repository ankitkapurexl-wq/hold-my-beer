# Retrieval options and when they help

## Chunking
| Approach | Good for | Watch out for |
|---|---|---|
| Structure-aware (headings, sections) | Policies, manuals, wikis | Very long sections need a second split |
| Fixed-size with overlap | Unstructured text, transcripts | Splits tables and sentences; tune size and overlap |
| Parent-child (match small, return parent) | Precise matching with enough context | More storage; return the parent once even if several children match |
| Row or record level | Tables, FAQs, product catalogues | Keep column headers with every row |
| Summary or question augmentation | Short, dense documents | Generated text can drift from the source; keep the original for citation |

Typical starting points: 200–500 tokens for matching chunks, parents up to a full section. Treat these as starting values to test, not answers.

## Search
- **Keyword (BM25):** exact terms, codes, names, rare words. Weak on paraphrase.
- **Dense (embeddings):** paraphrase and meaning. Weak on exact identifiers and negation.
- **Hybrid:** run both and fuse the rankings (for example reciprocal rank fusion). A strong default for enterprise content.
- **Reranker:** a cross-encoder or model that re-scores the top 20–100 results. Improves order; adds latency and cost.
- **Query rewriting:** expand acronyms, split multi-part questions, add filters from the question (dates, product). Evaluate it; it can also hurt.

## Metadata filters
Use filters for anything that is a hard rule – permissions, region, product line, effective date. Let ranking handle relevance, and filters handle eligibility.

## Measures
- **Hit rate at k:** share of questions with at least one correct passage in the top k
- **MRR:** how high the first correct passage ranks
- **Context precision:** share of retrieved passages that are relevant (cost and distraction)
- **No-answer accuracy:** share of unanswerable questions correctly refused
