# Runbook: <system> → <environment>

- Release / version:
- Planned date and window:
- Deployment lead:
- Customer change reference:

## Components
| Component | Environment | Where it runs | Owner |
|---|---|---|---|
|  |  |  |  |

## Customer-only steps
| # | Action | Who | Typical lead time | Request text | Verified by | Done |
|---|---|---|---|---|---|---|
| 1 |  |  |  |  |  | [ ] |

## Secrets and configuration (names only, never values)
| Name | Stored in | Used by | Rotation owner |
|---|---|---|---|
|  |  |  |  |

## Pre-flight checks
- [ ] Dependencies reachable from the runtime
- [ ] Sign-in works end to end with a test user
- [ ] Model endpoint reachable; rate limits sufficient for peak
- [ ] Eval gates pass on the release candidate (link to run)
- [ ] Dashboards and alerts live
- [ ] Rollback rehearsed in staging

## Rollout
| Stage | Audience | Entry criteria | Watch period | Stop if |
|---|---|---|---|---|
| 1 | Shadow / internal |  |  |  |
| 2 | 5% |  |  |  |
| 3 | 100% |  |  |  |

## Rollback
1. Step (owner, duration, verification)

## Go-live monitoring
- Dashboards:
- Alerts:
- On call:
- Escalation path:

## Incident response
| Severity | Example | First action | Who can act | Who is told |
|---|---|---|---|---|
| 1 – critical | Data exposed to the wrong user; unauthorised writes | Disable the feature (kill switch); preserve traces |  |  |
| 2 – high | Wrong or harmful answers at scale; runaway cost | Switch to fallback mode or roll back prompt / model version |  |  |
| 3 – medium | One tool failing; latency target missed | Disable the tool; raise limits or scale |  |  |
| 4 – low | Isolated wrong answer | Log, add to golden set, review weekly |  |  |

Kill switch: <how to turn the AI feature off without a deployment> — tested on YYYY-MM-DD
