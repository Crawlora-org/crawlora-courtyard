# Crawlora Courtyard Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `28`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| courtyard | `courtyard.asset` | `courtyard-asset` | `GET /courtyard/asset` | `proof_of_integrity` (query String required)<br>`view` (query String enum{product, native}) | `ApiKeyAuth` | `CourtyardAssetResponse` |  |
| courtyard | `courtyard.asset_estimate` | `courtyard-asset-estimate` | `GET /courtyard/asset/estimate` | `proof_of_integrity` (query String required) | `ApiKeyAuth` | `CourtyardAssetEstimateResponse` |  |
| courtyard | `courtyard.asset_transactions` | `courtyard-asset-transactions` | `GET /courtyard/asset/transactions` | `proof_of_integrity` (query String required) | `ApiKeyAuth` | `CourtyardAssetTransactionsResponse` |  |
| courtyard | `courtyard.ownership` | `courtyard-ownership` | `GET /courtyard/assets/ownership` | `owner` (query String required)<br>`wallet_type` (query String enum{internal, external, both})<br>`offset` (query i64)<br>`limit` (query i64) | `ApiKeyAuth` | `CourtyardOwnershipResponse` |  |
| courtyard | `courtyard.collection_attributes` | `courtyard-collection-attributes` | `GET /courtyard/collections/attributes` | `collection` (query String required) | `ApiKeyAuth` | `CourtyardCollectionAttributesResponse` |  |
| courtyard | `courtyard.events` | `courtyard-events` | `GET /courtyard/events` | none | `ApiKeyAuth` | `CourtyardEventsResponse` |  |
| courtyard | `courtyard.event` | `courtyard-event` | `GET /courtyard/events/lookup` | `slug` (query String required) | `ApiKeyAuth` | `CourtyardEventResponse` |  |
| courtyard | `courtyard.leaderboard` | `courtyard-leaderboard` | `GET /courtyard/leaderboard` | `year` (query i64)<br>`month` (query i64)<br>`limit` (query i64) | `ApiKeyAuth` | `CourtyardLeaderboardResponse` |  |
| courtyard | `courtyard.market` | `courtyard-market` | `GET /courtyard/marketplace` | none | `ApiKeyAuth` | `CourtyardMarketResponse` |  |
| courtyard | `courtyard.activity` | `courtyard-activity` | `GET /courtyard/marketplace/activity` | `offset` (query i64)<br>`limit` (query i64)<br>`tx_type` (query String enum{sale, mint, transfer})<br>`user` (query String)<br>`exclude_user` (query String) | `ApiKeyAuth` | `CourtyardActivityResponse` |  |
| courtyard | `courtyard.market_facet_values` | `courtyard-market-facet-values` | `POST /courtyard/marketplace/facet-values` | `body` (body ModelCourtyardMarketFacetValueOptions required) | `ApiKeyAuth` | `CourtyardMarketFacetValuesResponse` |  |
| courtyard | `courtyard.recently_listed` | `courtyard-recently-listed` | `GET /courtyard/marketplace/recently-listed` | `limit` (query i64) | `ApiKeyAuth` | `CourtyardRecentlyListedResponse` |  |
| courtyard | `courtyard.market_search` | `courtyard-market-search` | `POST /courtyard/marketplace/search` | `body` (body ModelCourtyardMarketSearchOptions required) | `ApiKeyAuth` | `CourtyardMarketSearchResponse` |  |
| courtyard | `courtyard.transaction` | `courtyard-transaction` | `GET /courtyard/marketplace/transactions/lookup` | `tx_hash` (query String required) | `ApiKeyAuth` | `CourtyardTransactionResponse` |  |
| courtyard | `courtyard.packs` | `courtyard-packs` | `GET /courtyard/packs` | none | `ApiKeyAuth` | `CourtyardPacksResponse` |  |
| courtyard | `courtyard.pack_catalog` | `courtyard-pack-catalog` | `GET /courtyard/packs/catalog` | `sort` (query String enum{pulls24h})<br>`view` (query String enum{card}) | `ApiKeyAuth` | `CourtyardPackCatalogResponse` |  |
| courtyard | `courtyard.pack` | `courtyard-pack` | `GET /courtyard/packs/lookup` | `slug` (query String required)<br>`view` (query String enum{product, native}) | `ApiKeyAuth` | `CourtyardPackResponse` |  |
| courtyard | `courtyard.pack_pulls` | `courtyard-pack-pulls` | `GET /courtyard/packs/pulls` | `slug` (query String required)<br>`limit` (query i64) | `ApiKeyAuth` | `CourtyardPackPullsResponse` |  |
| courtyard | `courtyard.pack_stock` | `courtyard-pack-stock` | `GET /courtyard/packs/stock` | `slug` (query String required) | `ApiKeyAuth` | `CourtyardPackStockResponse` |  |
| courtyard | `courtyard.price_guide` | `courtyard-price-guide` | `GET /courtyard/prices` | none | `ApiKeyAuth` | `CourtyardPriceGuideResponse` |  |
| courtyard | `courtyard.price_card` | `courtyard-price-card` | `GET /courtyard/prices/card` | `category` (query String required)<br>`set` (query String required)<br>`card` (query String required)<br>`grade` (query String) | `ApiKeyAuth` | `CourtyardPriceCardResponse` |  |
| courtyard | `courtyard.price_categories` | `courtyard-price-categories` | `GET /courtyard/prices/categories` | none | `ApiKeyAuth` | `CourtyardPriceCategoriesResponse` |  |
| courtyard | `courtyard.price_category` | `courtyard-price-category` | `GET /courtyard/prices/category` | `category` (query String required)<br>`grader` (query String)<br>`sort` (query String enum{price_desc, price_asc})<br>`page` (query i64) | `ApiKeyAuth` | `CourtyardPriceCategoryResponse` |  |
| courtyard | `courtyard.price_search` | `courtyard-price-search` | `GET /courtyard/prices/search` | `q` (query String required)<br>`refine` (query String)<br>`category` (query String)<br>`grader` (query String)<br>`sort` (query String enum{relevance, sales_desc, price_desc, price_asc})<br>`page` (query i64) | `ApiKeyAuth` | `CourtyardPriceSearchResponse` |  |
| courtyard | `courtyard.price_set` | `courtyard-price-set` | `GET /courtyard/prices/set` | `category` (query String required)<br>`set` (query String required)<br>`grader` (query String)<br>`sort` (query String enum{value, traded})<br>`page` (query i64) | `ApiKeyAuth` | `CourtyardPriceSetResponse` |  |
| courtyard | `courtyard.price_sets` | `courtyard-price-sets` | `GET /courtyard/prices/sets` | `category` (query String required)<br>`page` (query i64) | `ApiKeyAuth` | `CourtyardPriceSetsResponse` |  |
| courtyard | `courtyard.recent_pulls` | `courtyard-recent-pulls` | `GET /courtyard/pulls/recent` | `limit` (query i64)<br>`image_metadata` (query String enum{lqip})<br>`vending_machine_ids` (query Vec<String>) | `ApiKeyAuth` | `CourtyardRecentPullsResponse` |  |
| courtyard | `courtyard.user` | `courtyard-user` | `GET /courtyard/user` | `user` (query String required)<br>`wallet_type` (query String enum{internal, external, both})<br>`offset` (query i64)<br>`limit` (query i64) | `ApiKeyAuth` | `CourtyardUserResponse` |  |
