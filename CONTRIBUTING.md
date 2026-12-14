# Contributing

Thanks for helping. A few rules keep this pack small, fast and safe.

1. **Use it first.** Propose a skill only after doing the procedure in at least two real engagements.
2. **One folder per skill** under `skills/`, self-contained: `SKILL.md`, plus optional `references/`, `assets/` and `scripts/`. Do not reference files in other skills' folders.
3. **Follow the format.** Lowercase-hyphen `name` matching the folder; third-person `description` with "Use when…"; `license: MIT`; body under 500 lines with a "Done when" checklist. See `skills/pattern-harvest/references/skill-authoring-checklist.md`.
4. **Read `engagement/ENGAGEMENT.md` when it exists** and add results to it, but never require it: every skill must work on its own.
5. **Scripts:** standard library only, offline, documented, no package installs.
6. **No customer content.** Examples must be clearly fictional.
7. **Tests:** add trigger prompts to `evals/triggers.json` (10 should-trigger, 10 should-not) and run:
   ```
   python3 scripts/validate_skills.py
   make test collisions
   ```
8. **Changelog:** add a line under "Unreleased" in `CHANGELOG.md`.
