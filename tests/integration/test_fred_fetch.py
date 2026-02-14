from __future__ import annotations

from datetime import UTC, date, datetime
from pathlib import Path

import httpx
import pytest

from econ_explain.ingestion.connectors.fred import FREDConnector, FREDConnectorConfig


@pytest.mark.integration
def test_fred_fetch_with_mock_transport() -> None:
    fixture_text = Path("tests/fixtures/fred_sample_response_unrate.json").read_text(
        encoding="utf-8"
    )
    fixture_bytes = fixture_text.encode("utf-8")

    def handler(request: httpx.Request) -> httpx.Response:
        assert str(request.url).startswith("https://api.stlouisfed.org/fred/series/observations")
        assert request.url.params.get("series_id") == "UNRATE"
        return httpx.Response(
            status_code=200,
            content=fixture_bytes,
            headers={"content-type": "application/json"},
        )

    transport = httpx.MockTransport(handler)
    with httpx.Client(transport=transport) as client:
        connector = FREDConnector(
            FREDConnectorConfig(
                base_url="https://api.stlouisfed.org/fred",
                series_ids=("UNRATE",),
                start_date=date(2024, 1, 1),
                end_date=date(2026, 12, 31),
            ),
            client=client,
            now_fn=lambda: datetime(2026, 2, 14, tzinfo=UTC),
        )
        raw, metadata = connector.fetch()

    assert "UNRATE" in raw["series"]
    assert metadata.source_name == "FRED"
    assert metadata.fetched_at == datetime(2026, 2, 14, tzinfo=UTC)
