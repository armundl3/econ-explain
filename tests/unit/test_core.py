from econ_explain.core import IndicatorSnapshot, summarize_point_in_time


def test_summarize_point_in_time_formats_output() -> None:
    snapshot = IndicatorSnapshot(
        indicator_code="UNRATE",
        value=4.1,
        as_of_date="2026-01-31",
        source="BLS",
    )

    result = summarize_point_in_time(snapshot)

    assert "UNRATE" in result
    assert "4.10" in result
    assert "2026-01-31" in result
    assert "BLS" in result
