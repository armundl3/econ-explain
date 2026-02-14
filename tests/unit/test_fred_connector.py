from __future__ import annotations

import json
from datetime import UTC, date, datetime
from pathlib import Path
from typing import cast

import pytest

from econ_explain.ingestion.connectors.fred import FREDConnector, FREDConnectorConfig
from econ_explain.ingestion.models import SourceMetadata


@pytest.fixture
def sample_payload() -> dict[str, object]:
    fixture_path = Path("tests/fixtures/fred_sample_response_unrate.json")
    single_series = json.loads(fixture_path.read_text(encoding="utf-8"))
    return cast(dict[str, object], {"series": {"UNRATE": single_series}})


def test_fred_normalize_maps_rows_and_skips_missing(sample_payload: dict[str, object]) -> None:
    connector = FREDConnector(
        FREDConnectorConfig(
            base_url="https://api.stlouisfed.org/fred",
            series_ids=("UNRATE",),
            start_date=date(2024, 1, 1),
            end_date=date(2026, 12, 31),
        )
    )
    metadata = SourceMetadata(
        source_name="FRED",
        source_url="https://api.stlouisfed.org/fred/series/observations",
        fetched_at=datetime(2026, 2, 14, tzinfo=UTC),
    )

    batch = connector.normalize(sample_payload, metadata)
    connector.validate(batch)

    assert len(batch.observations) == 2
    assert batch.observations[0].indicator_code == "UNRATE"
    assert batch.observations[0].value == 4.0
    assert batch.observations[1].period_start.isoformat() == "2025-12-01"


def test_fred_validate_raises_on_duplicate_rows(sample_payload: dict[str, object]) -> None:
    connector = FREDConnector(
        FREDConnectorConfig(
            base_url="https://api.stlouisfed.org/fred",
            series_ids=("UNRATE",),
            start_date=date(2024, 1, 1),
            end_date=date(2026, 12, 31),
        )
    )
    metadata = SourceMetadata(
        source_name="FRED",
        source_url="https://api.stlouisfed.org/fred/series/observations",
        fetched_at=datetime(2026, 2, 14, tzinfo=UTC),
    )
    batch = connector.normalize(sample_payload, metadata)

    batch.observations.append(batch.observations[0])

    with pytest.raises(ValueError, match="Duplicate"):
        connector.validate(batch)
