"""Connector contracts for external economic data sources."""

from __future__ import annotations

from typing import Protocol

from econ_explain.ingestion.models import NormalizedBatch, SourceMetadata


class Connector(Protocol):
    """Source connector contract used by ingestion pipelines."""

    def fetch(self) -> tuple[object, SourceMetadata]:
        """Retrieve raw source payload plus source metadata."""

    def normalize(self, raw_payload: object, metadata: SourceMetadata) -> NormalizedBatch:
        """Map raw source payload to canonical observations."""

    def validate(self, batch: NormalizedBatch) -> None:
        """Raise ValueError when normalized data violates connector contracts."""
