# Courtyard clients for Crawlora

Official Crawlora client packages for the hosted Courtyard API. Access 28 API endpoints covering collectible marketplace listings, offers, recent sales, vault activity, and price guides from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Courtyard locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Courtyard or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=courtyard-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=courtyard-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=courtyard-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=courtyard-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/courtyard`](javascript/README.md)
- Python: [`crawlora-courtyard`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-courtyard`](go.mod)
- Ruby: [`crawlora-courtyard`](ruby/README.md)
- Java: [`net.crawlora:crawlora-courtyard:0.1.0`](java/README.md)
- PHP: [`crawlora/courtyard`](php/README.md)
- Rust: [`crawlora-courtyard`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=courtyard-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=courtyard-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=courtyard-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 28 selected public Courtyard API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/courtyard/asset` | `courtyard-asset` | Get a Courtyard asset |
| `GET` | `/courtyard/asset/estimate` | `courtyard-asset-estimate` | Get the value estimate for a Courtyard asset |
| `GET` | `/courtyard/asset/transactions` | `courtyard-asset-transactions` | Get the public transactions for a Courtyard asset |
| `GET` | `/courtyard/assets/ownership` | `courtyard-ownership` | List an owner's public Courtyard assets |
| `GET` | `/courtyard/collections/attributes` | `courtyard-collection-attributes` | Get a Courtyard collection's attribute values |
| `GET` | `/courtyard/events` | `courtyard-events` | List public Courtyard events |
| `GET` | `/courtyard/events/lookup` | `courtyard-event` | Get a public Courtyard event |
| `GET` | `/courtyard/leaderboard` | `courtyard-leaderboard` | Get the Courtyard points leaderboard |
| `GET` | `/courtyard/marketplace` | `courtyard-market` | Get the Courtyard marketplace snapshot |
| `GET` | `/courtyard/marketplace/activity` | `courtyard-activity` | List public Courtyard transactions |
| `POST` | `/courtyard/marketplace/facet-values` | `courtyard-market-facet-values` | Discover Courtyard marketplace facet values |
| `GET` | `/courtyard/marketplace/recently-listed` | `courtyard-recently-listed` | List recently listed Courtyard assets |
| `POST` | `/courtyard/marketplace/search` | `courtyard-market-search` | Search Courtyard marketplace listings |
| `GET` | `/courtyard/marketplace/transactions/lookup` | `courtyard-transaction` | Look up Courtyard marketplace records by transaction hash |
| `GET` | `/courtyard/packs` | `courtyard-packs` | List Courtyard vending-machine packs |
| `GET` | `/courtyard/packs/catalog` | `courtyard-pack-catalog` | List the live Courtyard pack catalog |
| `GET` | `/courtyard/packs/lookup` | `courtyard-pack` | Get a Courtyard vending-machine pack |
| `GET` | `/courtyard/packs/pulls` | `courtyard-pack-pulls` | List live pulls for one Courtyard pack |
| `GET` | `/courtyard/packs/stock` | `courtyard-pack-stock` | Get stock for a Courtyard pack |
| `GET` | `/courtyard/prices` | `courtyard-price-guide` | Get the Courtyard Price Guide overview |
| `GET` | `/courtyard/prices/card` | `courtyard-price-card` | Get a Courtyard card's public pricing preview |
| `GET` | `/courtyard/prices/categories` | `courtyard-price-categories` | Discover Courtyard Price Guide categories |
| `GET` | `/courtyard/prices/category` | `courtyard-price-category` | Browse a Courtyard Price Guide category |
| `GET` | `/courtyard/prices/search` | `courtyard-price-search` | Search the Courtyard Price Guide |
| `GET` | `/courtyard/prices/set` | `courtyard-price-set` | Browse a Courtyard Price Guide set |
| `GET` | `/courtyard/prices/sets` | `courtyard-price-sets` | Discover Courtyard Price Guide sets |
| `GET` | `/courtyard/pulls/recent` | `courtyard-recent-pulls` | List recent public Courtyard pulls |
| `GET` | `/courtyard/user` | `courtyard-user` | Get a public Courtyard collector profile and vaulted holdings |

## License

MIT. See [LICENSE](LICENSE).
