"""Run one FRED ingestion pass for local smoke testing."""

from __future__ import annotations

from datetime import date

from econ_explain.config import get_settings
from econ_explain.ingestion.connectors.fred import FREDConnector, FREDConnectorConfig


def main() -> None:
    settings = get_settings()
    connector = FREDConnector(
        FREDConnectorConfig(
            base_url=settings.fred_base_url,
            series_ids=settings.parsed_fred_series_ids(),
            start_date=date.fromisoformat(settings.fred_start_date),
            end_date=date.fromisoformat(settings.fred_end_date),
            api_key=settings.fred_api_key,
        )
    )

    raw, metadata = connector.fetch()
    batch = connector.normalize(raw, metadata)
    connector.validate(batch)

    print(
        "FRED ingestion OK:",
        {
            "source": metadata.source_name,
            "fetched_at": metadata.fetched_at.isoformat(),
            "observations": len(batch.observations),
        },
    )


if __name__ == "__main__":
    main()
