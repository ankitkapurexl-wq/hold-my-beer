---
name: model-selection
description: Chooses a model for each task by quality, latency, cost and data-handling constraints, including small models and routing, from side-by-side tests. Use when picking or changing models for a solution.
license: MIT
---

# Model selection

"Which model?" is answered per task, not per project, and by measurement on the customer's cases, not by leaderboards. This skill sets up a fair comparison and records the choice so it can be revisited when prices or models change.

## Inputs

Read `engagement/architecture.md`, `engagement/agent-spec.md` or `engagement/retrieval.md` for the tasks, `engagement/evals/` for the golden set, and `ENGAGEMENT.md` for constraints: data residency, approved vendors, on-premises requirements, budget.

## Steps

1. **List the model tasks.** Each distinct call is a task: classify, extract, answer with citations, plan, call tools, summarise, embed, rerank. Tasks have different needs.
2. **Apply hard constraints first** and remove models that fail them: where the data may be processed, whether the vendor may retain data, approved vendors and regions, open-weight or on-premises requirements, context length needed, tool-calling or structured-output support.
3. **Shortlist two to four candidates per task,** including at least one smaller or cheaper option. Small models often match large ones on narrow tasks such as classification and extraction.
4. **Test side by side** on the same golden cases with the same prompt approach, adjusted only for each model's documented format. Measure per task: quality on the eval gates, latency p50 and p95, cost per case (`cost-model`), structured-output validity and refusal rate.
5. **Consider routing:** send easy or low-risk cases to a small model and hard or high-risk cases to a larger one. Define the routing signal (a classifier, a confidence score, a rule) and evaluate the router itself.
6. **Decide and record** each choice as a decision record: the candidates, results table, the winner, the runner-up and the trigger to revisit (a new model version, a price change, a drop in quality).
7. **Pin versions.** Use exact model versions in configuration, never aliases that change underneath you, and plan how upgrades will be tested through `eval-contract` gates.
8. Write `engagement/model-selection.md` from `assets/model-comparison-template.md`.

## Rules

- Record the date of every price and the source; prices change often.
- Never compare models on different prompts, different cases or a handful of examples.
- Data-handling terms are a hard constraint, not a weighting factor. Confirm them with the customer's legal or privacy team.

## Done when

- [ ] Every model task has a chosen model and a runner-up
- [ ] Choices are backed by results on the customer's golden cases
- [ ] Hard constraints are confirmed by the customer
- [ ] Versions are pinned and an upgrade test path exists

## Next

`cost-model` with the chosen models; `observability-setup` to track quality and cost by model in production.
