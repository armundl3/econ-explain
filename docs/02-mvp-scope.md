# MVP Scope

## Goal
Ship a usable local product in 4-6 weeks that demonstrates:
- high-quality Q&A on current economy,
- trend tracking over time,
- MCP server exposure,
- testable architecture.

## In Scope (MVP)
- Chat endpoint with source-cited answers
- Data ingestion for:
  - Bureau of Labor Statistics (BLS)
  - Indeed Hiring Lab
  - FRED (recommended addition)
- Time-series storage for tracked indicators
- Daily/weekly ingestion jobs
- Basic trend detection (moving averages, MoM/YoY deltas, anomaly flags)
- MCP server with tools/resources/prompts
- Local UI (minimal web app)
- Local deployment and one AWS deployment path
- Unit + integration tests in CI

## Out of Scope (Post-MVP)
- Portfolio optimization or trading automation
- Real-time streaming dashboards (<1 min latency)
- Multi-tenant auth and billing
- Mobile apps

## MVP Success Criteria
- Answer quality: >= 90% of benchmark questions return cited, relevant answers.
- Data freshness: scheduled ingestion success >= 95% over 2 weeks.
- Latency: p95 response < 8s for common questions.
- Reliability: integration test suite green in CI.
