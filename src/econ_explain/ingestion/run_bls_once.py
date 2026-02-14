"""Run one BLS ingestion pass for local smoke testing."""

from __future__ import annotations

from econ_explain.config import get_settings
from econ_explain.ingestion.connectors.bls import BLSConnector, BLSConnectorConfig


def main() -> None:
    settings = get_settings()
    connector = BLSConnector(
        BLSConnectorConfig(
            series_ids=settings.parsed_bls_series_ids(),
            start_year=settings.bls_start_year,
            end_year=settings.bls_end_year,
            registration_key=settings.bls_api_key,
        )
    )

    raw, metadata = connector.fetch()
    batch = connector.normalize(raw, metadata)
    connector.validate(batch)

    print(
        "BLS ingestion OK:",
        {
            "source": metadata.source_name,
            "fetched_at": metadata.fetched_at.isoformat(),
            "observations": len(batch.observations),
        },
    )


if __name__ == "__main__":
    main()
