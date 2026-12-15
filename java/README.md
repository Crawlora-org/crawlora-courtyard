# Crawlora Courtyard API client for Java

The official Java client for Crawlora's hosted Courtyard API. It exposes 28 endpoints covering collectible marketplace listings, offers, recent sales, vault activity, and price guides. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=courtyard-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=courtyard-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=courtyard-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=courtyard-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-courtyard</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=courtyard-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=courtyard-java-console) to get an API key.

```java
import net.crawlora.courtyard.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.recentlyListed(Map.ofEntries(Map.entry("limit", 3)));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported Courtyard API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-courtyard/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=courtyard-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-courtyard)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=courtyard-java-api-docs)
