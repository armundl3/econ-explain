from __future__ import annotations

import json
from pathlib import Path

import pytest

from econ_explain.ingestion.connectors.indeed import IndeedConnector


def test_indeed_response_contract_accepts_required_shape() -> None:
    payload = json.loads(
        Path("tests/fixtures/indeed_sample_response.json").read_text(encoding="utf-8")
    )

    IndeedConnector._validate_response_shape(payload)


def test_indeed_response_contract_rejects_non_ok_status() -> None:
    payload = {
        "status": "error",
        "series": [],
    }

    with pytest.raises(ValueError, match="status not successful"):
        IndeedConnector._validate_response_shape(payload)


def test_indeed_response_contract_rejects_missing_series() -> None:
    payload = {
        "status": "ok",
    }

    with pytest.raises(ValueError, match="missing series"):
        IndeedConnector._validate_response_shape(payload)
