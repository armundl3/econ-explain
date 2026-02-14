"""Core domain helpers for the Economy Copilot MVP."""

from dataclasses import dataclass


@dataclass(frozen=True)
class IndicatorSnapshot:
    """Single point-in-time value for an indicator."""

    indicator_code: str
    value: float
    as_of_date: str
    source: str


def summarize_point_in_time(snapshot: IndicatorSnapshot) -> str:
    """Return a compact sentence suitable for chat output scaffolding."""
    return (
        f"{snapshot.indicator_code} is {snapshot.value:.2f} "
        f"as of {snapshot.as_of_date} (source: {snapshot.source})."
    )
