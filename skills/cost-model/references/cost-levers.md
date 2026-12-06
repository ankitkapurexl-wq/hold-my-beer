# Cost levers

| Lever | When it helps | Watch out for |
|---|---|---|
| Prompt caching | Long, repeated prefixes: system instructions, tool definitions, reference documents | Cache only helps if the prefix is byte-identical; put variable content at the end |
| Model routing | Many easy requests mixed with a few hard ones | Router mistakes; measure quality per route in the eval contract |
| Batch processing | Results are not needed within seconds (overnight, hourly) | Turnaround time; build retries and idempotency |
| Context trimming | Long chat histories, many retrieved chunks | Dropping the one chunk that mattered; check retrieval metrics |
| Output limits | Verbose answers, free-form JSON | Truncated answers; use structured outputs and max tokens |
| Answer caching | Repeated identical questions (FAQs) | Stale answers; set a time to live and invalidate on source changes |
| Fewer calls per request | Chains with redundant steps | Quality loss; prove with evals |
| Smaller embeddings or fewer re-indexes | Large, slow-changing corpora | Retrieval quality |

## Cost per outcome

Report cost per business outcome, not just per call:

cost per outcome = total monthly cost ÷ (monthly requests × success rate ÷ requests per outcome)

Example: a support conversation that takes 6 model calls and resolves 85% of the time.
