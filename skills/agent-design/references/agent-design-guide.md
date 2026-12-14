# Agent design guide

## Autonomy ladder
| Level | Shape | Use when |
|---|---|---|
| 1 | Single call | One input, one output, all context fits |
| 2 | Fixed workflow | Steps are known; order never changes |
| 3 | Router | A few known paths; a classifier picks one |
| 4 | Workflow with one agentic step | One step needs search or exploration |
| 5 | Single agent with tools | The path depends on what is found at each step |
| 6 | Several agents | Distinct responsibilities, separate context, independent evaluation |

Higher levels cost more, are slower, vary more between runs and are harder to test. Climb only with evidence.

## Tool contract checklist
- Name is a verb and an object: `search_orders`, `create_refund_request`
- Description says when to use it and when not to
- Inputs are typed, bounded (lengths, enums, ranges) and validated before any call
- Output is the minimum the model needs, structured, with IDs it can use in the next call
- Errors are actionable: "order not found – ask the user for the order number" rather than a stack trace
- Read and write are separate tools; writes are idempotent where possible (use a request ID)
- Pagination and limits are built in; never return a whole table

## Human approval
Require approval for anything that is irreversible, external (emails, messages, payments), or touches records other people rely on. Show the person exactly what will happen, then act only on a clear yes.

## Common failure modes
- Looping on the same tool call: cap repeated identical calls
- Over-calling tools for things already in context: tighten descriptions
- Confident completion without doing the work: verify outcomes with a check, not the agent's own report
- Context bloat from large tool outputs: summarise or paginate outputs
- Instruction injection through retrieved text: treat tool outputs as data, restrict writes
