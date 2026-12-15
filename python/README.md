# crawlora-courtyard — Courtyard API client for Python

Python client for Crawlora's hosted Courtyard API. It exposes 28 API endpoints covering collectible marketplace listings, offers, recent sales, vault activity, and price guides. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=courtyard-python-homepage); the package does not run a browser or scrape
Courtyard locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Courtyard or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=courtyard-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=courtyard-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=courtyard-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=courtyard-python-pricing)

## Install

```sh
python -m pip install crawlora-courtyard
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=courtyard-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=courtyard-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_courtyard import CourtyardClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with CourtyardClient(api_key=api_key) as client:
    result_1 = client.recently_listed(limit=3)
    print(result_1)
    result_2 = client.market_search(body={'q': 'Pikachu', 'page_size': 24})
    print(result_2)
```

The package also exports `Client` as an alias for `CourtyardClient`. Operation
methods are available directly in snake_case and through the `courtyard`
group. The async package client is `AsyncCourtyardClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-courtyard/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-courtyard/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_courtyard import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.recently_listed(limit=3)
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-courtyard/blob/main/examples/python.py) for a complete usage example.

## Supported Courtyard API endpoints

This package exposes every route below through direct snake_case methods and the `courtyard` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-courtyard/blob/main/docs/usage.md) for complete input details.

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

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
