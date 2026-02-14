"""Canonical ingestion models shared across data-source connectors."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime


@dataclass(frozen=True)
class SourceMetadata:
    """Metadata about the origin of fetched records."""

    source_name: str
    source_url: str
    fetched_at: datetime


@dataclass(frozen=True)
class Observation:
    """Canonical time-series observation row."""

    indicator_code: str
    period_start: date
    period_end: date
    value: float
    source_timestamp: datetime
    source_name: str


@dataclass(frozen=True)
class NormalizedBatch:
    """Normalized observations and their source metadata."""

    metadata: SourceMetadata
    observations: list[Observation]
