import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class CourtyardClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  asset(params: OperationParamsMap["courtyard-asset"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  assetEstimate(params: OperationParamsMap["courtyard-asset-estimate"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  assetTransactions(params: OperationParamsMap["courtyard-asset-transactions"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  ownership(params: OperationParamsMap["courtyard-ownership"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  collectionAttributes(params: OperationParamsMap["courtyard-collection-attributes"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  events(params?: OperationParamsMap["courtyard-events"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  event(params: OperationParamsMap["courtyard-event"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  leaderboard(params?: OperationParamsMap["courtyard-leaderboard"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  market(params?: OperationParamsMap["courtyard-market"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  activity(params?: OperationParamsMap["courtyard-activity"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  marketFacetValues(params: OperationParamsMap["courtyard-market-facet-values"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  recentlyListed(params?: OperationParamsMap["courtyard-recently-listed"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  marketSearch(params: OperationParamsMap["courtyard-market-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  transaction(params: OperationParamsMap["courtyard-transaction"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  packs(params?: OperationParamsMap["courtyard-packs"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  packCatalog(params?: OperationParamsMap["courtyard-pack-catalog"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  pack(params: OperationParamsMap["courtyard-pack"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  packPulls(params: OperationParamsMap["courtyard-pack-pulls"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  packStock(params: OperationParamsMap["courtyard-pack-stock"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  priceGuide(params?: OperationParamsMap["courtyard-price-guide"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  priceCard(params: OperationParamsMap["courtyard-price-card"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  priceCategories(params?: OperationParamsMap["courtyard-price-categories"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  priceCategory(params: OperationParamsMap["courtyard-price-category"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  priceSearch(params: OperationParamsMap["courtyard-price-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  priceSet(params: OperationParamsMap["courtyard-price-set"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  priceSets(params: OperationParamsMap["courtyard-price-sets"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  recentPulls(params?: OperationParamsMap["courtyard-recent-pulls"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  user(params: OperationParamsMap["courtyard-user"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  asset(params: OperationParamsMap["courtyard-asset"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  assetEstimate(params: OperationParamsMap["courtyard-asset-estimate"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  assetTransactions(params: OperationParamsMap["courtyard-asset-transactions"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  ownership(params: OperationParamsMap["courtyard-ownership"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  collectionAttributes(params: OperationParamsMap["courtyard-collection-attributes"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  events(params?: OperationParamsMap["courtyard-events"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  event(params: OperationParamsMap["courtyard-event"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  leaderboard(params?: OperationParamsMap["courtyard-leaderboard"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  market(params?: OperationParamsMap["courtyard-market"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  activity(params?: OperationParamsMap["courtyard-activity"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  marketFacetValues(params: OperationParamsMap["courtyard-market-facet-values"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  recentlyListed(params?: OperationParamsMap["courtyard-recently-listed"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  marketSearch(params: OperationParamsMap["courtyard-market-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  transaction(params: OperationParamsMap["courtyard-transaction"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  packs(params?: OperationParamsMap["courtyard-packs"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  packCatalog(params?: OperationParamsMap["courtyard-pack-catalog"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  pack(params: OperationParamsMap["courtyard-pack"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  packPulls(params: OperationParamsMap["courtyard-pack-pulls"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  packStock(params: OperationParamsMap["courtyard-pack-stock"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  priceGuide(params?: OperationParamsMap["courtyard-price-guide"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  priceCard(params: OperationParamsMap["courtyard-price-card"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  priceCategories(params?: OperationParamsMap["courtyard-price-categories"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  priceCategory(params: OperationParamsMap["courtyard-price-category"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  priceSearch(params: OperationParamsMap["courtyard-price-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  priceSet(params: OperationParamsMap["courtyard-price-set"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  priceSets(params: OperationParamsMap["courtyard-price-sets"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  recentPulls(params?: OperationParamsMap["courtyard-recent-pulls"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  user(params: OperationParamsMap["courtyard-user"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  asset(...args: OperationRequestArgs<"courtyard-asset">): Promise<OperationResponseMap["courtyard-asset"]>;
  assetEstimate(...args: OperationRequestArgs<"courtyard-asset-estimate">): Promise<OperationResponseMap["courtyard-asset-estimate"]>;
  assetTransactions(...args: OperationRequestArgs<"courtyard-asset-transactions">): Promise<OperationResponseMap["courtyard-asset-transactions"]>;
  ownership(...args: OperationRequestArgs<"courtyard-ownership">): Promise<OperationResponseMap["courtyard-ownership"]>;
  collectionAttributes(...args: OperationRequestArgs<"courtyard-collection-attributes">): Promise<OperationResponseMap["courtyard-collection-attributes"]>;
  events(...args: OperationRequestArgs<"courtyard-events">): Promise<OperationResponseMap["courtyard-events"]>;
  event(...args: OperationRequestArgs<"courtyard-event">): Promise<OperationResponseMap["courtyard-event"]>;
  leaderboard(...args: OperationRequestArgs<"courtyard-leaderboard">): Promise<OperationResponseMap["courtyard-leaderboard"]>;
  market(...args: OperationRequestArgs<"courtyard-market">): Promise<OperationResponseMap["courtyard-market"]>;
  activity(...args: OperationRequestArgs<"courtyard-activity">): Promise<OperationResponseMap["courtyard-activity"]>;
  marketFacetValues(...args: OperationRequestArgs<"courtyard-market-facet-values">): Promise<OperationResponseMap["courtyard-market-facet-values"]>;
  recentlyListed(...args: OperationRequestArgs<"courtyard-recently-listed">): Promise<OperationResponseMap["courtyard-recently-listed"]>;
  marketSearch(...args: OperationRequestArgs<"courtyard-market-search">): Promise<OperationResponseMap["courtyard-market-search"]>;
  transaction(...args: OperationRequestArgs<"courtyard-transaction">): Promise<OperationResponseMap["courtyard-transaction"]>;
  packs(...args: OperationRequestArgs<"courtyard-packs">): Promise<OperationResponseMap["courtyard-packs"]>;
  packCatalog(...args: OperationRequestArgs<"courtyard-pack-catalog">): Promise<OperationResponseMap["courtyard-pack-catalog"]>;
  pack(...args: OperationRequestArgs<"courtyard-pack">): Promise<OperationResponseMap["courtyard-pack"]>;
  packPulls(...args: OperationRequestArgs<"courtyard-pack-pulls">): Promise<OperationResponseMap["courtyard-pack-pulls"]>;
  packStock(...args: OperationRequestArgs<"courtyard-pack-stock">): Promise<OperationResponseMap["courtyard-pack-stock"]>;
  priceGuide(...args: OperationRequestArgs<"courtyard-price-guide">): Promise<OperationResponseMap["courtyard-price-guide"]>;
  priceCard(...args: OperationRequestArgs<"courtyard-price-card">): Promise<OperationResponseMap["courtyard-price-card"]>;
  priceCategories(...args: OperationRequestArgs<"courtyard-price-categories">): Promise<OperationResponseMap["courtyard-price-categories"]>;
  priceCategory(...args: OperationRequestArgs<"courtyard-price-category">): Promise<OperationResponseMap["courtyard-price-category"]>;
  priceSearch(...args: OperationRequestArgs<"courtyard-price-search">): Promise<OperationResponseMap["courtyard-price-search"]>;
  priceSet(...args: OperationRequestArgs<"courtyard-price-set">): Promise<OperationResponseMap["courtyard-price-set"]>;
  priceSets(...args: OperationRequestArgs<"courtyard-price-sets">): Promise<OperationResponseMap["courtyard-price-sets"]>;
  recentPulls(...args: OperationRequestArgs<"courtyard-recent-pulls">): Promise<OperationResponseMap["courtyard-recent-pulls"]>;
  user(...args: OperationRequestArgs<"courtyard-user">): Promise<OperationResponseMap["courtyard-user"]>;
}
export { CourtyardClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default CourtyardClient;
