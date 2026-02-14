from __future__ import annotations

import json
from pathlib import Path

import pytest

from econ_explain.ingestion.connectors.fred import FREDConnector


def test_fred_response_contract_accepts_required_shape() -> None:
    payload = json.loads(
        Path("tests/fixtures/fred_sample_response_unrate.json").read_text(encoding="utf-8")
    )

    FREDConnector._validate_response_shape(payload)


def test_fred_response_contract_rejects_missing_observations() -> None:
    payload = {
        "count": 0,
    }

    with pytest.raises(ValueError, match="missing observations"):
        FREDConnector._validate_response_shape(payload)
