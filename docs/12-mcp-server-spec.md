# MCP Server Specification

## 1. Purpose
Expose economy intelligence capabilities to any MCP-compatible client/agent.

## 2. Transport
- Local dev: stdio
- Network mode: HTTP/SSE (optional post-MVP)

## 3. MCP Tools (MVP)
- `get_indicator_latest`
  - input: `{ indicator_code: str }`
  - output: latest value, date, source, freshness
- `get_indicator_trend`
  - input: `{ indicator_code: str, lookback_months: int }`
  - output: MoM/YoY/rolling metrics + trend label
- `compare_indicators`
  - input: `{ indicator_codes: [str], lookback_months: int }`
  - output: aligned comparison summary
- `generate_labor_report`
  - input: `{ period: str }`
  - output: structured labor market brief

## 4. MCP Resources
- `economy://indicators/catalog`
- `economy://indicators/{code}/history`
- `economy://reports/latest-weekly-labor`

## 5. MCP Prompts
- `prompt://economic-brief`
- `prompt://labor-market-diagnosis`

## 6. Tool Quality Rules
- Every tool response includes `as_of_date`, `source`, `confidence`, `staleness`.
- If required data missing, return structured error with remediation hint.

## 7. Testing Requirements
- Contract tests for tool schema
- Golden-response tests for stable fixtures
- Failure-path tests for stale/missing data

## 8. Versioning
- Start with `v0` tool namespace
- Breaking changes require parallel `v1` rollout
