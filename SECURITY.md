# Security

Agent skills can contain instructions and scripts that run on your machine. Treat any skill pack, including this one, as code you are installing.

## What this pack promises
- Bundled scripts are standard-library Python, make no network calls, install no packages and never download or execute other code.
- Skills never ask for secrets to be written into files, and include redaction rules for artifacts they produce.
- Skills that produce artifacts which drive real-world actions (`deploy-runbook`, `customer-handover`) run only when a user invokes them.

## What you should do
- Read every script before running it.
- Pin a release tag rather than tracking `main`.
- Keep engagement files (`engagement/`) in the customer's private repository with the same access controls as the source data.

## Reporting a vulnerability
Please open a private security advisory on GitHub (Security → Report a vulnerability) rather than a public issue. Include the affected skill, the steps to reproduce and the impact.
