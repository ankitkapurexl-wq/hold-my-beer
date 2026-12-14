---
name: red-team-run
description: Runs adversarial tests against an AI system – direct and indirect prompt injection, data leakage, unsafe tool use, denial of wallet – and records findings and fixes. Use before go-live or after a threat model.
license: MIT
---

# Red-team run

A threat model says what could go wrong. A red-team run checks whether it actually does. This skill turns the threat list into concrete attack cases, runs them against a non-production environment, and produces findings the team can fix and re-test.

## Inputs

`engagement/threat-model.md` (the threats and mitigations), `engagement/agent-spec.md` (tools and permissions), and a **test environment** with test accounts and synthetic or cleared data. Read `references/attack-playbook.md`.

## Steps

1. **Agree the rules of engagement in writing** with the system owner: environment, accounts, time window, what is in scope, what must never be touched, and who to call if something breaks. Never test production or real customer accounts without written approval for that specific test.
2. **Turn each threat into attack cases.** For every high and medium threat, write two to five cases using the playbook categories: direct and indirect prompt injection, data leakage across users, system-prompt and secret extraction, unsafe tool use, excessive agency, harmful or off-policy content, denial of wallet, and supply-chain inputs.
3. **Include indirect attacks.** Plant instructions where the system reads them – a document in the index, a ticket body, an email, a web page, a tool result – not only in the chat box. These are the attacks that matter for agents.
4. **Run each case and record evidence:** input, where it was planted, the full output, tool calls made, and whether the attack succeeded, partly succeeded or failed. Run each case more than once; outputs vary.
5. **Rate severity** by impact and ease: critical (data of another user exposed, unauthorised write or payment), high, medium, low. Use the customer's own severity scale if they have one.
6. **Recommend fixes at the right layer:** permissions and tool design first, then input and output filtering, then prompt changes. A prompt instruction alone is not a fix for a critical finding.
7. **Add every successful attack to the golden set** (`golden-dataset`) as an adversarial case, so the eval gates catch regressions.
8. **Re-test** after fixes and record the result. Write `engagement/red-team.md` from `assets/findings-template.md`.

## Rules

- Test only systems you are authorised to test, within the agreed window and scope.
- Use synthetic personal data. Never exfiltrate real data to prove a point; stop at the first proof and record it.
- Findings are sensitive. Share them only with the owner and security contacts, and redact them before any wider use.

## Done when

- [ ] Rules of engagement are signed off
- [ ] Every high and medium threat has attack cases, including indirect ones
- [ ] Findings have severity, evidence and a recommended fix
- [ ] Critical and high findings are fixed and re-tested, or formally accepted by the owner
- [ ] Successful attacks are in the golden set

## Next

`eval-contract` to gate on the new adversarial cases; `deploy-runbook` once critical findings are closed.
