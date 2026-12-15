"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class CourtyardClient(CrawloraClient):
    """Synchronous Courtyard API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-courtyard-python/0.1.0')
        super().__init__(*args, **kwargs)

    def asset(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('courtyard-asset', params, response_type=response_type, timeout=timeout, headers=headers)

    def asset_estimate(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('courtyard-asset-estimate', params, response_type=response_type, timeout=timeout, headers=headers)

    def asset_transactions(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('courtyard-asset-transactions', params, response_type=response_type, timeout=timeout, headers=headers)

    def ownership(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('courtyard-ownership', params, response_type=response_type, timeout=timeout, headers=headers)

    def collection_attributes(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('courtyard-collection-attributes', params, response_type=response_type, timeout=timeout, headers=headers)

    def events(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('courtyard-events', params, response_type=response_type, timeout=timeout, headers=headers)

    def event(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('courtyard-event', params, response_type=response_type, timeout=timeout, headers=headers)

    def leaderboard(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('courtyard-leaderboard', params, response_type=response_type, timeout=timeout, headers=headers)

    def market(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('courtyard-market', params, response_type=response_type, timeout=timeout, headers=headers)

    def activity(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('courtyard-activity', params, response_type=response_type, timeout=timeout, headers=headers)

    def market_facet_values(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('courtyard-market-facet-values', params, response_type=response_type, timeout=timeout, headers=headers)

    def recently_listed(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('courtyard-recently-listed', params, response_type=response_type, timeout=timeout, headers=headers)

    def market_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('courtyard-market-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def transaction(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('courtyard-transaction', params, response_type=response_type, timeout=timeout, headers=headers)

    def packs(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('courtyard-packs', params, response_type=response_type, timeout=timeout, headers=headers)

    def pack_catalog(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('courtyard-pack-catalog', params, response_type=response_type, timeout=timeout, headers=headers)

    def pack(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('courtyard-pack', params, response_type=response_type, timeout=timeout, headers=headers)

    def pack_pulls(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('courtyard-pack-pulls', params, response_type=response_type, timeout=timeout, headers=headers)

    def pack_stock(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('courtyard-pack-stock', params, response_type=response_type, timeout=timeout, headers=headers)

    def price_guide(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('courtyard-price-guide', params, response_type=response_type, timeout=timeout, headers=headers)

    def price_card(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('courtyard-price-card', params, response_type=response_type, timeout=timeout, headers=headers)

    def price_categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('courtyard-price-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    def price_category(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('courtyard-price-category', params, response_type=response_type, timeout=timeout, headers=headers)

    def price_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('courtyard-price-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def price_set(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('courtyard-price-set', params, response_type=response_type, timeout=timeout, headers=headers)

    def price_sets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('courtyard-price-sets', params, response_type=response_type, timeout=timeout, headers=headers)

    def recent_pulls(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('courtyard-recent-pulls', params, response_type=response_type, timeout=timeout, headers=headers)

    def user(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('courtyard-user', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncCourtyardClient(AsyncCrawloraClient):
    """Asynchronous Courtyard API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-courtyard-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def asset(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('courtyard-asset', params, response_type=response_type, timeout=timeout, headers=headers)

    async def asset_estimate(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('courtyard-asset-estimate', params, response_type=response_type, timeout=timeout, headers=headers)

    async def asset_transactions(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('courtyard-asset-transactions', params, response_type=response_type, timeout=timeout, headers=headers)

    async def ownership(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('courtyard-ownership', params, response_type=response_type, timeout=timeout, headers=headers)

    async def collection_attributes(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('courtyard-collection-attributes', params, response_type=response_type, timeout=timeout, headers=headers)

    async def events(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('courtyard-events', params, response_type=response_type, timeout=timeout, headers=headers)

    async def event(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('courtyard-event', params, response_type=response_type, timeout=timeout, headers=headers)

    async def leaderboard(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('courtyard-leaderboard', params, response_type=response_type, timeout=timeout, headers=headers)

    async def market(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('courtyard-market', params, response_type=response_type, timeout=timeout, headers=headers)

    async def activity(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('courtyard-activity', params, response_type=response_type, timeout=timeout, headers=headers)

    async def market_facet_values(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('courtyard-market-facet-values', params, response_type=response_type, timeout=timeout, headers=headers)

    async def recently_listed(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('courtyard-recently-listed', params, response_type=response_type, timeout=timeout, headers=headers)

    async def market_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('courtyard-market-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def transaction(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('courtyard-transaction', params, response_type=response_type, timeout=timeout, headers=headers)

    async def packs(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('courtyard-packs', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pack_catalog(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('courtyard-pack-catalog', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pack(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('courtyard-pack', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pack_pulls(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('courtyard-pack-pulls', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pack_stock(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('courtyard-pack-stock', params, response_type=response_type, timeout=timeout, headers=headers)

    async def price_guide(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('courtyard-price-guide', params, response_type=response_type, timeout=timeout, headers=headers)

    async def price_card(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('courtyard-price-card', params, response_type=response_type, timeout=timeout, headers=headers)

    async def price_categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('courtyard-price-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    async def price_category(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('courtyard-price-category', params, response_type=response_type, timeout=timeout, headers=headers)

    async def price_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('courtyard-price-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def price_set(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('courtyard-price-set', params, response_type=response_type, timeout=timeout, headers=headers)

    async def price_sets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('courtyard-price-sets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def recent_pulls(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('courtyard-recent-pulls', params, response_type=response_type, timeout=timeout, headers=headers)

    async def user(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('courtyard-user', params, response_type=response_type, timeout=timeout, headers=headers)
