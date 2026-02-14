# Economy Copilot

Economy Copilot is a local-first project for economic Q&A and trend tracking, with an MCP server target architecture.

See detailed product and system docs in `/docs`.
Start from `/docs/00-recreate-from-scratch.md` for full machine bootstrap.

## Prerequisites
- `pyenv`
- `uv`

## Install Tooling Dependencies
### 1) Install `pyenv`
macOS (Homebrew):
```bash
brew update
brew install pyenv
```

Linux:
```bash
curl -fsSL https://pyenv.run | bash
```

Then add `pyenv` init to your shell config and restart shell:
```bash
eval "$(pyenv init -)"
```

### 2) Install Python version for this repo
```bash
pyenv install 3.12.8
pyenv local 3.12.8
python --version
```

### 3) Install `uv`
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Verify:
```bash
uv --version
```

## Setup
```bash
uv venv
uv sync --extra dev
cp .env.example .env
source .venv/bin/activate
```

Or run:
```bash
make setup
cp .env.example .env
source .venv/bin/activate
```

Edit `.env` with credentials and runtime settings before ingestion/API runs.

## USAGE
### Run quality checks
```bash
make lint
make typecheck
make test
```

### Run specific test suites
```bash
make test-unit
make test-integration
```

### Run local API
```bash
make run-api
```

Then open:
- `http://127.0.0.1:8000/health`

### Run one BLS ingestion pass
```bash
make ingest-once
```

### Run one Indeed ingestion pass
```bash
make ingest-indeed-once
```

### Run one FRED ingestion pass
```bash
make ingest-fred-once
```

Configure credentials and source parameters in `.env`:
- `BLS_API_KEY`, `BLS_SERIES_IDS`, `BLS_START_YEAR`, `BLS_END_YEAR`
- `INDEED_API_KEY`, `INDEED_BASE_URL`, `INDEED_SERIES_ENDPOINT`, `INDEED_SERIES_IDS`, `INDEED_START_DATE`, `INDEED_END_DATE`
- `FRED_API_KEY`, `FRED_BASE_URL`, `FRED_SERIES_IDS`, `FRED_START_DATE`, `FRED_END_DATE`

## Project Layout
- `src/econ_explain/` - application code
- `tests/unit/` - unit tests
- `tests/integration/` - integration tests
- `docs/` - product and engineering specs

## Next Milestone
Milestone 2 (data connectors) is defined in `/docs/11-implementation-plan.md`.

## Documentation Contract
If code behavior, setup, interfaces, or workflows change, update the relevant Markdown docs in the same change.
Reference: `/docs/13-documentation-policy.md`.
