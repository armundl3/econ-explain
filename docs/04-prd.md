# Product Requirements Document (PRD)

## 1. Objective
Provide a trustworthy economic copilot for conversational analysis and trend monitoring, exposed both as app features and MCP capabilities.

## 2. User Stories
- As a user, I can ask: "What changed in unemployment this month?" and get a concise, cited answer.
- As a user, I can ask: "Is hiring cooling in tech?" and receive trend evidence with caveats.
- As a user, I can request weekly summaries of key indicators.
- As an AI agent developer, I can call MCP tools/resources to retrieve data and analysis.

## 3. Functional Requirements
- FR-1: Chat Q&A with citations and timestamps
- FR-2: Indicator trend computation (MoM, YoY, rolling averages)
- FR-3: Scheduled ingestion from at least 3 sources
- FR-4: MCP server exposing tool-based retrieval and analysis
- FR-5: Source-level confidence and freshness metadata

## 4. Non-Functional Requirements
- NFR-1: Deterministic test mode for core analysis pipelines
- NFR-2: p95 API response under 8 seconds for standard questions
- NFR-3: >= 95% ingestion job success rate
- NFR-4: Local-first setup in <= 15 minutes on clean machine

## 5. KPIs
- Weekly active users (for app mode)
- Answer citation coverage
- Freshness SLA adherence
- Trend alert precision (manual eval)

## 6. Risks
- Source schema changes
- LLM hallucinations
- Data lag across sources
- Cost spikes for hosted LLM APIs

## 7. Mitigations
- Contract tests per data source
- Strict citation gate in answer formatter
- Fallback responses when data stale or missing
- LLM provider abstraction with local model fallback
