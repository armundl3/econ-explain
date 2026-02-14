"""Indeed Hiring Lab connector implementation."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from datetime import UTC, date, datetime
from typing import Any

import httpx

from econ_explain.ingestion.models import NormalizedBatch, Observation, SourceMetadata


@dataclass(frozen=True)
class IndeedConnectorConfig:
    """Configuration for Indeed Hiring Lab API calls."""

    base_url: str
    series_endpoint: str
    series_ids: tuple[str, ...]
    start_date: date
    end_date: date
    api_key: str | None = None
    timeout_seconds: float = 20.0


class IndeedConnector:
    """Fetch and normalize Indeed Hiring Lab time-series data."""

    def __init__(
        self,
        config: IndeedConnectorConfig,
        client: httpx.Client | None = None,
        now_fn: Callable[[], datetime] | None = None,
    ) -> None:
        self._config = config
        self._client = client
        self._now_fn = now_fn or (lambda: datetime.now(UTC))

    def fetch(self) -> tuple[dict[str, Any], SourceMetadata]:
        url = f"{self._config.base_url.rstrip('/')}/{self._config.series_endpoint.lstrip('/')}"
        params: dict[str, str] = {
            "series_ids": ",".join(self._config.series_ids),
            "start_date": self._config.start_date.isoformat(),
            "end_date": self._config.end_date.isoformat(),
        }
        headers: dict[str, str] = {}
        if self._config.api_key:
            headers["Authorization"] = f"Bearer {self._config.api_key}"

        if self._client is None:
            with httpx.Client(timeout=self._config.timeout_seconds) as client:
                response = client.get(url, params=params, headers=headers)
        else:
            response = self._client.get(url, params=params, headers=headers)

        response.raise_for_status()
        body = response.json()
        if not isinstance(body, dict):
            raise ValueError("Unexpected Indeed response type")
        self._validate_response_shape(body)

        metadata = SourceMetadata(
            source_name="Indeed",
            source_url=url,
            fetched_at=self._now_fn(),
        )
        return body, metadata

    def normalize(self, raw_payload: object, metadata: SourceMetadata) -> NormalizedBatch:
        if not isinstance(raw_payload, dict):
            raise ValueError("Indeed payload must be an object")

        series = raw_payload.get("series")
        if not isinstance(series, list):
            raise ValueError("Indeed payload missing series")

        observations: list[Observation] = []
        for series_item in series:
            if not isinstance(series_item, dict):
                raise ValueError("Indeed series item must be an object")
            series_id = series_item.get("series_id")
            data_points = series_item.get("data")
            if not isinstance(series_id, str):
                raise ValueError("Indeed series item missing series_id")
            if not isinstance(data_points, list):
                raise ValueError("Indeed series item missing data")

            for row in data_points:
                if not isinstance(row, dict):
                    raise ValueError("Indeed data row must be an object")
                date_raw = row.get("date")
                value_raw = row.get("value")
                if not isinstance(date_raw, str):
                    raise ValueError("Indeed data row date must be string")
                if not isinstance(value_raw, int | float | str):
                    raise ValueError("Indeed data row value must be numeric or numeric string")

                period = date.fromisoformat(date_raw)
                value = float(value_raw)

                observations.append(
                    Observation(
                        indicator_code=f"INDEED:{series_id}",
                        period_start=period,
                        period_end=period,
                        value=value,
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
        status = body.get("status")
        if status != "ok":
            raise ValueError(f"Indeed API status not successful: {status}")
        series = body.get("series")
        if not isinstance(series, list):
            raise ValueError("Indeed response missing series array")
