# Scope

## In scope
Skills for the work around the code in a customer AI deployment:
- discovery, requirements and success metrics
- customer-facing architecture and decision records
- evaluation as the acceptance contract
- security, privacy and compliance reviews
- cost and capacity models
- framing: stakeholders, use-case selection and value baselines
- data readiness, integrations, retrieval, agents and model selection
- prototypes, golden datasets, red-teaming and adoption
- deployment in customer environments, observability, handover and executive reporting
- feedback to product teams and codifying repeatable patterns

## Out of scope
- General coding methodology (planning, TDD, debugging, code review): use dedicated packs.
- Vendor-specific SDK tutorials: link to the vendor's documentation instead.
- Anything that stores or requires customer data inside this repository.

## Roadmap (candidate skills and features)
- Orchestration (v0.3 candidate): optional chaining of skills with approval points, added on top without changing the skills
- `context-design`: system prompts, tool definitions and context strategy
- `compliance-checklist`: residency, retention, personal data and vendor terms mapped to the design
- `stakeholder-update`: weekly status from `ENGAGEMENT.md`
- Trigger-accuracy benchmark across agents and model sizes

New skills ship as **preview** and become **stable** once they have been used in real engagements and their trigger prompts have been benchmarked.
