# Courtyard API endpoint reference and client usage

This reference lists all 28 public Courtyard API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/courtyard`, `crawlora-courtyard`, and `crawlora-courtyard` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Courtyard locally; Crawlora is independent from and not endorsed by Courtyard or its owners.

The package tracks the public API contract revision `sha256:f303049fc588d93af0963a7ae64fece94be5548dcb294914dd8cfa6aedbe9e4b` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `courtyard`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `activity` | `activity` | `courtyard.activity` | `GET /courtyard/marketplace/activity` | `offset` (query, optional), `limit` (query, optional), `tx_type` (query, optional; values: `sale`, `mint`, `transfer`), `user` (query, optional), `exclude_user` (query, optional) | List public Courtyard transactions |
| `asset` | `asset` | `courtyard.asset` | `GET /courtyard/asset` | `proof_of_integrity` (query, required), `view` (query, optional; values: `product`, `native`) | Get a Courtyard asset |
| `assetEstimate` | `asset_estimate` | `courtyard.asset_estimate` | `GET /courtyard/asset/estimate` | `proof_of_integrity` (query, required) | Get the value estimate for a Courtyard asset |
| `assetTransactions` | `asset_transactions` | `courtyard.asset_transactions` | `GET /courtyard/asset/transactions` | `proof_of_integrity` (query, required) | Get the public transactions for a Courtyard asset |
| `collectionAttributes` | `collection_attributes` | `courtyard.collection_attributes` | `GET /courtyard/collections/attributes` | `collection` (query, required) | Get a Courtyard collection's attribute values |
| `event` | `event` | `courtyard.event` | `GET /courtyard/events/lookup` | `slug` (query, required) | Get a public Courtyard event |
| `events` | `events` | `courtyard.events` | `GET /courtyard/events` | — | List public Courtyard events |
| `leaderboard` | `leaderboard` | `courtyard.leaderboard` | `GET /courtyard/leaderboard` | `year` (query, optional), `month` (query, optional), `limit` (query, optional) | Get the Courtyard points leaderboard |
| `market` | `market` | `courtyard.market` | `GET /courtyard/marketplace` | — | Get the Courtyard marketplace snapshot |
| `marketFacetValues` | `market_facet_values` | `courtyard.market_facet_values` | `POST /courtyard/marketplace/facet-values` | `body` (body, required) | Discover Courtyard marketplace facet values |
| `marketSearch` | `market_search` | `courtyard.market_search` | `POST /courtyard/marketplace/search` | `body` (body, required) | Search Courtyard marketplace listings |
| `ownership` | `ownership` | `courtyard.ownership` | `GET /courtyard/assets/ownership` | `owner` (query, required), `wallet_type` (query, optional; values: `internal`, `external`, `both`), `offset` (query, optional), `limit` (query, optional) | List an owner's public Courtyard assets |
| `pack` | `pack` | `courtyard.pack` | `GET /courtyard/packs/lookup` | `slug` (query, required), `view` (query, optional; values: `product`, `native`) | Get a Courtyard vending-machine pack |
| `packCatalog` | `pack_catalog` | `courtyard.pack_catalog` | `GET /courtyard/packs/catalog` | `sort` (query, optional; values: `pulls24h`), `view` (query, optional; values: `card`) | List the live Courtyard pack catalog |
| `packPulls` | `pack_pulls` | `courtyard.pack_pulls` | `GET /courtyard/packs/pulls` | `slug` (query, required), `limit` (query, optional) | List live pulls for one Courtyard pack |
| `packs` | `packs` | `courtyard.packs` | `GET /courtyard/packs` | — | List Courtyard vending-machine packs |
| `packStock` | `pack_stock` | `courtyard.pack_stock` | `GET /courtyard/packs/stock` | `slug` (query, required) | Get stock for a Courtyard pack |
| `priceCard` | `price_card` | `courtyard.price_card` | `GET /courtyard/prices/card` | `category` (query, required), `set` (query, required), `card` (query, required), `grade` (query, optional) | Get a Courtyard card's public pricing preview |
| `priceCategories` | `price_categories` | `courtyard.price_categories` | `GET /courtyard/prices/categories` | — | Discover Courtyard Price Guide categories |
| `priceCategory` | `price_category` | `courtyard.price_category` | `GET /courtyard/prices/category` | `category` (query, required), `grader` (query, optional), `sort` (query, optional; values: `price_desc`, `price_asc`), `page` (query, optional) | Browse a Courtyard Price Guide category |
| `priceGuide` | `price_guide` | `courtyard.price_guide` | `GET /courtyard/prices` | — | Get the Courtyard Price Guide overview |
| `priceSearch` | `price_search` | `courtyard.price_search` | `GET /courtyard/prices/search` | `q` (query, required), `refine` (query, optional), `category` (query, optional), `grader` (query, optional), `sort` (query, optional; values: `relevance`, `sales_desc`, `price_desc`, `price_asc`), `page` (query, optional) | Search the Courtyard Price Guide |
| `priceSet` | `price_set` | `courtyard.price_set` | `GET /courtyard/prices/set` | `category` (query, required), `set` (query, required), `grader` (query, optional), `sort` (query, optional; values: `value`, `traded`), `page` (query, optional) | Browse a Courtyard Price Guide set |
| `priceSets` | `price_sets` | `courtyard.price_sets` | `GET /courtyard/prices/sets` | `category` (query, required), `page` (query, optional) | Discover Courtyard Price Guide sets |
| `recentlyListed` | `recently_listed` | `courtyard.recently_listed` | `GET /courtyard/marketplace/recently-listed` | `limit` (query, optional) | List recently listed Courtyard assets |
| `recentPulls` | `recent_pulls` | `courtyard.recent_pulls` | `GET /courtyard/pulls/recent` | `limit` (query, optional), `image_metadata` (query, optional; values: `lqip`), `vending_machine_ids` (query, optional) | List recent public Courtyard pulls |
| `transaction` | `transaction` | `courtyard.transaction` | `GET /courtyard/marketplace/transactions/lookup` | `tx_hash` (query, required) | Look up Courtyard marketplace records by transaction hash |
| `user` | `user` | `courtyard.user` | `GET /courtyard/user` | `user` (query, required), `wallet_type` (query, optional; values: `internal`, `external`, `both`), `offset` (query, optional), `limit` (query, optional) | Get a public Courtyard collector profile and vaulted holdings |

## Client forms

- JavaScript: import `CourtyardClient` (also exported as `Client`) from `@crawlora-org/courtyard`; use `new CourtyardClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `CourtyardClient` (also exported as `Client`) from `crawlora_courtyard`; use `with CourtyardClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncCourtyardClient`, used with `async with` and `await`.
- Rust: add `crawlora-courtyard` with Cargo; import `Client` and the generated operation parameter struct, then call `client.courtyard.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-courtyard/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
