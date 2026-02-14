"""Source-specific ingestion connectors."""

from econ_explain.ingestion.connectors.bls import BLSConnector, BLSConnectorConfig
from econ_explain.ingestion.connectors.fred import FREDConnector, FREDConnectorConfig
from econ_explain.ingestion.connectors.indeed import IndeedConnector, IndeedConnectorConfig

__all__ = [
    "BLSConnector",
    "BLSConnectorConfig",
    "IndeedConnector",
    "IndeedConnectorConfig",
    "FREDConnector",
    "FREDConnectorConfig",
]
