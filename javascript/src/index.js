import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class CourtyardClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-courtyard-js/0.1.0" });
    this["asset"] = (...args) => this.request("courtyard-asset", ...args);
    this["assetEstimate"] = (...args) => this.request("courtyard-asset-estimate", ...args);
    this["assetTransactions"] = (...args) => this.request("courtyard-asset-transactions", ...args);
    this["ownership"] = (...args) => this.request("courtyard-ownership", ...args);
    this["collectionAttributes"] = (...args) => this.request("courtyard-collection-attributes", ...args);
    this["events"] = (...args) => this.request("courtyard-events", ...args);
    this["event"] = (...args) => this.request("courtyard-event", ...args);
    this["leaderboard"] = (...args) => this.request("courtyard-leaderboard", ...args);
    this["market"] = (...args) => this.request("courtyard-market", ...args);
    this["activity"] = (...args) => this.request("courtyard-activity", ...args);
    this["marketFacetValues"] = (...args) => this.request("courtyard-market-facet-values", ...args);
    this["recentlyListed"] = (...args) => this.request("courtyard-recently-listed", ...args);
    this["marketSearch"] = (...args) => this.request("courtyard-market-search", ...args);
    this["transaction"] = (...args) => this.request("courtyard-transaction", ...args);
    this["packs"] = (...args) => this.request("courtyard-packs", ...args);
    this["packCatalog"] = (...args) => this.request("courtyard-pack-catalog", ...args);
    this["pack"] = (...args) => this.request("courtyard-pack", ...args);
    this["packPulls"] = (...args) => this.request("courtyard-pack-pulls", ...args);
    this["packStock"] = (...args) => this.request("courtyard-pack-stock", ...args);
    this["priceGuide"] = (...args) => this.request("courtyard-price-guide", ...args);
    this["priceCard"] = (...args) => this.request("courtyard-price-card", ...args);
    this["priceCategories"] = (...args) => this.request("courtyard-price-categories", ...args);
    this["priceCategory"] = (...args) => this.request("courtyard-price-category", ...args);
    this["priceSearch"] = (...args) => this.request("courtyard-price-search", ...args);
    this["priceSet"] = (...args) => this.request("courtyard-price-set", ...args);
    this["priceSets"] = (...args) => this.request("courtyard-price-sets", ...args);
    this["recentPulls"] = (...args) => this.request("courtyard-recent-pulls", ...args);
    this["user"] = (...args) => this.request("courtyard-user", ...args);
  }
}

export { CourtyardClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default CourtyardClient;
