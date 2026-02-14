.DEFAULT_GOAL := help

.PHONY: help setup test test-unit test-integration lint typecheck run-api ingest-once ingest-indeed-once ingest-fred-once

help:
	@echo "Available targets:"
	@echo "  make setup             Create .venv and install deps via uv"
	@echo "  make test              Run all tests"
	@echo "  make test-unit         Run unit tests"
	@echo "  make test-integration  Run integration tests"
	@echo "  make lint              Run ruff checks"
	@echo "  make typecheck         Run mypy"
	@echo "  make run-api           Run local FastAPI dev server"
	@echo "  make ingest-once       Run one BLS ingestion pass"
	@echo "  make ingest-indeed-once Run one Indeed ingestion pass"
	@echo "  make ingest-fred-once  Run one FRED ingestion pass"

setup:
	uv venv
	uv sync --extra dev

test:
	uv run pytest

test-unit:
	uv run pytest tests/unit

test-integration:
	uv run pytest -m integration

lint:
	uv run ruff check .

typecheck:
	uv run mypy

run-api:
	uv run uvicorn econ_explain.api:app --reload --host 127.0.0.1 --port 8000

ingest-once:
	uv run python -m econ_explain.ingestion.run_bls_once

ingest-indeed-once:
	uv run python -m econ_explain.ingestion.run_indeed_once

ingest-fred-once:
	uv run python -m econ_explain.ingestion.run_fred_once
