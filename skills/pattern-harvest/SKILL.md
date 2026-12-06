---
name: pattern-harvest
description: Converts a repeatable step from a finished engagement into a new, reusable agent skill that follows the Agent Skills format, with a precise description, a lean SKILL.md, templates, trigger tests and behaviour tests, and no customer-specific content. Use after a delivery when the same procedure was done by hand more than once, or when a team wants to codify a deployment pattern.
license: MIT
argument-hint: "[the repeated procedure]"
---

# Pattern harvest

Every engagement teaches something that should not have to be learned again. This skill turns that lesson into a skill the next engagement can load.

## When a pattern is worth harvesting

- It was done at least twice, by hand, with the same steps.
- It needs knowledge the model does not have by default (a procedure, a checklist, a template, a script).
- Doing it wrong is costly or common.

If none apply, write a note in `ENGAGEMENT.md` instead.

## Steps

1. **Describe the procedure** as it was actually done: inputs, steps, outputs, the mistakes made along the way.
2. **Generalise.** Remove customer names, systems, data and anything confidential. Replace them with placeholders and examples that are clearly fictional.
3. **Name it:** lowercase letters, numbers and hyphens, up to 64 characters, matching the folder name. Prefer a verb or gerund. Do not use reserved words such as "claude" or "anthropic".
4. **Write the description** in the third person: what it does, then "Use when…" with the words a user would actually say. Up to 1,024 characters; aim for under 400.
5. **Write SKILL.md** following `references/skill-authoring-checklist.md`: steps in order, rules, and a "Done when" checklist. Keep it under 500 lines (aim for under 150). Move detail to `references/` and templates to `assets/`, one level deep.
6. **Scripts,** if any: standard library only, no network access, no package installation, readable, with a usage docstring. Never download and execute code.
7. **Test the trigger:** write at least 10 requests that should activate the skill and 10 that should not; check them with the agent you use.
8. **Test the behaviour:** run at least 3 realistic scenarios end to end, ideally on a small and a large model, and fix what the agent misreads.
9. **Add it** to the pack (or the team's private skills folder) with a changelog entry.

## Done when

- [ ] Name and description follow the format rules
- [ ] No customer-identifying or confidential content anywhere in the skill
- [ ] Trigger and behaviour tests are written and pass
- [ ] Scripts are offline, standard-library and documented
