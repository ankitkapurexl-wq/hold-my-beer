# Pattern decision guide

Choose the simplest pattern that meets the success metric. Move down the list only when the one above cannot work.

| Pattern | Use when | Avoid when | Main cost |
|---|---|---|---|
| **No model** (rules, SQL, a report) | The logic is known and stable | Inputs are free text or judgement-heavy | Brittle with messy inputs |
| **Single model call** | One transformation: classify, extract, summarise, draft | The answer needs facts the model does not have | Hallucination on missing facts |
| **Retrieval (RAG)** | Answers depend on a large or changing document set | The corpus is small enough to fit in context, or answers need live system data | Ingestion pipeline, retrieval quality, freshness |
| **Long context** | The relevant material is small and fixed per request | Cost or latency per request is tight | Tokens per request |
| **Tools / MCP** | Answers need live data or the system must act (look up, create, update) | Actions are irreversible and cannot be reviewed | Permissions, auditing, tool errors |
| **Skills** | The agent repeatedly needs procedural know-how or bundled scripts | The knowledge is a fact lookup | Authoring and maintaining the skill |
| **Fixed workflow (chain)** | Steps are known in advance | The path genuinely varies by input | Less flexible |
| **Agent (model chooses steps)** | The path varies and steps can be checked | Steps are known, or errors are costly and hard to detect | Latency, cost, harder evaluation |
| **Multiple agents / subagents** | Independent sub-tasks benefit from separate context or parallelism | A single agent with good tools works | Coordination, cost, debugging |

## Questions that decide it

1. Can the answer be computed without a model? Then do that.
2. Does the model need facts it was not trained on? Retrieval, long context or tools.
3. Is the data live or does the system need to act? Tools.
4. Are the steps the same every time? Workflow. If not, agent, with bounds.
5. Can each step be checked automatically? If not, keep a human in the loop.

## Bounds every agent needs
- Maximum steps, time and spend per task
- Allowlisted tools with least-privilege credentials
- Read-only by default; human approval for writes that matter
- Sandboxed execution for code and files
- Trace of every step for audit and evaluation
