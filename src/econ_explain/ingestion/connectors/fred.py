"""FRED connector implementation."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from datetime import UTC, date, datetime
from typing import Any

import httpx

from econ_explain.ingestion.models import NormalizedBatch, Observation, SourceMetadata


@dataclass(frozen=True)
class FREDConnectorConfig:
    """Configuration for FRED observations calls."""

    base_url: str
    series_ids: tuple[str, ...]
    start_date: date
    end_date: date
    api_key: str | None = None
    timeout_seconds: float = 20.0


class FREDConnector:
    """Fetch and normalize FRED observation data."""

    def __init__(
        self,
        config: FREDConnectorConfig,
        client: httpx.Client | None = None,
        now_fn: Callable[[], datetime] | None = None,
    ) -> None:
        self._config = config
        self._client = client
        self._now_fn = now_fn or (lambda: datetime.now(UTC))

    def fetch(self) -> tuple[dict[str, Any], SourceMetadata]:
        endpoint = f"{self._config.base_url.rstrip('/')}/series/observations"
        payload: dict[str, Any] = {"series": {}}

        for series_id in self._config.series_ids:
            params: dict[str, str] = {
                "series_id": series_id,
                "observation_start": self._config.start_date.isoformat(),
                "observation_end": self._config.end_date.isoformat(),
                "file_type": "json",
            }
            if self._config.api_key:
                params["api_key"] = self._config.api_key

            if self._client is None:
                with httpx.Client(timeout=self._config.timeout_seconds) as client:
                    response = client.get(endpoint, params=params)
            else:
                response = self._client.get(endpoint, params=params)

            response.raise_for_status()
            body = response.json()
            if not isinstance(body, dict):
                raise ValueError("Unexpected FRED response type")
            self._validate_response_shape(body)
            payload["series"][series_id] = body

        metadata = SourceMetadata(
            source_name="FRED",
            source_url=endpoint,
            fetched_at=self._now_fn(),
        )
        return payload, metadata

    def normalize(self, raw_payload: object, metadata: SourceMetadata) -> NormalizedBatch:
        if not isinstance(raw_payload, dict):
            raise ValueError("FRED payload must be an object")

        series_obj = raw_payload.get("series")
        if not isinstance(series_obj, dict):
            raise ValueError("FRED payload missing series object")

        observations: list[Observation] = []
        for series_id, series_payload in series_obj.items():
            if not isinstance(series_id, str):
                raise ValueError("FRED series key must be a string")
            if not isinstance(series_payload, dict):
                raise ValueError("FRED series payload must be an object")

            rows = series_payload.get("observations")
            if not isinstance(rows, list):
                raise ValueError("FRED series payload missing observations")

            for row in rows:
                if not isinstance(row, dict):
                    raise ValueError("FRED observation row must be an object")
                date_raw = row.get("date")
                value_raw = row.get("value")
                if not isinstance(date_raw, str) or not isinstance(value_raw, str):
                    raise ValueError("FRED observation requires string date and value")
                if value_raw == ".":
                    continue

                period = date.fromisoformat(date_raw)
                observations.append(
                    Observation(
                        indicator_code=series_id,
                        period_start=period,
                        period_end=period,
                        value=float(value_raw),
                        source_timestamp=metadata.fetched_at,
                        source_name=metadata.source_name,
                    )
                )

        observations.sort(key=lambda ob: (ob.indicator_code, ob.period_start))
        return NormalizedBatch(metadata=metadata, observations=observations)

    def validate(self, batch: NormalizedBatch) -> None:
        seen: set[tuple[str, date]] = set()
        for observation in batch.observations:
            if observation.period_end < observation.period_start:
                raise ValueError("Observation period_end before period_start")
            key = (observation.indicator_code, observation.period_start)
            if key in seen:
                raise ValueError("Duplicate indicator/date observation")
            seen.add(key)

    @staticmethod
    def _validate_response_shape(body: dict[str, Any]) -> None:
        rows = body.get("observations")
        if not isinstance(rows, list):
            raise ValueError("FRED response missing observations array")
