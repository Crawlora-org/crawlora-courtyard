"""Typed Courtyard client for the Crawlora hosted API."""

from .platform import CourtyardClient, AsyncCourtyardClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = CourtyardClient
AsyncClient = AsyncCourtyardClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Courtyard'
PLATFORM = 'courtyard'
CONTRACT_REVISION = 'sha256:f303049fc588d93af0963a7ae64fece94be5548dcb294914dd8cfa6aedbe9e4b'

__all__ = [
    "CourtyardClient", "AsyncCourtyardClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
