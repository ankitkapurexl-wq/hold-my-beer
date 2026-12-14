---
name: integration-map
description: Maps every system an AI solution must read from or write to – interfaces, identity, owners, limits and change process – and flags slow approvals early. Use when scoping a build that touches customer systems.
license: MIT
---

# Integration map

The model call takes a day to wire up. The service account for the CRM takes six weeks. This skill finds every system the solution touches, who owns it, and what has to be approved, so the long waits start on day one instead of the week before go-live.

## Inputs

The use case and the draft design if one exists (`engagement/architecture.md`), plus `engagement/stakeholders.md` for owners. Read `ENGAGEMENT.md` for constraints.

## Steps

1. **List every touchpoint.** Walk the workflow end to end and note each system the solution reads, writes, triggers or is triggered by: identity provider, document stores, ticketing, CRM or ERP, data warehouse, messaging, logging, the model endpoint itself.
2. **For each system, record:**
   - direction (read, write, both) and the exact objects or fields
   - interface: REST, GraphQL, database, file drop, event stream, MCP server, screen only
   - identity: whose permissions the solution acts with – the end user's (delegated) or a service account – and the scopes needed
   - limits: rate limits, payload sizes, batch windows, maintenance windows
   - environments available: sandbox, test data, production only
   - owner and the change process: ticket, architecture board, vendor request
   - lead time for access, from experience or the owner's estimate
3. **Prefer the user's own permissions** for reads, so the solution can never see more than the person using it. Justify every service account and every write.
4. **Mark the critical path:** any access with a lead time longer than a quarter of the remaining schedule, any system with no sandbox, any write into a system of record.
5. **Raise the requests now.** Draft the access request text for each system so the owner can act on it without a meeting.
6. Write `engagement/integrations.md` from `assets/integration-map-template.md`. Add critical-path items to the risks in `ENGAGEMENT.md`.

## Rules

- No credentials, tokens or connection strings in the map – names of secrets only.
- A write into a system of record needs a named approver and a rollback plan before it is built.
- If a system can only be reached through its screens, flag it: screen automation is fragile and needs its own risk entry.

## Done when

- [ ] Every system in the workflow has a row with owner, interface, identity and lead time
- [ ] Each write has a named approver
- [ ] Access requests for critical-path systems are sent, with dates
- [ ] Systems without a sandbox have a test plan

## Next

`solution-architecture` to finalise the design; `mcp-server-scaffold` for systems the agent will call through tools; `threat-model` for trust boundaries.
