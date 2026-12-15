<?php

declare(strict_types=1);

namespace Crawlora\Courtyard;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'courtyard';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 28;
    public const OPERATION_IDS = ["courtyard-activity", "courtyard-asset", "courtyard-asset-estimate", "courtyard-asset-transactions", "courtyard-collection-attributes", "courtyard-event", "courtyard-events", "courtyard-leaderboard", "courtyard-market", "courtyard-market-facet-values", "courtyard-market-search", "courtyard-ownership", "courtyard-pack", "courtyard-pack-catalog", "courtyard-pack-pulls", "courtyard-pack-stock", "courtyard-packs", "courtyard-price-card", "courtyard-price-categories", "courtyard-price-category", "courtyard-price-guide", "courtyard-price-search", "courtyard-price-set", "courtyard-price-sets", "courtyard-recent-pulls", "courtyard-recently-listed", "courtyard-transaction", "courtyard-user"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"courtyard-activity": {"bodyParam": null, "bodyRequired": false, "id": "courtyard-activity", "method": "GET", "params": [{"description": "Zero-based record offset", "in": "query", "minimum": 0, "name": "offset", "type": "integer"}, {"description": "Records per request. Defaults to 30", "in": "query", "maximum": 100, "minimum": 0, "name": "limit", "type": "integer"}, {"description": "Transaction type. Omit for the source default feed", "enum": ["sale", "mint", "transfer"], "in": "query", "name": "tx_type", "type": "string"}, {"description": "Public 0x-prefixed sender or recipient wallet to include", "in": "query", "name": "user", "type": "string"}, {"description": "Public 0x-prefixed wallet address to exclude", "in": "query", "name": "exclude_user", "type": "string"}], "path": "/courtyard/marketplace/activity", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "offset", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}, {"enum": ["sale", "mint", "transfer"], "in": "query", "name": "tx_type", "type": "string"}, {"in": "query", "name": "user", "type": "string"}, {"in": "query", "name": "exclude_user", "type": "string"}], "security": ["ApiKeyAuth"]}, "courtyard-asset": {"bodyParam": null, "bodyRequired": false, "id": "courtyard-asset", "method": "GET", "params": [{"description": "The 64-character hexadecimal proof from the asset URL", "in": "query", "name": "proof_of_integrity", "required": true, "type": "string", "x-example": "6d101ebdead6cbe434ce2f18aab03a98205ba14b7e273c16a6753307d762d67b"}, {"description": "Product JSON-LD by default, or the native JSON asset record", "enum": ["product", "native"], "in": "query", "name": "view", "type": "string"}], "path": "/courtyard/asset", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "proof_of_integrity", "required": true, "type": "string"}, {"enum": ["product", "native"], "in": "query", "name": "view", "type": "string"}], "security": ["ApiKeyAuth"]}, "courtyard-asset-estimate": {"bodyParam": null, "bodyRequired": false, "id": "courtyard-asset-estimate", "method": "GET", "params": [{"description": "64-character hexadecimal asset proof", "in": "query", "name": "proof_of_integrity", "required": true, "type": "string", "x-example": "6d101ebdead6cbe434ce2f18aab03a98205ba14b7e273c16a6753307d762d67b"}], "path": "/courtyard/asset/estimate", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "proof_of_integrity", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "courtyard-asset-transactions": {"bodyParam": null, "bodyRequired": false, "id": "courtyard-asset-transactions", "method": "GET", "params": [{"description": "Native 32-byte hexadecimal asset proof", "in": "query", "name": "proof_of_integrity", "required": true, "type": "string", "x-example": "dc5e3c4ed7962573f69ee1c7df913b22e0ec3809d73813af77216df0e6430a96"}], "path": "/courtyard/asset/transactions", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "proof_of_integrity", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "courtyard-collection-attributes": {"bodyParam": null, "bodyRequired": false, "id": "courtyard-collection-attributes", "method": "GET", "params": [{"description": "Exact collection name from a native asset, such as Graded Cards or Graded Coins", "in": "query", "name": "collection", "required": true, "type": "string", "x-example": "Graded Cards"}], "path": "/courtyard/collections/attributes", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "collection", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "courtyard-event": {"bodyParam": null, "bodyRequired": false, "id": "courtyard-event", "method": "GET", "params": [{"description": "Published event slug", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "pkmn-eeveelutions"}], "path": "/courtyard/events/lookup", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "courtyard-events": {"bodyParam": null, "bodyRequired": false, "id": "courtyard-events", "method": "GET", "params": [], "path": "/courtyard/events", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "courtyard-leaderboard": {"bodyParam": null, "bodyRequired": false, "id": "courtyard-leaderboard", "method": "GET", "params": [{"description": "Archive year, paired with month", "in": "query", "maximum": 9999, "minimum": 1, "name": "year", "type": "integer"}, {"description": "Archive month, paired with year", "in": "query", "maximum": 12, "minimum": 1, "name": "month", "type": "integer"}, {"description": "Entries to return, defaults to 100", "in": "query", "maximum": 1000, "minimum": 1, "name": "limit", "type": "integer"}], "path": "/courtyard/leaderboard", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "year", "type": "integer"}, {"in": "query", "name": "month", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "courtyard-market": {"bodyParam": null, "bodyRequired": false, "id": "courtyard-market", "method": "GET", "params": [], "path": "/courtyard/marketplace", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "courtyard-market-facet-values": {"bodyParam": "body", "bodyRequired": true, "id": "courtyard-market-facet-values", "method": "POST", "params": [{"description": "Facet selectors", "in": "body", "name": "body", "required": true, "schema": {"$ref": "#/definitions/courtyard.MarketFacetValueOptions"}}], "path": "/courtyard/marketplace/facet-values", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "courtyard-market-search": {"bodyParam": "body", "bodyRequired": true, "id": "courtyard-market-search", "method": "POST", "params": [{"description": "Marketplace selectors", "in": "body", "name": "body", "required": true, "schema": {"$ref": "#/definitions/courtyard.MarketSearchOptions"}}], "path": "/courtyard/marketplace/search", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "courtyard-ownership": {"bodyParam": null, "bodyRequired": false, "id": "courtyard-ownership", "method": "GET", "params": [{"description": "Published Courtyard account UUID, username, or wallet address", "in": "query", "name": "owner", "required": true, "type": "string", "x-example": "0x66DbFf2Ce099d19b4E8C5Dc8B254EC7aeAF5E642"}, {"description": "Wallet scope", "enum": ["internal", "external", "both"], "in": "query", "name": "wallet_type", "type": "string"}, {"description": "Zero-based row offset", "in": "query", "minimum": 0, "name": "offset", "type": "integer"}, {"description": "Source row limit. Zero uses source behavior.", "in": "query", "minimum": 0, "name": "limit", "type": "integer"}], "path": "/courtyard/assets/ownership", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "owner", "required": true, "type": "string"}, {"enum": ["internal", "external", "both"], "in": "query", "name": "wallet_type", "type": "string"}, {"in": "query", "name": "offset", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "courtyard-pack": {"bodyParam": null, "bodyRequired": false, "id": "courtyard-pack", "method": "GET", "params": [{"description": "Vending-machine pack slug returned by the packs index", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "500-coin-pack"}, {"description": "Product JSON-LD by default, or the native pack record", "enum": ["product", "native"], "in": "query", "name": "view", "type": "string"}], "path": "/courtyard/packs/lookup", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}, {"enum": ["product", "native"], "in": "query", "name": "view", "type": "string"}], "security": ["ApiKeyAuth"]}, "courtyard-pack-catalog": {"bodyParam": null, "bodyRequired": false, "id": "courtyard-pack-catalog", "method": "GET", "params": [{"description": "Order by pulls in the past 24 hours", "enum": ["pulls24h"], "in": "query", "name": "sort", "type": "string"}, {"description": "Use the native card projection", "enum": ["card"], "in": "query", "name": "view", "type": "string"}], "path": "/courtyard/packs/catalog", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["pulls24h"], "in": "query", "name": "sort", "type": "string"}, {"enum": ["card"], "in": "query", "name": "view", "type": "string"}], "security": ["ApiKeyAuth"]}, "courtyard-pack-pulls": {"bodyParam": null, "bodyRequired": false, "id": "courtyard-pack-pulls", "method": "GET", "params": [{"description": "Published vending-machine slug from the pack catalog", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "500-coin-pack"}, {"description": "Positive result limit. Defaults to 20. Courtyard caps the response at 50.", "in": "query", "minimum": 1, "name": "limit", "type": "integer"}], "path": "/courtyard/packs/pulls", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "courtyard-pack-stock": {"bodyParam": null, "bodyRequired": false, "id": "courtyard-pack-stock", "method": "GET", "params": [{"description": "Published vending-machine slug", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "500-coin-pack"}], "path": "/courtyard/packs/stock", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "courtyard-packs": {"bodyParam": null, "bodyRequired": false, "id": "courtyard-packs", "method": "GET", "params": [], "path": "/courtyard/packs", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "courtyard-price-card": {"bodyParam": null, "bodyRequired": false, "id": "courtyard-price-card", "method": "GET", "params": [{"description": "Exact Price Guide category value", "in": "query", "name": "category", "required": true, "type": "string", "x-example": "pokemon"}, {"description": "Exact Price Guide set value", "in": "query", "name": "set", "required": true, "type": "string", "x-example": "charizard-vstar-vs-rayquaza-vmax-s0-japanese"}, {"description": "Exact card value from the set or search result link", "in": "query", "name": "card", "required": true, "type": "string", "x-example": "2022-charizard-vstar-vs-rayquaza-vmax-s0-japanese-charizard-vstar-charizard"}, {"description": "Exact grade value from the card's grades list", "in": "query", "name": "grade", "type": "string"}], "path": "/courtyard/prices/card", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category", "required": true, "type": "string"}, {"in": "query", "name": "set", "required": true, "type": "string"}, {"in": "query", "name": "card", "required": true, "type": "string"}, {"in": "query", "name": "grade", "type": "string"}], "security": ["ApiKeyAuth"]}, "courtyard-price-categories": {"bodyParam": null, "bodyRequired": false, "id": "courtyard-price-categories", "method": "GET", "params": [], "path": "/courtyard/prices/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "courtyard-price-category": {"bodyParam": null, "bodyRequired": false, "id": "courtyard-price-category", "method": "GET", "params": [{"description": "Exact Price Guide category value", "in": "query", "name": "category", "required": true, "type": "string", "x-example": "pokemon"}, {"description": "Exact grader value from this category page", "in": "query", "name": "grader", "type": "string"}, {"description": "Price ordering. Omit for Most traded", "enum": ["price_desc", "price_asc"], "in": "query", "name": "sort", "type": "string"}, {"description": "Results page beginning at one", "in": "query", "name": "page", "type": "integer"}], "path": "/courtyard/prices/category", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category", "required": true, "type": "string"}, {"in": "query", "name": "grader", "type": "string"}, {"enum": ["price_desc", "price_asc"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "courtyard-price-guide": {"bodyParam": null, "bodyRequired": false, "id": "courtyard-price-guide", "method": "GET", "params": [], "path": "/courtyard/prices", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "courtyard-price-search": {"bodyParam": null, "bodyRequired": false, "id": "courtyard-price-search", "method": "GET", "params": [{"description": "Card, set, or player search text, up to 100 characters", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "charizard"}, {"description": "Additional search text, up to 100 characters. Restarts at page one", "in": "query", "name": "refine", "type": "string"}, {"description": "Exact Price Guide category value from courtyard-price-categories", "in": "query", "name": "category", "type": "string"}, {"description": "Exact grader value from the graders list returned by this endpoint", "in": "query", "name": "grader", "type": "string"}, {"description": "Price guide result ordering", "enum": ["relevance", "sales_desc", "price_desc", "price_asc"], "in": "query", "name": "sort", "type": "string"}, {"description": "Results page beginning at one", "in": "query", "name": "page", "type": "integer"}], "path": "/courtyard/prices/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "refine", "type": "string"}, {"in": "query", "name": "category", "type": "string"}, {"in": "query", "name": "grader", "type": "string"}, {"enum": ["relevance", "sales_desc", "price_desc", "price_asc"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "courtyard-price-set": {"bodyParam": null, "bodyRequired": false, "id": "courtyard-price-set", "method": "GET", "params": [{"description": "Exact Price Guide category value", "in": "query", "name": "category", "required": true, "type": "string", "x-example": "pokemon"}, {"description": "Exact set value from the category's set directory", "in": "query", "name": "set", "required": true, "type": "string", "x-example": "charizard-vstar-vs-rayquaza-vmax-s0-japanese"}, {"description": "Exact grader value from this set page", "in": "query", "name": "grader", "type": "string"}, {"description": "Set card ordering. Omit for card number", "enum": ["value", "traded"], "in": "query", "name": "sort", "type": "string"}, {"description": "Results page beginning at one", "in": "query", "name": "page", "type": "integer"}], "path": "/courtyard/prices/set", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category", "required": true, "type": "string"}, {"in": "query", "name": "set", "required": true, "type": "string"}, {"in": "query", "name": "grader", "type": "string"}, {"enum": ["value", "traded"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "courtyard-price-sets": {"bodyParam": null, "bodyRequired": false, "id": "courtyard-price-sets", "method": "GET", "params": [{"description": "Exact Price Guide category value", "in": "query", "name": "category", "required": true, "type": "string", "x-example": "pokemon"}, {"description": "Results page beginning at one", "in": "query", "name": "page", "type": "integer"}], "path": "/courtyard/prices/sets", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "courtyard-recent-pulls": {"bodyParam": null, "bodyRequired": false, "id": "courtyard-recent-pulls", "method": "GET", "params": [{"description": "Pull records to request. Omit for 25. Explicit values use native source behavior.", "in": "query", "name": "limit", "type": "integer"}, {"description": "Optional low-quality image placeholder metadata", "enum": ["lqip"], "in": "query", "name": "image_metadata", "type": "string"}, {"collectionFormat": "multi", "description": "Repeat with exact pack IDs from courtyard-pack-catalog", "in": "query", "items": {"type": "string"}, "name": "vending_machine_ids", "type": "array"}], "path": "/courtyard/pulls/recent", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"enum": ["lqip"], "in": "query", "name": "image_metadata", "type": "string"}, {"collectionFormat": "multi", "in": "query", "name": "vending_machine_ids", "type": "array"}], "security": ["ApiKeyAuth"]}, "courtyard-recently-listed": {"bodyParam": null, "bodyRequired": false, "id": "courtyard-recently-listed", "method": "GET", "params": [{"description": "Result limit. The source defaults to 15 for omitted or nonpositive values and caps results at 50.", "in": "query", "name": "limit", "type": "integer"}], "path": "/courtyard/marketplace/recently-listed", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "courtyard-transaction": {"bodyParam": null, "bodyRequired": false, "id": "courtyard-transaction", "method": "GET", "params": [{"description": "Native 0x-prefixed 32-byte hexadecimal transaction hash", "in": "query", "name": "tx_hash", "required": true, "type": "string", "x-example": "0xf49a672f8d1c22b1413f25636eeea2a541e884e4c0bc0e3d64f2d4635486b293"}], "path": "/courtyard/marketplace/transactions/lookup", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "tx_hash", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "courtyard-user": {"bodyParam": null, "bodyRequired": false, "id": "courtyard-user", "method": "GET", "params": [{"description": "Courtyard username (case-insensitive), account UUID, or 0x wallet address", "in": "query", "name": "user", "required": true, "type": "string", "x-example": "cococards96"}, {"description": "Holdings wallet scope", "enum": ["internal", "external", "both"], "in": "query", "name": "wallet_type", "type": "string"}, {"description": "Zero-based holdings row offset", "in": "query", "minimum": 0, "name": "offset", "type": "integer"}, {"description": "Holdings row limit. Zero uses source behavior.", "in": "query", "minimum": 0, "name": "limit", "type": "integer"}], "path": "/courtyard/user", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "user", "required": true, "type": "string"}, {"enum": ["internal", "external", "both"], "in": "query", "name": "wallet_type", "type": "string"}, {"in": "query", "name": "offset", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-courtyard-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function asset(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("courtyard-asset", $params, $responseType);
    }
    public function asset_estimate(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("courtyard-asset-estimate", $params, $responseType);
    }
    public function asset_transactions(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("courtyard-asset-transactions", $params, $responseType);
    }
    public function ownership(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("courtyard-ownership", $params, $responseType);
    }
    public function collection_attributes(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("courtyard-collection-attributes", $params, $responseType);
    }
    public function events(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("courtyard-events", $params, $responseType);
    }
    public function event(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("courtyard-event", $params, $responseType);
    }
    public function leaderboard(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("courtyard-leaderboard", $params, $responseType);
    }
    public function market(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("courtyard-market", $params, $responseType);
    }
    public function activity(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("courtyard-activity", $params, $responseType);
    }
    public function market_facet_values(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("courtyard-market-facet-values", $params, $responseType);
    }
    public function recently_listed(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("courtyard-recently-listed", $params, $responseType);
    }
    public function market_search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("courtyard-market-search", $params, $responseType);
    }
    public function transaction(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("courtyard-transaction", $params, $responseType);
    }
    public function packs(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("courtyard-packs", $params, $responseType);
    }
    public function pack_catalog(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("courtyard-pack-catalog", $params, $responseType);
    }
    public function pack(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("courtyard-pack", $params, $responseType);
    }
    public function pack_pulls(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("courtyard-pack-pulls", $params, $responseType);
    }
    public function pack_stock(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("courtyard-pack-stock", $params, $responseType);
    }
    public function price_guide(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("courtyard-price-guide", $params, $responseType);
    }
    public function price_card(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("courtyard-price-card", $params, $responseType);
    }
    public function price_categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("courtyard-price-categories", $params, $responseType);
    }
    public function price_category(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("courtyard-price-category", $params, $responseType);
    }
    public function price_search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("courtyard-price-search", $params, $responseType);
    }
    public function price_set(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("courtyard-price-set", $params, $responseType);
    }
    public function price_sets(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("courtyard-price-sets", $params, $responseType);
    }
    public function recent_pulls(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("courtyard-recent-pulls", $params, $responseType);
    }
    public function user(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("courtyard-user", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
