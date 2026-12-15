# Crawlora Courtyard JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `28`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| courtyard | `courtyard.asset` | `courtyard-asset` | `GET /courtyard/asset` | `proof_of_integrity` (query string required)<br>`view` (query "product" \| "native") | `ApiKeyAuth` | `CourtyardAssetResponse` |  |
| courtyard | `courtyard.assetEstimate` | `courtyard-asset-estimate` | `GET /courtyard/asset/estimate` | `proof_of_integrity` (query string required) | `ApiKeyAuth` | `CourtyardAssetEstimateResponse` |  |
| courtyard | `courtyard.assetTransactions` | `courtyard-asset-transactions` | `GET /courtyard/asset/transactions` | `proof_of_integrity` (query string required) | `ApiKeyAuth` | `CourtyardAssetTransactionsResponse` |  |
| courtyard | `courtyard.ownership` | `courtyard-ownership` | `GET /courtyard/assets/ownership` | `owner` (query string required)<br>`wallet_type` (query "internal" \| "external" \| "both")<br>`offset` (query number)<br>`limit` (query number) | `ApiKeyAuth` | `CourtyardOwnershipResponse` |  |
| courtyard | `courtyard.collectionAttributes` | `courtyard-collection-attributes` | `GET /courtyard/collections/attributes` | `collection` (query string required) | `ApiKeyAuth` | `CourtyardCollectionAttributesResponse` |  |
| courtyard | `courtyard.events` | `courtyard-events` | `GET /courtyard/events` | none | `ApiKeyAuth` | `CourtyardEventsResponse` |  |
| courtyard | `courtyard.event` | `courtyard-event` | `GET /courtyard/events/lookup` | `slug` (query string required) | `ApiKeyAuth` | `CourtyardEventResponse` |  |
| courtyard | `courtyard.leaderboard` | `courtyard-leaderboard` | `GET /courtyard/leaderboard` | `year` (query number)<br>`month` (query number)<br>`limit` (query number) | `ApiKeyAuth` | `CourtyardLeaderboardResponse` |  |
| courtyard | `courtyard.market` | `courtyard-market` | `GET /courtyard/marketplace` | none | `ApiKeyAuth` | `CourtyardMarketResponse` |  |
| courtyard | `courtyard.activity` | `courtyard-activity` | `GET /courtyard/marketplace/activity` | `offset` (query number)<br>`limit` (query number)<br>`tx_type` (query "sale" \| "mint" \| "transfer")<br>`user` (query string)<br>`exclude_user` (query string) | `ApiKeyAuth` | `CourtyardActivityResponse` |  |
| courtyard | `courtyard.marketFacetValues` | `courtyard-market-facet-values` | `POST /courtyard/marketplace/facet-values` | `body` (body string required) | `ApiKeyAuth` | `CourtyardMarketFacetValuesResponse` |  |
| courtyard | `courtyard.recentlyListed` | `courtyard-recently-listed` | `GET /courtyard/marketplace/recently-listed` | `limit` (query number) | `ApiKeyAuth` | `CourtyardRecentlyListedResponse` |  |
| courtyard | `courtyard.marketSearch` | `courtyard-market-search` | `POST /courtyard/marketplace/search` | `body` (body string required) | `ApiKeyAuth` | `CourtyardMarketSearchResponse` |  |
| courtyard | `courtyard.transaction` | `courtyard-transaction` | `GET /courtyard/marketplace/transactions/lookup` | `tx_hash` (query string required) | `ApiKeyAuth` | `CourtyardTransactionResponse` |  |
| courtyard | `courtyard.packs` | `courtyard-packs` | `GET /courtyard/packs` | none | `ApiKeyAuth` | `CourtyardPacksResponse` |  |
| courtyard | `courtyard.packCatalog` | `courtyard-pack-catalog` | `GET /courtyard/packs/catalog` | `sort` (query "pulls24h")<br>`view` (query "card") | `ApiKeyAuth` | `CourtyardPackCatalogResponse` |  |
| courtyard | `courtyard.pack` | `courtyard-pack` | `GET /courtyard/packs/lookup` | `slug` (query string required)<br>`view` (query "product" \| "native") | `ApiKeyAuth` | `CourtyardPackResponse` |  |
| courtyard | `courtyard.packPulls` | `courtyard-pack-pulls` | `GET /courtyard/packs/pulls` | `slug` (query string required)<br>`limit` (query number) | `ApiKeyAuth` | `CourtyardPackPullsResponse` |  |
| courtyard | `courtyard.packStock` | `courtyard-pack-stock` | `GET /courtyard/packs/stock` | `slug` (query string required) | `ApiKeyAuth` | `CourtyardPackStockResponse` |  |
| courtyard | `courtyard.priceGuide` | `courtyard-price-guide` | `GET /courtyard/prices` | none | `ApiKeyAuth` | `CourtyardPriceGuideResponse` |  |
| courtyard | `courtyard.priceCard` | `courtyard-price-card` | `GET /courtyard/prices/card` | `category` (query string required)<br>`set` (query string required)<br>`card` (query string required)<br>`grade` (query string) | `ApiKeyAuth` | `CourtyardPriceCardResponse` |  |
| courtyard | `courtyard.priceCategories` | `courtyard-price-categories` | `GET /courtyard/prices/categories` | none | `ApiKeyAuth` | `CourtyardPriceCategoriesResponse` |  |
| courtyard | `courtyard.priceCategory` | `courtyard-price-category` | `GET /courtyard/prices/category` | `category` (query string required)<br>`grader` (query string)<br>`sort` (query "price_desc" \| "price_asc")<br>`page` (query number) | `ApiKeyAuth` | `CourtyardPriceCategoryResponse` |  |
| courtyard | `courtyard.priceSearch` | `courtyard-price-search` | `GET /courtyard/prices/search` | `q` (query string required)<br>`refine` (query string)<br>`category` (query string)<br>`grader` (query string)<br>`sort` (query "relevance" \| "sales_desc" \| "price_desc" \| "price_asc")<br>`page` (query number) | `ApiKeyAuth` | `CourtyardPriceSearchResponse` |  |
| courtyard | `courtyard.priceSet` | `courtyard-price-set` | `GET /courtyard/prices/set` | `category` (query string required)<br>`set` (query string required)<br>`grader` (query string)<br>`sort` (query "value" \| "traded")<br>`page` (query number) | `ApiKeyAuth` | `CourtyardPriceSetResponse` |  |
| courtyard | `courtyard.priceSets` | `courtyard-price-sets` | `GET /courtyard/prices/sets` | `category` (query string required)<br>`page` (query number) | `ApiKeyAuth` | `CourtyardPriceSetsResponse` |  |
| courtyard | `courtyard.recentPulls` | `courtyard-recent-pulls` | `GET /courtyard/pulls/recent` | `limit` (query number)<br>`image_metadata` (query "lqip")<br>`vending_machine_ids` (query Array<string>) | `ApiKeyAuth` | `CourtyardRecentPullsResponse` |  |
| courtyard | `courtyard.user` | `courtyard-user` | `GET /courtyard/user` | `user` (query string required)<br>`wallet_type` (query "internal" \| "external" \| "both")<br>`offset` (query number)<br>`limit` (query number) | `ApiKeyAuth` | `CourtyardUserResponse` |  |
