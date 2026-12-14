---
name: use-case-scorecard
description: Ranks candidate AI use cases on value, feasibility, data readiness, risk and time to value, with a scoring script. Use when a customer has a long list of AI ideas and must choose what to build first.
license: MIT
argument-hint: "[path to candidates file]"
---

# Use-case scorecard

Customers arrive with twenty ideas and budget for two. Choosing by enthusiasm picks the hardest one. This skill scores every candidate on the same scale, makes the trade-offs visible, and produces a ranked shortlist the sponsor can defend.

## Inputs

A list of candidate use cases from workshops, a backlog or the user. For each, you need a one-line problem, the team it serves and rough volume. Read `engagement/ENGAGEMENT.md` for strategy and constraints if present.

## Steps

1. **Write each candidate as one sentence:** who, does what, how often, and what a better outcome is. Merge duplicates. Split candidates that hide two problems.
2. **Score each criterion 1–5** using the anchors in `references/scoring-guide.md`:
   - **value** – money, time or risk at stake per year
   - **feasibility** – can current models and patterns do this reliably
   - **data_readiness** – is the needed data available, accessible and good enough
   - **risk** – harm from a wrong output, regulatory exposure (higher is riskier)
   - **time_to_value** – how soon a first version helps real users (higher is faster)
   Write a one-line reason next to every score. A score without a reason is a guess.
3. **Agree the weights** with the sponsor before seeing the ranking. Defaults are in `assets/use-cases-example.json`.
4. **Run the scorer:**
   ```bash
   python3 scripts/score_use_cases.py engagement/use-cases.json
   python3 scripts/score_use_cases.py engagement/use-cases.json --format csv > engagement/use-case-ranking.csv
   ```
   It prints a ranked table and puts each candidate in a quadrant: **quick win** (high value, high ease), **strategic bet** (high value, low ease), **fill-in** (low value, high ease) or **park**. Any candidate with risk 5 or data readiness 1 is flagged as blocked, whatever its score.
5. **Sanity-check the top three** with the people who would use them. A high score that users do not want is a low score.
6. **Recommend one to build first and one to prepare next,** with the reason in two sentences each. Record the decision in `ENGAGEMENT.md`.

## Rules

- Score with at least two people from the customer side; one person's scores reflect one person's priorities.
- Do not change weights after seeing the ranking without recording why.
- Value estimates need a source (volume × time × cost, or a loss figure). Run `value-baseline` for the chosen case before promising savings.

## Done when

- [ ] Every candidate has five scores, each with a reason
- [ ] Weights were agreed before ranking and are recorded
- [ ] The ranked table and quadrants are saved in the engagement folder
- [ ] One build-first and one prepare-next choice are recorded with reasons

## Next

`value-baseline` for the chosen use case, then `discovery-interview`.
