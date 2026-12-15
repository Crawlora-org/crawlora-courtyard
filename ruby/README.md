# Crawlora Courtyard API client for Ruby (`crawlora-courtyard`)

This Ruby gem calls Crawlora's hosted Courtyard API at `https://api.crawlora.net/api/v1`. It exposes 28 endpoints covering collectible marketplace listings, offers, recent sales, vault activity, and price guides; it does not call or scrape Courtyard directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=courtyard-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=courtyard-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=courtyard-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=courtyard-ruby-pricing)

## Install

```ruby
gem "crawlora-courtyard"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=courtyard-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=courtyard-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/courtyard"

client = Crawlora::Courtyard::Client.new
result = client.request("courtyard-recently-listed", JSON.parse("{\"limit\": 3}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 28 API operations.

```ruby
client = Crawlora::Courtyard::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Courtyard API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-courtyard/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=courtyard-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=courtyard-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-courtyard) for account setup, the API operation reference, and release history.
