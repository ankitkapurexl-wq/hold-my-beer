---
name: discovery-interview
description: Runs a structured technical discovery with a customer or stakeholder, one question at a time, and produces goals, current workflow, constraints, measurable success metrics and an honest verdict on whether AI is the right tool. Use before any design work, when a customer brings a new use case, or when a project has no agreed definition of success.
license: MIT
argument-hint: "[use case or stakeholder name]"
---

# Discovery interview

Discovery decides whether the rest of the engagement is worth doing. The goal is a problem worth solving, a number that proves it is solved, and the constraints that shape the solution, not a feature list.

## Before you start

1. Read `engagement/ENGAGEMENT.md` if it exists. Do not re-ask what is already answered.
2. Decide the mode:
   - **Live:** the user is in the room with the customer and relays answers. Ask one question at a time.
   - **Prep:** the user wants a question plan for an upcoming meeting. Produce the plan from `references/question-bank.md` and stop.

## Interview flow

Ask one question at a time. After each answer, either probe deeper or move on. Prefer "walk me through the last time this happened" over hypothetical questions.

1. **Outcome.** What changes for the business if this works? Who notices first?
2. **Current workflow.** Walk through the process step by step: who does it, how often, how long it takes, where errors happen, and what systems are involved.
3. **Baseline numbers.** Volume per day or month, time per item, error or rework rate, cost per item. If nobody knows, record "unknown" and how it could be measured in a week.
4. **Success metric.** One primary metric and at most two guardrails (for example: "handle time down 40% while escalation accuracy stays above 95%").
5. **Data.** Where the inputs live, who owns them, classification, residency, access approvals needed, and whether there are labelled examples.
6. **Users and trust.** Who uses the output, what happens when it is wrong, and who signs off.
7. **Constraints.** Identity provider, cloud, mandated vendors, network limits, budget, deadline, regulators.
8. **Politics.** Who could block this, who has tried before, and what happened.

Use `references/question-bank.md` for follow-up questions per area.

## The AI-fit check

Before closing, judge honestly and say it out loud:

- **No AI needed:** the problem is a missing report, a broken process or a data-quality issue. Recommend that fix.
- **Plain automation:** rules or a deterministic workflow solve it reliably.
- **LLM fits:** unstructured language, judgement that can be checked, tolerable error with review, and enough volume to matter.
- **Not yet:** the right data does not exist or cannot be accessed. Name what has to change first.

"No AI" or "stop" is a successful discovery outcome. Record the reason.

## Output

Write `engagement/discovery.md` from `assets/discovery-notes-template.md`, then update `engagement/ENGAGEMENT.md`: success metrics table, stakeholders, constraints, open questions with owners, and a dated decision-log entry for the AI-fit verdict.

## Rules

- Record the customer's words for the problem statement; do not paraphrase it into vendor language.
- Never promise accuracy numbers during discovery. Promise a way to measure them (`eval-contract`).
- Redact personal data and secrets from notes.

## Done when

- [ ] Primary metric has a baseline (or a plan to get one) and a target
- [ ] Data sources, owners and access path are named
- [ ] AI-fit verdict is recorded with its reason
- [ ] Open questions have owners and dates
