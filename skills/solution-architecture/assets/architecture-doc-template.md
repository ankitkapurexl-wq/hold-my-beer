# Solution architecture: <use case>

- Version / date:
- Authors:
- Reviewers (customer):
- Status: draft | in review | approved

## 1. Summary
Two or three sentences: what the system does, for whom, and how success is measured.

## 2. Requirements
- Functional:
- Non-functional: scale, latency (p50/p95), availability, residency, retention
- Success metric and guardrails (from discovery):

## 3. Pattern choice
- Chosen pattern:
- Why:
- Simpler patterns rejected and why:

## 4. Architecture

```mermaid
flowchart LR
  U[User] --> E[Entry point]
  E --> I[Identity / SSO]
  I --> O[Orchestrator]
  O --> R[Retrieval]
  O --> T[Tools / MCP]
  O --> M[Model API]
  M --> V[Output checks]
  V --> U
```

### Components
| Component | Responsibility | Technology | Owner |
|---|---|---|---|
|  |  |  |  |

## 5. Data flows and trust boundaries
| Boundary | From → To | Data crossing | Protection |
|---|---|---|---|
|  |  |  |  |

## 6. Models and vendors
| Call | Task | Model tier | Fallback | Data sent | Processing region |
|---|---|---|---|---|---|
|  |  |  |  |  |  |

## 7. Identity and permissions
- How users authenticate:
- How the system acts on their behalf:
- Where permissions are enforced:

## 8. Failure handling
- Timeouts and retries:
- Rate limits:
- Degraded mode:
- Human escalation:

## 9. Operations
- Logging, traces and redaction:
- Cost tracking:
- Evals in CI: (link to engagement/evals/CONTRACT.md)
- Prompt and model versioning:

## 10. Sizing
- Peak requests per second:
- Tokens per request (in / out):
- Storage:
- Cost estimate: (link to engagement/cost-model.md)

## 11. Risks and open questions

## 12. Decisions
- ADR-0001:
