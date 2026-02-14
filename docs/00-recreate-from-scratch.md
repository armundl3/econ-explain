# Recreate From Scratch

Use this runbook to rebuild the project from an empty machine.

## 1. Clone and Enter Project
```bash
git clone <your-repo-url> econ-explain
cd econ-explain
```

## 2. Install Tooling
Install `pyenv`:
```bash
brew update
brew install pyenv
```

Install `uv`:
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

## 3. Install and Pin Python
```bash
pyenv install 3.12.8
pyenv local 3.12.8
python --version
```

Expected: `Python 3.12.8`

## 4. Create Virtual Environment and Install Dependencies
```bash
uv venv
uv sync --extra dev
source .venv/bin/activate
```

Shortcut:
```bash
make setup
source .venv/bin/activate
```

## 5. Configure Environment
```bash
cp .env.example .env
```

Fill `.env` values for local runs:
- `APP_ENV`
- `BLS_API_KEY`, `BLS_SERIES_IDS`, `BLS_START_YEAR`, `BLS_END_YEAR`
- `INDEED_API_KEY`, `INDEED_BASE_URL`, `INDEED_SERIES_ENDPOINT`, `INDEED_SERIES_IDS`, `INDEED_START_DATE`, `INDEED_END_DATE`
- `FRED_API_KEY`, `FRED_BASE_URL`, `FRED_SERIES_IDS`, `FRED_START_DATE`, `FRED_END_DATE`

## 6. Validate Build
```bash
make lint
make typecheck
make test
```

Expected: all commands pass.

## 7. Smoke Run
API:
```bash
make run-api
```

Ingestion samples:
```bash
make ingest-once
make ingest-indeed-once
make ingest-fred-once
```

## 8. Canonical Docs to Continue Development
- `docs/11-implementation-plan.md`
- `docs/12-mcp-server-spec.md`
- `docs/09-testing-strategy.md`
- `docs/13-documentation-policy.md`
