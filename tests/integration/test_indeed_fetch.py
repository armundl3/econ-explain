from __future__ import annotations

from datetime import UTC, date, datetime
from pathlib import Path

import httpx
import pytest

from econ_explain.ingestion.connectors.indeed import IndeedConnector, IndeedConnectorConfig


@pytest.mark.integration
def test_indeed_fetch_with_mock_transport() -> None:
    fixture_text = Path("tests/fixtures/indeed_sample_response.json").read_text(encoding="utf-8")
    fixture_bytes = fixture_text.encode("utf-8")

    def handler(request: httpx.Request) -> httpx.Response:
        assert str(request.url).startswith("https://api.hiringlab.org/v1/series")
        assert request.url.params.get("series_ids") == "us_job_postings"
        return httpx.Response(
            status_code=200,
            content=fixture_bytes,
            headers={"content-type": "application/json"},
        )

    transport = httpx.MockTransport(handler)
    with httpx.Client(transport=transport) as client:
        connector = IndeedConnector(
            IndeedConnectorConfig(
                base_url="https://api.hiringlab.org/v1",
                series_endpoint="/series",
                series_ids=("us_job_postings",),
                start_date=date(2024, 1, 1),
                end_date=date(2026, 12, 31),
            ),
            client=client,
            now_fn=lambda: datetime(2026, 2, 14, tzinfo=UTC),
        )
        raw, metadata = connector.fetch()

    assert raw["status"] == "ok"
    assert metadata.source_name == "Indeed"
    assert metadata.fetched_at == datetime(2026, 2, 14, tzinfo=UTC)
