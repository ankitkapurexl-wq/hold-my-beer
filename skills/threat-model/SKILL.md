---
name: threat-model
description: Produces a threat model for an LLM application or agent, covering prompt injection, data exfiltration, tool and permission abuse, sensitive data in prompts and logs, supply-chain risk in skills and MCP servers, and denial of wallet, with concrete mitigations and owners. Use before an AI system touches production data or tools, before a customer security review, or when adding new tools, data sources or autonomy.
license: MIT
argument-hint: "[system or change to review]"
---

# Threat model for AI systems

Security teams approve what they can see. This skill turns the architecture into a threat model they can review, with every threat tied to a mitigation, a test and an owner.

## Inputs

Read `engagement/architecture.md` (components, trust boundaries, tools, data flows) and `ENGAGEMENT.md` (data classification, compliance constraints). If there is no architecture yet, sketch the request path with the user first.

## Steps

1. **List assets:** data the system can read, actions it can take, credentials it holds, and the customer's reputation.
2. **List entry points for untrusted content.** Anything the model reads that an attacker could influence: user messages, uploaded files, retrieved documents, web pages, emails, tool outputs, other agents' messages.
3. **Walk each threat** in `references/llm-threat-catalogue.md` against each entry point and tool. Record only threats that apply, with a concrete scenario for this system.
4. **Rate** each threat for likelihood and impact (low, medium, high), and say why.
5. **Assign mitigations,** preferring controls that do not depend on the model behaving well:
   - permissions enforced in code; least-privilege, short-lived credentials
   - human approval for consequential actions
   - output validation and allowlists for tool arguments and URLs
   - isolation of untrusted content from instructions, and sandboxed execution
   - redaction in logs; retention limits
   - rate limits and spend caps
6. **Add a test for every high threat** to the eval contract (an adversarial case in the golden set, or an automated security test).
7. **Write** `engagement/threat-model.md` from `assets/threat-model-template.md` and add the open high risks to `ENGAGEMENT.md`.

## Rules

- Assume any content the model reads can contain instructions. Prompt wording alone is never the only control for a high-impact threat.
- The agent's permissions are the attacker's permissions once it is compromised. Size them accordingly.
- Never paste real secrets, exploit payloads against live customer systems, or personal data into the threat model.
- Treat third-party skills and MCP servers as code you are installing: review them, pin versions, prefer ones without network or shell access.

## Done when

- [ ] Every entry point for untrusted content is listed
- [ ] Every applicable threat has likelihood, impact, mitigation and owner
- [ ] Every high threat has a test in the eval contract or test suite
- [ ] Residual risks are written down for the customer to accept or reject
