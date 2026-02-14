# Technical Specification

## 1. Stack
- Language: Python 3.12+
- Package manager: `uv`
- Agent orchestration: LangGraph
- MCP framework: Python MCP SDK (FastMCP-style server)
- API layer: FastAPI
- Storage:
  - `PostgreSQL` (+ TimescaleDB optional) for persistent series/events
  - `DuckDB` for local analytics and offline experiments
  - `Redis` optional for caching
- Frontend: lightweight React or Next.js (or Streamlit for fastest MVP)
- Testing: `pytest`, `pytest-asyncio`, `hypothesis` (optional)

## 2. Service Boundaries
- `ingestion-service`: connectors + normalization + scheduler
- `analysis-service`: trend calculations + reasoning helpers
- `chat-service`: LangGraph execution + response formatter
- `mcp-server`: tools/resources/prompts for agent interoperability

## 3. LLM Provider Strategy
Abstract provider interface:
- Local: Ollama models (default local mode)
- Cloud: OpenAI/Anthropic-compatible adapter
- Rule: select provider via config/env, no code changes

## 4. Config
- `.env` for local secrets and runtime config
- `.env.example` committed as the template contract
- typed config module (`pydantic-settings`) with strict validation at startup

## 5. Observability
- Structured logging (JSON)
- Metrics: ingestion duration, answer latency, tool error rates
- Tracing hooks for LangGraph nodes

## 6. Security
- No secrets in repo
- Input sanitation on tool params
- Rate limiting on public endpoints
