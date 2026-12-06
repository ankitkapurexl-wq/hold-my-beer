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
