# #hold_my_beer

**The forward deployed engineer who does it all, as agent skills.**

A forward deployed engineer is two jobs in one person: the engineer who builds inside the customer's systems, and the strategist who owns the customer's problem, stakeholders and adoption. Most popular skill packs cover the first half (planning, test-driven development, code review). `hold-my-beer` covers the whole engagement:

discovery → architecture → eval contract → threat model → cost model → deployment → handover → product feedback

It works with any agent that supports the open [Agent Skills](https://agentskills.io) format, including Claude Code, OpenAI Codex, GitHub Copilot and Gemini CLI.

## How it works

Every skill reads and updates one shared file in the customer's repository: `engagement/ENGAGEMENT.md`. It holds the problem, success metrics, stakeholders, constraints, decisions, risks and eval status, so each step builds on the last and nothing lives only in someone's head. Engagement artifacts always stay in the customer's repository or a private workspace, never in this pack.

```
engagement-kickoff ─▶ discovery-interview ─▶ solution-architecture ─▶ eval-contract
                                                                          │
   field-feedback ◀─ customer-handover ◀─ deploy-runbook ◀─ cost-model ◀─ threat-model
         │
         └─▶ pattern-harvest (turn what you learned into a new skill)
```

## Skills

| Skill | What it does | Use when |
|---|---|---|
| `engagement-kickoff` | Creates or resumes `ENGAGEMENT.md` and routes to the next skill | Starting or resuming an engagement |
| `discovery-interview` | Structured discovery: workflow, baseline, success metric, data, constraints, and an honest "is AI the right tool?" verdict | Before any design work |
| `solution-architecture` | Customer-facing architecture doc with trust boundaries, pattern choice (workflow, RAG, tools, skills, agents), model choice and ADRs | Proposing or changing a design |
| `eval-contract` | Golden set, graders, calibrated judges and CI gates that define "done"; includes an offline gate script | Before building; before any prompt or model change |
| `threat-model` | Threat model for LLM apps and agents: injection, exfiltration, tool abuse, data in logs, supply chain, denial of wallet | Before touching production data or tools |
| `cost-model` | Cost per request, per month and per outcome across scenarios, plus peak throughput; includes an offline calculator | Business cases, budgets, capacity planning |
| `deploy-runbook` | Production runbook with customer-only steps, pre-flight checks, staged rollout and rollback | Moving into the customer's production environment |
| `customer-handover` | Ownership matrix, operations guide, change procedures, training and acceptance | Ending an engagement or changing owners |
| `field-feedback` | Turns deployment friction into evidence-backed product feedback, stripped of customer details | A platform gap blocks the customer |
| `pattern-harvest` | Turns a repeated procedure into a new, tested skill | After delivery |

`deploy-runbook` and `customer-handover` run only when you call them, because they produce artifacts that drive real-world actions.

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

## Security

All bundled scripts are short, readable, standard-library Python. They make no network calls and install nothing. Read them before you run them, as you should with any skill. See [SECURITY.md](SECURITY.md).

## Contributing

Issues and pull requests are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) and [SCOPE.md](SCOPE.md) first. Every skill must pass `python3 scripts/validate_skills.py`.

## License

[MIT](LICENSE) © 2026 Ankit Kapur
