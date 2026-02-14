from __future__ import annotations

import json
from datetime import UTC, datetime
from pathlib import Path
from typing import cast

import pytest

from econ_explain.ingestion.connectors.bls import BLSConnector, BLSConnectorConfig
from econ_explain.ingestion.models import SourceMetadata


@pytest.fixture
def sample_payload() -> dict[str, object]:
    fixture_path = Path("tests/fixtures/bls_sample_response.json")
    payload = json.loads(fixture_path.read_text(encoding="utf-8"))
    return cast(dict[str, object], payload)


def test_normalize_skips_annual_rows_and_sorts_months(sample_payload: dict[str, object]) -> None:
    connector = BLSConnector(
        BLSConnectorConfig(series_ids=("LNS14000000",), start_year=2025, end_year=2025)
    )
    metadata = SourceMetadata(
        source_name="BLS",
        source_url="https://api.bls.gov/publicAPI/v2/timeseries/data/",
        fetched_at=datetime(2026, 2, 14, tzinfo=UTC),
    )

    batch = connector.normalize(sample_payload, metadata)
    connector.validate(batch)

    assert len(batch.observations) == 2
    assert batch.observations[0].period_start.isoformat() == "2025-11-01"
    assert batch.observations[1].period_start.isoformat() == "2025-12-01"
    assert batch.observations[1].value == 4.1


def test_validate_raises_on_duplicate_rows(sample_payload: dict[str, object]) -> None:
    connector = BLSConnector(
        BLSConnectorConfig(series_ids=("LNS14000000",), start_year=2025, end_year=2025)
    )
    metadata = SourceMetadata(
        source_name="BLS",
        source_url="https://api.bls.gov/publicAPI/v2/timeseries/data/",
        fetched_at=datetime(2026, 2, 14, tzinfo=UTC),
    )
    batch = connector.normalize(sample_payload, metadata)

    # force a duplicate observation to assert validation behavior
    duplicated = batch.observations[0]
    batch.observations.append(duplicated)

    with pytest.raises(ValueError, match="Duplicate"):
        connector.validate(batch)
