# #hold_my_beer

**The forward deployed engineer who does it all, as agent skills.**

A forward deployed engineer is two jobs in one person: the engineer who builds inside the customer's systems, and the strategist who owns the customer's problem, stakeholders and adoption. Most popular skill packs cover the first half (planning, test-driven development, code review). `hold-my-beer` covers the whole engagement:

frame → discover → design → build and prove → ship → hand over

It works with any agent that supports the open [Agent Skills](https://agentskills.io) format, including Claude Code, OpenAI Codex, GitHub Copilot and Gemini CLI.

## How it works

Twenty-five independent skills, grouped by the phase of an engagement. Each skill is a self-contained folder: install one or all of them. There is no orchestration engine – nothing runs a skill on its own, and nothing chains skills automatically. Each skill ends by suggesting what to run next, and `engagement-kickoff` keeps a table of those suggestions.

Skills share context through one optional file in the customer's repository, `engagement/ENGAGEMENT.md`: the problem, success metrics, stakeholders, constraints, decisions, risks and eval status. When it exists, skills read it and add their results; when it does not, they still work. Engagement artifacts always stay in the customer's repository or a private workspace, never in this pack.

```
1 Frame       engagement-kickoff · stakeholder-map · use-case-scorecard · value-baseline
2 Discover    discovery-interview · data-readiness-audit · integration-map
3 Design      solution-architecture · retrieval-design · agent-design · model-selection
4 Build+prove prototype-sprint · mcp-server-scaffold · golden-dataset · eval-contract · red-team-run
5 Ship        threat-model · cost-model · observability-setup · deploy-runbook · adoption-plan
6 Hand over   customer-handover · exec-readout · field-feedback · pattern-harvest
```

## Skills

Status: **stable** skills shipped in 0.1.0; **preview** skills are new in 0.2.0 and welcome field feedback.

| Phase | Skill | What it produces | Script | Status |
|---|---|---|---|---|
| Frame | `engagement-kickoff` | `ENGAGEMENT.md` and a suggested next skill | | stable |
| Frame | `stakeholder-map` | Who decides, approves or can block, and what each needs | | preview |
| Frame | `use-case-scorecard` | Ranked use cases in quick-win / strategic-bet quadrants | `score_use_cases.py` | preview |
| Frame | `value-baseline` | Today's volume, effort, errors and cost, with an after-launch plan | | preview |
| Discover | `discovery-interview` | Problem statement, success metrics and an honest AI-fit verdict | | stable |
| Discover | `data-readiness-audit` | Data profile, blockers and what to mask | `profile_data.py` | preview |
| Discover | `integration-map` | Systems, identity, owners, lead times and access requests | | preview |
| Design | `solution-architecture` | Architecture doc, trust boundaries and decision records | | stable |
| Design | `retrieval-design` | Chunking, metadata, hybrid search, permissions and retrieval evals | | preview |
| Design | `agent-design` | Autonomy level, tool contracts, approvals, limits and failure handling | | preview |
| Design | `model-selection` | Model per task from side-by-side tests, routing and pinned versions | | preview |
| Build and prove | `prototype-sprint` | One question, a time box, a demo script and a go/no-go | | preview |
| Build and prove | `mcp-server-scaffold` | A validated MCP server skeleton with tests | `scaffold_mcp.py` | preview |
| Build and prove | `golden-dataset` | Labelled cases, labelling guide, agreement and a fixed held-out split | `golden_check.py` | preview |
| Build and prove | `eval-contract` | Graders, calibrated judges and CI gates that define "done" | `eval_gate.py` | stable |
| Build and prove | `red-team-run` | Attack cases, findings with severity, fixes and re-tests | | preview |
| Ship | `threat-model` | LLM-specific threats with mitigations and owners | | stable |
| Ship | `cost-model` | Cost per request, month and outcome, plus peak load | `cost_model.py` | stable |
| Ship | `observability-setup` | Trace schema, targets, dashboards and alerts | `trace_report.py` | preview |
| Ship | `deploy-runbook` | Customer-only steps, staged rollout, rollback and incident response | | stable |
| Ship | `adoption-plan` | Training, communication, champions and adoption metrics | | preview |
| Hand over | `customer-handover` | Ownership matrix, operations guide and acceptance | | stable |
| Hand over | `exec-readout` | One-page results against baseline, with the decision needed | | preview |
| Hand over | `field-feedback` | Evidence-backed product feedback, stripped of customer details | | stable |
| Hand over | `pattern-harvest` | A new, tested skill from a repeated procedure | | stable |

`deploy-runbook` and `customer-handover` run only when you call them, because they produce artifacts that drive real-world actions.

See [`examples/bluefin/`](examples/bluefin/README.md) for one fictional engagement taken through all 25 skills, with real output from every script.

## Install

**Claude Code (plugin)**
```
/plugin marketplace add ankitkapurexl-wq/hold-my-beer
/plugin install hold-my-beer@hold-my-beer
```
Skills then appear as `/hold-my-beer:engagement-kickoff` and so on.

**Any agent, via the skills installer**
```
npx skills@latest add ankitkapurexl-wq/hold-my-beer
```

**Manual (any agent)**
```
git clone https://github.com/ankitkapurexl-wq/hold-my-beer
./hold-my-beer/scripts/install.sh            # copies skills into ./.claude/skills and ./.agents/skills
./hold-my-beer/scripts/install.sh --user     # or into ~/.claude/skills and ~/.agents/skills
```

**Claude.ai or the Claude API**
```
make zips    # builds one zip per skill in dist/, ready to upload
```

## Quick start

In your customer project, ask your agent:

> Start a new engagement for a support-assistant pilot.

It runs `engagement-kickoff`, creates `engagement/ENGAGEMENT.md` and tells you the next step. See [`examples/ENGAGEMENT.example.md`](examples/ENGAGEMENT.example.md) for a filled-in example with a fictional customer.

## What this is not

- Not a coding methodology. For planning, test-driven development and code review, pair it with packs such as [mattpocock/skills](https://github.com/mattpocock/skills) or [obra/superpowers](https://github.com/obra/superpowers).
- Not tied to one model vendor. Vendor-specific details belong in your engagement files, not in the skills.
- Not a place for customer data. Nothing customer-specific is ever written into this pack.

## Testing

```
make validate     # format rules for every skill and the manifests
make test         # unit tests for every bundled script
make collisions   # flags skills whose descriptions overlap too much
```

What these checks cover: every skill's format, every script's behaviour, and how distinct the descriptions are. What they do not cover yet: **trigger accuracy has not been benchmarked** – how reliably an agent picks the right skill for a real request. `evals/triggers.json` holds 10 should-trigger and 10 should-not-trigger prompts per skill for anyone who wants to run that benchmark; see [`evals/README.md`](evals/README.md).

## Security

All bundled scripts are short, readable, standard-library Python. They make no network calls and install nothing. Read them before you run them, as you should with any skill. See [SECURITY.md](SECURITY.md).

## Contributing

Issues and pull requests are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) and [SCOPE.md](SCOPE.md) first. Every skill must pass `python3 scripts/validate_skills.py`.

## License

[MIT](LICENSE) © 2026 Ankit Kapur
