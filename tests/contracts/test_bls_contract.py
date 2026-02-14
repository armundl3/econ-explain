from __future__ import annotations

import json
from pathlib import Path

import pytest

from econ_explain.ingestion.connectors.bls import BLSConnector


def test_bls_response_contract_accepts_required_shape() -> None:
    payload = json.loads(
        Path("tests/fixtures/bls_sample_response.json").read_text(encoding="utf-8")
    )

    BLSConnector._validate_response_shape(payload)


def test_bls_response_contract_rejects_non_success_status() -> None:
    payload = {
        "status": "REQUEST_FAILED",
        "Results": {"series": []},
    }

    with pytest.raises(ValueError, match="status not successful"):
        BLSConnector._validate_response_shape(payload)


def test_bls_response_contract_rejects_missing_series() -> None:
    payload = {
        "status": "REQUEST_SUCCEEDED",
        "Results": {},
    }

    with pytest.raises(ValueError, match="Results.series"):
        BLSConnector._validate_response_shape(payload)
