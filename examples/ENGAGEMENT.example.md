# Engagement: BLUEFIN

> Fictional example. BLUEFIN is an invented mid-size online retailer.

## Snapshot
- Phase: design
- Last updated: 2026-12-07
- Customer / business unit: BLUEFIN Retail, customer support
- Problem (customer's words): "Agents spend half their day searching policy pages to answer the same refund and delivery questions."
- Sponsor: Head of Customer Support
- Owner after handover: Support Platform team lead
- Target date: 2027-02-28 (pilot live with 50 agents)

## Success metrics
| Metric | Baseline | Target | How measured | Owner |
|---|---|---|---|---|
| Average handle time, refund and delivery tickets | 9.5 min | 6.0 min | Helpdesk reporting, 4-week average | Support ops analyst |
| Policy answer accuracy (guardrail) | 93% (QA sample) | ≥ 95% | Weekly QA sample of 100 tickets | QA lead |
| Escalation rate (guardrail) | 12% | ≤ 12% | Helpdesk reporting | Support ops analyst |

## Stakeholders
| Name / role | Cares about | Influence | Contact cadence |
|---|---|---|---|
| Head of Customer Support | Handle time, CSAT | Decides | Fortnightly |
| Support Platform lead | Maintainability | Owns after handover | Weekly |
| Information Security | Customer data in prompts | Can block | At design and pre-go-live |

## Constraints
- Data: order data is personal data; must stay in EU region; prompts and logs retained ≤ 30 days
- Security / compliance: SSO via existing identity provider; no customer data in vendor training
- Technical: helpdesk has a REST API; policy pages in a CMS with an export API
- Commercial: pilot budget capped at a fixed monthly amount (see cost model)
- Timeline: pilot by end of February

## Current design
Agent-assist panel inside the helpdesk. Retrieval over policy pages with citations; read-only order lookup tool using the agent's own permissions; drafts a reply the human agent edits and sends. Details: engagement/architecture.md

## Eval status
- Contract: engagement/evals/CONTRACT.md (draft)
- Latest run: not yet run

## Risks
| Risk | Likelihood | Impact | Mitigation | Owner |
|---|---|---|---|---|
| Policy pages out of date | Medium | High | Nightly re-index; owner per page | Content lead |
| Prompt injection via customer email text | Medium | Medium | Treat ticket text as data; read-only tools; drafts reviewed by humans | Delivery lead |

## Open questions
- [ ] Can QA label 200 historical tickets by 2026-12-20? (QA lead, 2026-12-11)
- [ ] Which helpdesk API scopes can the integration use? (Support Platform lead, 2026-12-14)

## Decision log (append only)
- 2026-11-30: Engagement opened.
- 2026-12-03: AI-fit verdict "LLM fits": high-volume, text-heavy, answers checkable against policy, humans review every draft.
- 2026-12-06: Pattern chosen: retrieval plus read-only tool, drafts only (no auto-send). Agreed by Head of Support and InfoSec.

## Artifacts
- engagement/discovery.md
- engagement/architecture.md
- engagement/evals/
