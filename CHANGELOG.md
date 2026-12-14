# Changelog

All notable changes are listed here. Versions follow semantic versioning.

## Unreleased

## 0.2.0 (2026-12-15)
- Fifteen new preview skills: `stakeholder-map`, `use-case-scorecard`, `value-baseline`, `data-readiness-audit`, `integration-map`, `retrieval-design`, `agent-design`, `model-selection`, `prototype-sprint`, `mcp-server-scaffold`, `golden-dataset`, `red-team-run`, `observability-setup`, `adoption-plan`, `exec-readout`.
- Five new offline scripts with unit tests: use-case scorer, data profiler, golden-set checker and splitter, MCP server generator, trace report.
- `deploy-runbook` gains incident response and a tested kill switch.
- `engagement-kickoff` routing table covers all 25 skills; `ENGAGEMENT.md` is now optional for every skill.
- Shorter descriptions for all skills (5,200 characters in total) so the full pack stays light in every session.
- New `scripts/check_collisions.py` flags skills whose descriptions overlap; `tests/` runs in CI.
- New worked example: `examples/bluefin/`, one fictional engagement through all 25 skills.

## 0.1.0 (2026-12-07)
- First release with ten skills: `engagement-kickoff`, `discovery-interview`, `solution-architecture`, `eval-contract`, `threat-model`, `cost-model`, `deploy-runbook`, `customer-handover`, `field-feedback`, `pattern-harvest`.
- Offline scripts: eval gate (`eval-contract`) and cost calculator (`cost-model`).
- Claude Code plugin and marketplace manifests, install script, skill validator, trigger prompts and CI workflow.
