# Skill authoring checklist

Based on the Agent Skills specification (agentskills.io) and Anthropic's published skill authoring best practices.

## Frontmatter
- [ ] `name`: lowercase letters, numbers and hyphens; up to 64 characters; matches the folder name
- [ ] `description`: third person; what it does and when to use it; trigger words users actually say; up to 1,024 characters
- [ ] `license` set
- [ ] Client-specific fields only where they help (for example `disable-model-invocation: true` for skills with side effects that should run only when a user asks)

## Body
- [ ] Opens with one or two sentences on why the skill exists
- [ ] Steps are numbered and in the order they are done
- [ ] Rules are concrete and checkable
- [ ] Ends with a "Done when" checklist
- [ ] Under 500 lines; detail moved to `references/`, templates to `assets/`
- [ ] Files referenced by relative path, one level deep
- [ ] No time-sensitive facts (prices, version numbers) unless dated and sourced

## Scripts
- [ ] Standard library only; no network; no package installs
- [ ] Clear usage docstring and helpful error messages
- [ ] Deterministic where possible; exit codes meaningful

## Safety and confidentiality
- [ ] No secrets, personal data or customer-identifying content
- [ ] Redaction rule stated where the skill writes artifacts
- [ ] Destructive actions require explicit user approval

## Testing
- [ ] 10+ prompts that should trigger, 10+ that should not
- [ ] 3+ end-to-end scenarios with expected artifacts
- [ ] Checked with at least one small and one large model
