---
name: stakeholder-map
description: Maps the people around an AI engagement – sponsor, owner, users, approvers and blockers – with influence, stance and what each needs. Use when starting with a new customer team or when a decision keeps stalling.
license: MIT
---

# Stakeholder map

AI projects rarely fail on the model. They stall because someone with a veto was met too late, or because the person who will own the system was never asked what they need. This skill finds those people early and gives each one a plan.

## Inputs

Read `engagement/ENGAGEMENT.md` if it exists. Use what the user already knows: org charts, meeting notes, email threads. Never invent names; use roles where names are unknown.

## Steps

1. **List everyone who touches the outcome.** Work through these roles and ask who fills each one:
   - **Sponsor** – funds the work and owns the business metric
   - **Owner after handover** – runs the system when the delivery team leaves
   - **Users** – the people whose daily work changes; name a representative user
   - **Approvers** – security, privacy, legal, risk, architecture boards, works councils, procurement
   - **Data and system owners** – every source the solution reads from or writes to
   - **Affected but silent** – teams whose work shifts downstream (QA, operations, finance)
2. **Score each person** on influence (decides, can block, advises, informed) and current stance (champion, supportive, neutral, sceptical, opposed). Mark stance as `(assumed)` until you have heard it from them.
3. **Write what each one needs to say yes.** One line in their terms: a metric, a control, a guarantee about their team's workload, a date.
4. **Find the gaps.** Flag any approver with no contact yet, any blocker with a stance of `(assumed)`, and any role with no named person. These are the risks.
5. **Plan the contact.** For each person: who on your side owns the relationship, cadence, format (one-to-one, steering group, written update) and the next conversation.
6. Write `engagement/stakeholders.md` from `assets/stakeholder-map-template.md`. Copy the summary table into the stakeholders section of `ENGAGEMENT.md` if the file exists.

## Rules

- Record roles and work concerns only. No personal opinions about people, no personal data beyond a name and a role.
- Keep the map in the customer's private workspace; it is sensitive even when polite.
- An approver met for the first time a week before go-live is a planning failure. Meet every approver before the design is fixed.

## Done when

- [ ] Every role above has a named person or an explicit `TBD (owner, date)`
- [ ] Every approver and blocker has a first conversation planned or held
- [ ] Each person has a one-line "needs to say yes"
- [ ] Gaps are listed as risks with owners

## Next

Run `discovery-interview` with the sponsor and a representative user; run `integration-map` with data and system owners.
