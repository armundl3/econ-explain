"""Bureau of Labor Statistics connector implementation."""

from __future__ import annotations

import calendar
from collections.abc import Callable
from dataclasses import dataclass
from datetime import UTC, date, datetime
from typing import Any

import httpx

from econ_explain.ingestion.models import NormalizedBatch, Observation, SourceMetadata

BLS_TIMESERIES_URL = "https://api.bls.gov/publicAPI/v2/timeseries/data/"


@dataclass(frozen=True)
class BLSConnectorConfig:
    """Configuration for BLS timeseries calls."""

    series_ids: tuple[str, ...]
    start_year: int
    end_year: int
    registration_key: str | None = None
    timeout_seconds: float = 20.0


class BLSConnector:
    """Fetch and normalize BLS time-series records for configured series IDs."""

    def __init__(
        self,
        config: BLSConnectorConfig,
        client: httpx.Client | None = None,
        now_fn: Callable[[], datetime] | None = None,
    ) -> None:
        self._config = config
        self._client = client
        self._now_fn = now_fn or (lambda: datetime.now(UTC))

    def fetch(self) -> tuple[dict[str, Any], SourceMetadata]:
        payload: dict[str, Any] = {
            "seriesid": list(self._config.series_ids),
            "startyear": str(self._config.start_year),
            "endyear": str(self._config.end_year),
        }
        if self._config.registration_key:
            payload["registrationKey"] = self._config.registration_key

        if self._client is None:
            with httpx.Client(timeout=self._config.timeout_seconds) as client:
                response = client.post(BLS_TIMESERIES_URL, json=payload)
        else:
            response = self._client.post(BLS_TIMESERIES_URL, json=payload)

        response.raise_for_status()
        body = response.json()
        if not isinstance(body, dict):
            raise ValueError("Unexpected BLS response type")
        self._validate_response_shape(body)

        metadata = SourceMetadata(
            source_name="BLS",
            source_url=BLS_TIMESERIES_URL,
            fetched_at=self._now_fn(),
        )
        return body, metadata

    def normalize(self, raw_payload: object, metadata: SourceMetadata) -> NormalizedBatch:
        if not isinstance(raw_payload, dict):
            raise ValueError("BLS payload must be an object")

        results = raw_payload.get("Results")
        if not isinstance(results, dict):
            raise ValueError("BLS payload missing Results")

        series = results.get("series")
        if not isinstance(series, list):
            raise ValueError("BLS payload missing series list")

        observations: list[Observation] = []
        for series_item in series:
            if not isinstance(series_item, dict):
                raise ValueError("BLS series item must be an object")
            series_id_obj = series_item.get("seriesID")
            if not isinstance(series_id_obj, str):
                raise ValueError("BLS series item missing seriesID")
            data_points = series_item.get("data")
            if not isinstance(data_points, list):
                raise ValueError("BLS series item missing data array")

            for row in data_points:
                if not isinstance(row, dict):
                    raise ValueError("BLS data row must be an object")
                period = row.get("period")
                year = row.get("year")
                value = row.get("value")

                if not isinstance(period, str) or not period.startswith("M"):
                    continue
                if period == "M13":
                    continue
                if not isinstance(year, str):
                    raise ValueError("BLS data row year must be string")
                if not isinstance(value, str):
                    raise ValueError("BLS data row value must be string")

                month = int(period[1:])
                year_i = int(year)
                value_f = float(value)

                period_start = date(year_i, month, 1)
                period_end = date(year_i, month, calendar.monthrange(year_i, month)[1])

                observations.append(
                    Observation(
                        indicator_code=series_id_obj,
                        period_start=period_start,
                        period_end=period_end,
                        value=value_f,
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
        if status != "REQUEST_SUCCEEDED":
            raise ValueError(f"BLS API status not successful: {status}")
        results = body.get("Results")
        if not isinstance(results, dict):
            raise ValueError("BLS response missing Results object")
        series = results.get("series")
        if not isinstance(series, list):
            raise ValueError("BLS response missing Results.series array")
