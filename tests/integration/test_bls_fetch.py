from __future__ import annotations

import json
from datetime import UTC, datetime
from pathlib import Path

import httpx
import pytest

from econ_explain.ingestion.connectors.bls import (
    BLS_TIMESERIES_URL,
    BLSConnector,
    BLSConnectorConfig,
)


@pytest.mark.integration
def test_bls_fetch_with_mock_transport() -> None:
    fixture_text = Path("tests/fixtures/bls_sample_response.json").read_text(encoding="utf-8")
    fixture_bytes = fixture_text.encode("utf-8")

    def handler(request: httpx.Request) -> httpx.Response:
        assert str(request.url) == BLS_TIMESERIES_URL
        body = json.loads(request.content.decode("utf-8"))
        assert body["seriesid"] == ["LNS14000000"]
        return httpx.Response(
            status_code=200,
            content=fixture_bytes,
            headers={"content-type": "application/json"},
        )

    transport = httpx.MockTransport(handler)
    with httpx.Client(transport=transport) as client:
        connector = BLSConnector(
            BLSConnectorConfig(series_ids=("LNS14000000",), start_year=2025, end_year=2025),
            client=client,
            now_fn=lambda: datetime(2026, 2, 14, tzinfo=UTC),
        )
        raw, metadata = connector.fetch()

    assert raw["status"] == "REQUEST_SUCCEEDED"
    assert metadata.source_name == "BLS"
    assert metadata.fetched_at == datetime(2026, 2, 14, tzinfo=UTC)
