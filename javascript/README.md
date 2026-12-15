# @crawlora-org/courtyard — Courtyard API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted Courtyard API.
It exposes 28 API endpoints for collectible marketplace listings, offers, recent sales, vault activity, and price guides through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=courtyard-javascript-homepage). It does not run a browser or scrape Courtyard locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by Courtyard or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=courtyard-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=courtyard-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=courtyard-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=courtyard-javascript-pricing)

## Install

```sh
npm install @crawlora-org/courtyard
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=courtyard-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=courtyard-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { CourtyardClient } from "@crawlora-org/courtyard";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new CourtyardClient({ apiKey });
const result1 = await client.recentlyListed({ limit: 3 });
console.log(result1);
const result2 = await client.marketSearch({ body: {"q": "Pikachu", "page_size": 24} });
console.log(result2);
```

The client also exports `Client` as an alias for `CourtyardClient`. Operation
methods are available directly in camelCase and through the `courtyard`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-courtyard/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-courtyard/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported Courtyard API endpoints

This package exposes each route below as a direct method and through the `courtyard` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-courtyard/blob/main/docs/usage.md) for complete input details.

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

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
