"""Run one Indeed ingestion pass for local smoke testing."""

from __future__ import annotations

from datetime import date

from econ_explain.config import get_settings
from econ_explain.ingestion.connectors.indeed import IndeedConnector, IndeedConnectorConfig


def main() -> None:
    settings = get_settings()
    connector = IndeedConnector(
        IndeedConnectorConfig(
            base_url=settings.indeed_base_url,
            series_endpoint=settings.indeed_series_endpoint,
            series_ids=settings.parsed_indeed_series_ids(),
            start_date=date.fromisoformat(settings.indeed_start_date),
            end_date=date.fromisoformat(settings.indeed_end_date),
            api_key=settings.indeed_api_key,
        )
    )

    raw, metadata = connector.fetch()
    batch = connector.normalize(raw, metadata)
    connector.validate(batch)

    print(
        "Indeed ingestion OK:",
        {
            "source": metadata.source_name,
            "fetched_at": metadata.fetched_at.isoformat(),
            "observations": len(batch.observations),
        },
    )


if __name__ == "__main__":
    main()
