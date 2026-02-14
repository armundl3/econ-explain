"""Application settings loaded from environment and .env."""

from __future__ import annotations

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Typed runtime settings for local and deployed environments."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_env: str = "local"

    bls_api_key: str | None = None
    bls_series_ids: str = "LNS14000000"
    bls_start_year: int = 2024
    bls_end_year: int = 2026

    indeed_api_key: str | None = None
    indeed_base_url: str = "https://api.hiringlab.org/v1"
    indeed_series_endpoint: str = "/series"
    indeed_series_ids: str = "us_job_postings"
    indeed_start_date: str = "2024-01-01"
    indeed_end_date: str = "2026-12-31"

    fred_api_key: str | None = None
    fred_base_url: str = "https://api.stlouisfed.org/fred"
    fred_series_ids: str = "UNRATE"
    fred_start_date: str = "2024-01-01"
    fred_end_date: str = "2026-12-31"

    @staticmethod
    def _parse_csv(csv_value: str, error_message: str) -> tuple[str, ...]:
        parts = tuple(part.strip() for part in csv_value.split(",") if part.strip())
        if not parts:
            raise ValueError(error_message)
        return parts

    def parsed_bls_series_ids(self) -> tuple[str, ...]:
        """Return normalized, non-empty BLS series IDs."""
        return self._parse_csv(
            self.bls_series_ids,
            "BLS_SERIES_IDS must contain at least one series id",
        )

    def parsed_indeed_series_ids(self) -> tuple[str, ...]:
        """Return normalized, non-empty Indeed series IDs."""
        return self._parse_csv(
            self.indeed_series_ids,
            "INDEED_SERIES_IDS must contain at least one series id",
        )

    def parsed_fred_series_ids(self) -> tuple[str, ...]:
        """Return normalized, non-empty FRED series IDs."""
        return self._parse_csv(
            self.fred_series_ids,
            "FRED_SERIES_IDS must contain at least one series id",
        )


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Cached settings singleton used by application modules."""
    return Settings()
