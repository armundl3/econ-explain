# Documentation Policy

## Rule
Any project change that affects behavior, setup, interfaces, or workflows must include corresponding Markdown doc updates in the same change.

## When Docs Must Be Updated
- New commands, scripts, make targets, or runbooks
- New configuration keys, secrets, or environment variables
- New source connectors, APIs, MCP tools/resources/prompts
- Changes to architecture, testing strategy, or deployment workflow
- Scope, milestone, or acceptance criteria changes

## Minimum Update Set
For most engineering changes, update at least:
- `README.md` for user-facing setup/usage impact
- one or more files in `docs/` for product/technical contract impact

## PR Checklist
- [ ] Code changes implemented
- [ ] Tests added/updated and passing
- [ ] Docs updated for all affected behavior
- [ ] `.env.example` updated if config changed

## Enforcement Guidance
If a change is intentionally docs-free, state why in the PR description.
