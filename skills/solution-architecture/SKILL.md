---
name: solution-architecture
description: Writes a customer-facing solution architecture document for an AI system, covering components, data flows, trust boundaries, model and vendor choice, the pattern choice between plain workflow, retrieval, tools, skills or agents, and architecture decision records. Use after discovery when a design must be proposed, reviewed by a customer's architects or security team, or changed.
license: MIT
argument-hint: "[use case]"
---

# Solution architecture

The document has two readers: the customer's architects, who need to approve it, and the engineers who will build it. Write for both. Every choice states what it costs.

## Inputs

1. Read `engagement/ENGAGEMENT.md` and `engagement/discovery.md`. If there are no success metrics or constraints yet, stop and recommend `discovery-interview`.
2. Note the hard constraints first (residency, identity, mandated vendors, network). They remove options before preferences do.

## Steps

1. **Pick the pattern** with `references/pattern-decision-guide.md`. Start from the simplest pattern that can meet the success metric. Write down why simpler patterns were rejected.
2. **Draw the request path** end to end: user → entry point (UI, API, chat tool) → identity → orchestration → context (retrieval, tools) → model → output checks → user or downstream system. Use a Mermaid diagram.
3. **Mark trust boundaries.** Every place data crosses a network, tenant, vendor or permission boundary. Note what is sent across each one.
4. **Choose models and vendors.** For each model call: task, why this model tier, fallback model, data sent, where it is processed. Prefer a gateway so the model can be swapped.
5. **Design for permissions.** Retrieval and tools act with the end user's permissions, enforced in code, never only in the prompt.
6. **Plan failure behaviour.** Timeouts, retries with backoff, rate-limit handling, degraded mode, human escalation.
7. **Plan operations.** Logging and traces (with redaction), cost tracking, how evals run in CI, how prompts and models are versioned.
8. **Size it.** Requests per second at peak, tokens per request, storage. If cost matters, hand off to `cost-model`.
9. **Record decisions** as ADRs using `assets/adr-template.md`, one per significant choice.

## Output

- `engagement/architecture.md` from `assets/architecture-doc-template.md`.
- `engagement/adr/NNNN-title.md` for each decision.
- Update `ENGAGEMENT.md`: current design paragraph, new risks, decision-log entries.

## Review checklist (run before sharing)

- [ ] A reader can trace one request from user to answer without asking a question
- [ ] Every trust boundary lists the data that crosses it
- [ ] Permission enforcement is in code, at retrieval or tool time
- [ ] Each model call has a fallback and a timeout
- [ ] The design names how success is measured (link to the eval contract, or "next: eval-contract")
- [ ] Rejected alternatives are written down with reasons
- [ ] No customer secrets, credentials or personal data in the document

## Done when

- [ ] Architecture document and ADRs exist and pass the checklist
- [ ] `ENGAGEMENT.md` phase is `design` and the next step is named (usually `eval-contract` or `threat-model`)
