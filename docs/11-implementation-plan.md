# Implementation Plan

## Current Status Snapshot
- Milestone 1 is implemented: project scaffold, `uv`, `Makefile`, CI, test harness.
- Milestone 2 is partially implemented: BLS/Indeed/FRED connectors with unit, contract, and integration tests plus `.env`-based settings.
- Remaining Milestone 2 work: persistence layer (`upsert`) and end-to-end ingestion into DB tables.

## Milestone 1: Project Skeleton
Deliverables:
- Python project with `uv`
- package layout (`src/`, `tests/`, `docs/`)
- Makefile commands
- CI workflow scaffold

Exit Criteria:
- `make test`, `make lint`, `make typecheck` pass

## Milestone 2: Data Connectors
Deliverables:
- BLS connector + tests
- Indeed connector + tests
- FRED connector + tests
- canonical models and DB tables

Exit Criteria:
- integration test loads sample datasets end-to-end

## Milestone 3: Trend Engine
Deliverables:
- MoM/YoY/rolling calculations
- trend labels and anomaly flags
- report generation primitives

Exit Criteria:
- deterministic test outputs for benchmark fixtures

## Milestone 4: Chat + LangGraph
Deliverables:
- LangGraph pipeline
- provider abstraction (Ollama + cloud API)
- citation-enforced response formatting

Exit Criteria:
- e2e tests pass on core question set

## Milestone 5: MCP Server
Deliverables:
- MCP tools/resources/prompts
- test harness for MCP contract

Exit Criteria:
- external MCP client can query indicators and request summaries

## Milestone 6: Frontend + Deployment
Deliverables:
- minimal UI
- Docker + AWS deployment path
- runbook docs

Exit Criteria:
- staging URL functional and monitored
