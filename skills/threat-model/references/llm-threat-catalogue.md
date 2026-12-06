# LLM and agent threat catalogue

Use as a checklist. Each threat lists typical scenarios and controls that do not rely on the model behaving well.

## 1. Direct prompt injection
- Scenario: a user instructs the system to ignore its rules, reveal its instructions or take actions outside policy.
- Controls: policy enforced in code; tool permissions scoped to the user; refusal tests in evals; no secrets in prompts.

## 2. Indirect prompt injection
- Scenario: instructions hidden in a retrieved document, email, web page, file or tool output are followed by the model.
- Controls: treat all retrieved and tool content as data; mark it clearly; restrict what tools can do after reading untrusted content; human approval before consequential actions; adversarial documents in the golden set.

## 3. Data exfiltration
- Scenario: the model is tricked into placing sensitive data in a URL, image link, email, or tool call to an attacker-controlled destination.
- Controls: allowlist outbound domains and recipients; strip or block auto-loaded links in rendered output; validate tool arguments; egress controls on the runtime.

## 4. Excessive agency and tool abuse
- Scenario: an agent deletes, sends, pays or changes records beyond what the task needed.
- Controls: least-privilege credentials per tool; read-only by default; approval gates; step, time and spend limits; full audit trail.

## 5. Broken access control in retrieval
- Scenario: a user receives content from documents they are not allowed to see because the index ignores permissions.
- Controls: permission filtering at query time with the user's identity; per-tenant indexes; tests with users of different roles.

## 6. Sensitive data in prompts, outputs and logs
- Scenario: personal or confidential data is sent to a vendor region it must not leave, or kept in logs longer than allowed.
- Controls: data classification per field; redaction before logging; region pinning; retention limits; vendor data-processing terms checked.

## 7. Insecure output handling
- Scenario: model output is executed or rendered without checks (SQL, shell, HTML, code), leading to injection.
- Controls: parameterised queries; sandboxed execution; output encoding; schema validation.

## 8. Supply chain: skills, MCP servers, models, packages
- Scenario: a third-party skill or MCP server contains malicious scripts or exfiltrates data; a dependency is compromised.
- Controls: review before install; pin versions and checksums; prefer offline, standard-library scripts; run with minimal permissions; maintain an inventory.

## 9. Denial of wallet and availability
- Scenario: crafted inputs cause long loops, huge contexts or many tool calls, driving cost and latency up.
- Controls: per-user rate limits; maximum tokens, steps and spend per request; alerts on cost anomalies.

## 10. Hallucination with consequences
- Scenario: confident wrong answers are acted on (financial, legal, medical, operational).
- Controls: grounding with citations; abstain and escalate paths; human review for high-impact outputs; groundedness gates in evals.

## 11. Model and prompt drift
- Scenario: a model or prompt update silently degrades a safety behaviour.
- Controls: version pinning; eval gates on every change; staged rollout with monitoring.
