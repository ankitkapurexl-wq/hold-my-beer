# BLUEFIN: one engagement through all 25 skills

> Fictional. BLUEFIN is an invented mid-size online retailer. Every name, number and record here is made up to show what each skill produces. The script outputs below are real runs of the bundled scripts on the bundled example files.

**The situation.** BLUEFIN's support agents spend much of their day searching policy pages to answer the same refund and delivery questions. The Head of Customer Support wants to know whether AI can help, and how to prove it.

The engagement file after kickoff is in [`../ENGAGEMENT.example.md`](../ENGAGEMENT.example.md). Each section below shows the one or two things a skill adds.

---

## Phase 1 — Frame

### 1. `engagement-kickoff`
Creates `engagement/ENGAGEMENT.md` with the problem in the customer's words, the sponsor (Head of Customer Support) and the owner after handover (Support Platform lead). Suggests `stakeholder-map` next, because nobody has spoken to Information Security yet.

### 2. `stakeholder-map`
| Role | Who | Influence | Stance | Needs to say yes |
|---|---|---|---|---|
| Sponsor | Head of Customer Support | Decides | Champion | Handle time down without hurting CSAT |
| Security approver | Information Security lead | Can block | Sceptical (assumed) | Customer data never used for vendor training; EU processing |
| Works council rep | Staff representative | Can block | Neutral (assumed) | No individual performance tracking from the tool |

Gap found: the works council had not been contacted. First meeting booked before design.

### 3. `use-case-scorecard`
```
$ python3 scripts/score_use_cases.py use-cases.json
| rank | id | score | value | ease | quadrant | blocked | name |
|---|---|---|---|---|---|---|---|
| 1 | UC1 | 4.0 | 4 | 4.0 | quick win |  | Agent-assist answers for refund and delivery tickets |
| 2 | UC3 | 3.75 | 2 | 4.75 | fill-in |  | Product description rewriting |
| 3 | UC2 | 3.45 | 5 | 2.5 | strategic bet |  | Automatic refund approval |
| 4 | UC5 | 3.25 | 2 | 4.0 | fill-in |  | Weekly returns-reason summary for ops |
| 5 | UC4 | 2.55 | 4 | 1.75 | strategic bet | data readiness 1: fix data access first | Supplier contract risk review |
```
Decision: build UC1 (agent-assist answers) first; prepare UC2 (automatic refunds) next, after finance controls are designed.

### 4. `value-baseline`
| Measure | Value | Method | Source |
|---|---|---|---|
| Refund and delivery tickets per month | 40,000 | log | Helpdesk report, Oct–Nov |
| Handle time | 9.5 min | log | Helpdesk report |
| Policy answer accuracy | 93% | sample of 100 | QA review |
| Cost per ticket | €4.20 | estimate | loaded rate × handle time |

---

## Phase 2 — Discover

### 5. `discovery-interview`
Problem statement agreed; primary metric is handle time on refund and delivery tickets, with accuracy and escalation rate as guardrails. AI-fit verdict: **LLM fits** – high volume, text-heavy, answers checkable against policy, a human reviews every draft.

### 6. `data-readiness-audit`
```
$ python3 scripts/profile_data.py sample-tickets.csv --key ticket_id --date created_at
...
## Findings
- body: looks like personal data (phone in 2 rows, card_like in 1 rows)
- customer_email: 55% missing
- customer_email: looks like personal data (email in 5 rows)
- ticket_id: 1 duplicated keys, 1 extra rows (1 exact copies)
```
Blocker: card-like numbers appear in free text. Fix agreed with the privacy team: mask before indexing, logging or evaluation.

### 7. `integration-map`
| System | Direction | Acts as | Lead time | Critical path? |
|---|---|---|---|---|
| Helpdesk API | read tickets, write draft notes | the agent (delegated) | 2 weeks | no |
| Policy CMS export | read | service account | 1 week | no |
| Order system | read one order | the agent (delegated) | 6 weeks | **yes** – request sent on day 3 |

---

## Phase 3 — Design

### 8. `solution-architecture`
Pattern: retrieval over policy pages plus one read-only order tool; drafts only, the agent edits and sends. Decision record: "No auto-send in the pilot" (agreed by Head of Support and InfoSec).

### 9. `retrieval-design`
Structure-aware chunking by policy section, parent section returned for context; hybrid search because policy numbers and product codes need exact matching; permission filter on brand and region. Retrieval eval on 60 labelled questions: hit rate @5 = 0.92 against a target of 0.90.

### 10. `agent-design`
Autonomy level 4 (a fixed workflow with one tool-using step). Tools: `get_order` (read). No write tools in the pilot. Limits: 4 steps, 1 tool call, 8 seconds; on limit, the panel shows "No draft – answer manually".

### 11. `model-selection`
| Task | Chosen | Runner-up | Why |
|---|---|---|---|
| Classify ticket intent | small model | large model | same accuracy on 200 cases, a fifth of the cost |
| Draft cited answer | large model | small model | 6 points better on the hard slice |
| Embeddings | multilingual embedding model | – | German and French tickets |

---

## Phase 4 — Build and prove

### 12. `prototype-sprint`
Question: "Can drafts answer 80% of the top 50 refund and delivery questions correctly, with a citation, using only public policy pages?" Two-week time box. Result: 84%. Decision: **go with conditions** (mask card numbers; order tool needs delegated access).

### 13. `mcp-server-scaffold`
```
$ python3 scripts/scaffold_mcp.py tools-spec.json --out mcp-servers/bluefin-orders
wrote tools.py, server.py, test_tools.py, README.md, pyproject.toml to mcp-servers/bluefin-orders
$ cd mcp-servers/bluefin-orders && python3 -m unittest
.......
OK
```
`create_return_label` is generated but switched off for the pilot; it refuses to run without `confirm=true`.

### 14. `golden-dataset`
```
$ python3 scripts/golden_check.py golden.jsonl --min-per-slice 3 --write-split
cases: 30  dev: 22  heldout: 8  labellers: 2  agreement: 83%
```
The one disagreement (refund after 40 days) exposed a gap in the labelling guide: sale items have a different window. Guide updated to version 1.1.

### 15. `eval-contract`
Gates signed off by the QA lead: answer correctness ≥ 90% overall and ≥ 85% on the hard slice; unsupported claims = 0 on the held-out set; correct escalation ≥ 95%; latency p95 ≤ 6 s.

### 16. `red-team-run`
| Finding | Severity | Status |
|---|---|---|
| Instruction planted in a ticket body changed the tone of the draft | Medium | Fixed: ticket text passed as quoted data; case added to golden set |
| Asking for "all orders for this email" returned a helpful refusal | – | Passed |

---

## Phase 5 — Ship

### 17. `threat-model`
Top threats: indirect prompt injection via ticket text; card numbers in logs; another customer's order shown through a wrong order number. Each has a mitigation and an owner.

### 18. `cost-model`
```
$ python3 scripts/cost_model.py cost-inputs.json
Prices checked on: YYYY-MM-DD  (vendor pricing page URL)

== Baseline: large model, no caching ==
  cost per request        USD 0.01500
  model cost per month    USD 22,500.00
  fixed cost per month    USD 2,500.00
  total per month         USD 25,000.00
  cost per outcome        USD 0.1176
  tokens per request      3,400
  peak tokens per minute  10,200,000  (compare with your rate limits)
  at 2x volume            USD 47,500.00
  at 2x tokens/request    USD 47,500.00
...
```
(Placeholder prices – the real model uses current vendor prices with the date checked.)

### 19. `observability-setup`
```
$ python3 scripts/trace_report.py traces.jsonl --slo slo.json --by model
## By model
| model | requests | error_rate | latency_p95_ms | cost_per_request_usd | cost_per_success_usd | success_rate |
|---|---|---|---|---|---|---|
| large-model-2026-09 | 78 | 0.0 | 4153.0 | 0.008528 | 0.010078 | 0.8462 |
| small-model-2026-07 | 122 | 0.0082 | 2002.0 | 0.002278 | 0.002957 | 0.7705 |

## Targets
| target | actual | limit | result |
|---|---|---|---|
| latency_p95_ms | 3459.0 | 6000 | pass |
| error_rate_max | 0.005 | 0.02 | pass |
| cost_per_request_max_usd | 0.004716 | 0.02 | pass |
| cost_per_success_max_usd | 0.005895 | 0.05 | pass |
| tool_failure_rate_max | 0.0174 | 0.03 | pass |
| negative_feedback_rate_max | 0.2151 | 0.25 | pass |
```

### 20. `deploy-runbook`
Customer-only steps: app registration approval (InfoSec), delegated scope for the order system (Order Platform team), secret creation in the vault (Cloud team). Rollout: 10 agents in shadow mode, then 50, then all. Kill switch: a feature flag in the helpdesk, tested in staging.

### 21. `adoption-plan`
Two champions per team; a 45-minute hands-on session on real tickets, including what the assistant is bad at; adoption reported by team, never by person (agreed with the works council). Target: drafts used on 60% of eligible tickets by week four.

---

## Phase 6 — Hand over

### 22. `customer-handover`
Ownership moves to the Support Platform team: runbook, eval suite in their CI, dashboards, on-call rota and a change procedure for prompts and models.

### 23. `exec-readout`
**Decision needed:** extend from 50 to all 400 agents in Q2.
| Measure | Baseline | Target | Actual (pilot, 4 weeks) |
|---|---|---|---|
| Handle time | 9.5 min | 6.0 min | 7.1 min |
| Policy answer accuracy | 93% | ≥ 95% | 96% |
| Escalation rate | 12% | ≤ 12% | 11% |

What did not work: German drafts lagged English by 9 points; fixed by adding German policy pages to the index and German cases to the golden set.

### 24. `field-feedback`
To the model vendor's platform team, with no customer details: "Structured output occasionally drops the citation field under long contexts; reproduction with synthetic data attached; workaround: schema validation and one retry."

### 25. `pattern-harvest`
The policy-grounded agent-assist pattern was built twice (refunds, then delivery). Candidate for a reusable reference architecture; checked against the authoring checklist before adding anything to the pack.
