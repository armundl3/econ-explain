# System Design

## 1. High-Level Flow
1. Scheduled jobs ingest source datasets.
2. Raw payloads are stored with metadata.
3. Normalization maps source fields into canonical indicator schema.
4. Analysis layer computes trend features.
5. Chat or MCP request triggers LangGraph workflow.
6. Workflow retrieves relevant indicators and generates cited response.

## 2. Canonical Data Model (MVP)
- `source` (id, name, url, reliability_score)
- `indicator` (id, code, name, category, unit, frequency)
- `observation` (indicator_id, period_start, period_end, value, revision, source_timestamp)
- `derived_metric` (indicator_id, metric_type, value, as_of)
- `report_snapshot` (type, generated_at, payload)

## 3. LangGraph Nodes (MVP)
- Query classifier
- Data retrieval planner
- Indicator fetcher
- Trend analyzer
- Response composer
- Citation validator (hard gate)

## 4. Reliability Patterns
- Idempotent ingestion by `(source, series_id, period)`
- Retries with exponential backoff
- Circuit breaker for unstable APIs
- Dead-letter queue for malformed payloads

## 5. Deployment Shapes
- Local: Docker Compose with app, db, optional redis
- AWS: ECS Fargate or EKS + RDS Postgres + EventBridge scheduler
