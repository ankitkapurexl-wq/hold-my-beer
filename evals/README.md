# Evals for the skills themselves

> Status: the prompts are written; trigger accuracy has **not** been benchmarked yet. Results from any agent and model are welcome as an issue or pull request.

`make collisions` runs an offline lexical check over the same prompts. It is a rough proxy for overlap between skills, not a measure of how a real model routes.

`triggers.json` lists, for every skill, at least 10 requests that should activate it and 10 that should not. Use them to check that descriptions are specific enough:

1. Install the pack in a scratch project.
2. Send each prompt to your agent in a fresh session.
3. Record whether the expected skill loaded.
4. Fix descriptions that miss "should" prompts or fire on "should_not" prompts, then re-run.

Behaviour tests: for each skill, run at least three realistic scenarios end to end (for example with `examples/ENGAGEMENT.example.md`) and check the artifacts against the skill's "Done when" checklist. Try at least one small and one large model.
