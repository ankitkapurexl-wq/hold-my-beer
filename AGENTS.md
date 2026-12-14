# Guidance for agents working on this repository

This repository is a pack of Agent Skills for forward deployed engineering.

- Skills live in `skills/<name>/SKILL.md`. Each folder is self-contained.
- Follow the rules in `CONTRIBUTING.md` and `skills/pattern-harvest/references/skill-authoring-checklist.md`.
- Run `make validate test collisions` after any change and fix every error.
- Skills are independent: no skill may depend on another skill's files or on `ENGAGEMENT.md` existing.
- Never add real customer names, data, credentials or confidential material. Examples must be fictional.
- Scripts must be standard-library Python, offline, and documented.
- Keep descriptions short and specific: they load into every session that has the pack installed.
