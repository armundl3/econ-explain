# Economy Copilot Docs

This folder defines the product, engineering, and delivery blueprint for an **economy-focused chatbot** that:
- answers interactive questions about current macro/labor conditions,
- tracks trends and recurring reports,
- exposes capabilities through an **MCP server**,
- runs locally first, then deploys on AWS.

## Document Order
1. `00-recreate-from-scratch.md`
2. `01-product-vision.md`
3. `02-mvp-scope.md`
4. `03-phased-roadmap.md`
5. `04-prd.md`
6. `05-functional-spec.md`
7. `06-technical-spec.md`
8. `07-system-design.md`
9. `08-data-sources-and-ingestion.md`
10. `09-testing-strategy.md`
11. `10-devops-and-cicd.md`
12. `11-implementation-plan.md`
13. `12-mcp-server-spec.md`
14. `13-documentation-policy.md`

## How To Use With Codex / Claude
1. Start with `00-recreate-from-scratch.md`, then `02-mvp-scope.md`, then `11-implementation-plan.md`.
2. Ask the coding agent to implement one milestone at a time.
3. Require tests in every PR using `09-testing-strategy.md`.
4. Use `12-mcp-server-spec.md` as the contract for MCP features.
5. Enforce doc updates in every change using `13-documentation-policy.md`.

## Suggested Prompt Template
```text
Use the docs in /docs as the source of truth. Implement Milestone <X> from 11-implementation-plan.md.
Constraints:
- Python + uv
- LangGraph orchestration
- MCP server contract in 12-mcp-server-spec.md
- Add/update tests per 09-testing-strategy.md
- Update docs when assumptions change
Return:
1) code changes
2) tests
3) run commands
4) open risks
```
