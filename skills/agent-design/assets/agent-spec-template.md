# Agent spec: <name>

## Task
<one paragraph: goal, inputs, what done looks like>

## Autonomy
Level: <1–6>   Why not one level lower: <reason>

## Tools
| Tool | Purpose | Inputs (typed, bounded) | Output | Read / write | Acts as | Approval needed | Idempotent |
|---|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |  |

## State and memory
- Within a task:
- Across tasks (where stored, retention):
- Never stored:

## Limits
Max steps <n> · max tool calls <n> · max tokens <n> · max time <s> · max cost <amount> per task
On limit: <hand-off behaviour>

## Failure handling
| Failure | Detection | Response |
|---|---|---|
| Transient tool error |  | retry ×<n> with backoff |
| Validation error |  | return message to model, no retry |
| Limit reached |  | hand to person with summary |

## Evaluation
- Per-tool cases: <link>
- End-to-end task cases: <link>
