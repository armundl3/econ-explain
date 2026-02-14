from __future__ import annotations

import json
from datetime import UTC, date, datetime
from pathlib import Path
from typing import cast

import pytest

from econ_explain.ingestion.connectors.indeed import IndeedConnector, IndeedConnectorConfig
from econ_explain.ingestion.models import SourceMetadata


@pytest.fixture
def sample_payload() -> dict[str, object]:
    fixture_path = Path("tests/fixtures/indeed_sample_response.json")
    payload = json.loads(fixture_path.read_text(encoding="utf-8"))
    return cast(dict[str, object], payload)


def test_indeed_normalize_maps_rows(sample_payload: dict[str, object]) -> None:
    connector = IndeedConnector(
        IndeedConnectorConfig(
            base_url="https://api.hiringlab.org/v1",
            series_endpoint="/series",
            series_ids=("us_job_postings",),
            start_date=date(2024, 1, 1),
            end_date=date(2026, 12, 31),
        )
    )
    metadata = SourceMetadata(
        source_name="Indeed",
        source_url="https://api.hiringlab.org/v1/series",
        fetched_at=datetime(2026, 2, 14, tzinfo=UTC),
    )

    batch = connector.normalize(sample_payload, metadata)
    connector.validate(batch)

    assert len(batch.observations) == 2
    assert batch.observations[0].indicator_code == "INDEED:us_job_postings"
    assert batch.observations[0].period_start.isoformat() == "2026-01-31"
    assert batch.observations[1].value == 96.9


def test_indeed_validate_raises_on_duplicate_rows(sample_payload: dict[str, object]) -> None:
    connector = IndeedConnector(
        IndeedConnectorConfig(
            base_url="https://api.hiringlab.org/v1",
            series_endpoint="/series",
            series_ids=("us_job_postings",),
            start_date=date(2024, 1, 1),
            end_date=date(2026, 12, 31),
        )
    )
    metadata = SourceMetadata(
        source_name="Indeed",
        source_url="https://api.hiringlab.org/v1/series",
        fetched_at=datetime(2026, 2, 14, tzinfo=UTC),
    )
    batch = connector.normalize(sample_payload, metadata)

    batch.observations.append(batch.observations[0])

    with pytest.raises(ValueError, match="Duplicate"):
        connector.validate(batch)
