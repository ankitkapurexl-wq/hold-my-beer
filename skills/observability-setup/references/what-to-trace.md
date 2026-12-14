# What to trace

One JSON object per request (or per span with a shared `request_id`). Field names used by `trace_report.py`:

| Field | Type | Meaning |
|---|---|---|
| `request_id` | string | Links the trace to feedback and logs |
| `timestamp` | ISO 8601 | When the request started |
| `model` | string | Exact model version used for the main step |
| `latency_ms` | number | End-to-end time seen by the user |
| `input_tokens` | integer | Tokens sent, all calls |
| `cached_input_tokens` | integer | Of those, read from cache |
| `output_tokens` | integer | Tokens generated |
| `cost_usd` | number | Cost of this request (or computed from prices) |
| `status` | string | `ok` or `error` |
| `outcome` | string | Business outcome: `resolved`, `escalated`, `abandoned`, `refused` |
| `tools` | list | `[{"name": "get_order", "ok": true, "latency_ms": 120}]` |
| `feedback` | string | Optional user signal: `up`, `down` (counted as negative) or `edited` |

Add any dimension you want to break results down by (`feature`, `segment`, `language`) and pass it to `--by`.

## Also record (privacy permitting)
- Retrieval: document IDs and scores returned, not their text
- Guardrails: which checks ran and which fired
- Prompt template version and configuration version

## Never record
- Secrets, tokens, passwords
- Full personal data unless the customer has approved it, with masking and retention limits
