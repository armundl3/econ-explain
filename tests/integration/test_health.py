import pytest

from econ_explain.api import health


@pytest.mark.integration
def test_health_endpoint_function_contract() -> None:
    assert health() == {"status": "ok"}
