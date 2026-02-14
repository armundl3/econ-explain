# Phased Roadmap

## Phase 0: Foundation (Week 1)
- Initialize repo with `uv`, lint, formatting, test harness, and Makefile
- Define data contracts and indicator taxonomy
- Create spec-driven acceptance tests for top 20 user questions

## Phase 1: Data Core (Weeks 2-3)
- Implement source connectors (BLS, Indeed, FRED)
- Build normalization pipeline and validation
- Persist raw + normalized series
- Add ingestion scheduler

## Phase 2: Intelligence Layer (Weeks 3-4)
- Build LangGraph workflow: retrieve -> analyze -> answer -> cite
- Add trend module (deltas, regime labels, anomaly heuristics)
- Implement response guardrails for uncertain/insufficient data

## Phase 3: MCP + UI (Weeks 4-5)
- MCP server with tools/resources/prompts
- Minimal frontend chat + trend snapshots
- End-to-end integration tests

## Phase 4: AWS Deployment (Week 6)
- Containerization + IaC baseline
- Deploy API/MCP/data jobs
- Add observability and cost controls

## Phase 5: Expansion (Post-MVP)
- Add more sources (BEA, Census, IMF, OECD)
- User watchlists + alerts
- Better forecasting models
