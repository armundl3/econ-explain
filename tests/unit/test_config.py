from __future__ import annotations

from econ_explain.config import Settings


def test_settings_parse_bls_series_ids() -> None:
    settings = Settings(bls_series_ids="LNS14000000, CES0000000001,  ")

    assert settings.parsed_bls_series_ids() == ("LNS14000000", "CES0000000001")


def test_settings_parse_indeed_series_ids() -> None:
    settings = Settings(indeed_series_ids="us_job_postings,us_software_jobs")

    assert settings.parsed_indeed_series_ids() == ("us_job_postings", "us_software_jobs")


def test_settings_parse_fred_series_ids() -> None:
    settings = Settings(fred_series_ids="UNRATE,CPIAUCSL")

    assert settings.parsed_fred_series_ids() == ("UNRATE", "CPIAUCSL")
