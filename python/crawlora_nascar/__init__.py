"""Typed NASCAR client for the Crawlora hosted API."""

from .platform import NASCARClient, AsyncNASCARClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = NASCARClient
AsyncClient = AsyncNASCARClient
__version__ = '0.1.0'
DISPLAY_NAME = 'NASCAR'
PLATFORM = 'nascar'
CONTRACT_REVISION = 'sha256:48caf3cf2be3378a752f3cc30b3f135815b844ed2c85451947e033dbfd3fe7cd'

__all__ = [
    "NASCARClient", "AsyncNASCARClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
