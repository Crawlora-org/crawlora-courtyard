require "json"
require "net/http"
require "uri"

module Crawlora
  module Courtyard
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"courtyard-activity": {"bodyParam": null, "bodyRequired": false, "id": "courtyard-activity", "method": "GET", "params": [{"description": "Zero-based record offset", "in": "query", "minimum": 0, "name": "offset", "type": "integer"}, {"description": "Records per request. Defaults to 30", "in": "query", "maximum": 100, "minimum": 0, "name": "limit", "type": "integer"}, {"description": "Transaction type. Omit for the source default feed", "enum": ["sale", "mint", "transfer"], "in": "query", "name": "tx_type", "type": "string"}, {"description": "Public 0x-prefixed sender or recipient wallet to include", "in": "query", "name": "user", "type": "string"}, {"description": "Public 0x-prefixed wallet address to exclude", "in": "query", "name": "exclude_user", "type": "string"}], "path": "/courtyard/marketplace/activity", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "offset", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}, {"enum": ["sale", "mint", "transfer"], "in": "query", "name": "tx_type", "type": "string"}, {"in": "query", "name": "user", "type": "string"}, {"in": "query", "name": "exclude_user", "type": "string"}], "security": ["ApiKeyAuth"]}, "courtyard-asset": {"bodyParam": null, "bodyRequired": false, "id": "courtyard-asset", "method": "GET", "params": [{"description": "The 64-character hexadecimal proof from the asset URL", "in": "query", "name": "proof_of_integrity", "required": true, "type": "string", "x-example": "6d101ebdead6cbe434ce2f18aab03a98205ba14b7e273c16a6753307d762d67b"}, {"description": "Product JSON-LD by default, or the native JSON asset record", "enum": ["product", "native"], "in": "query", "name": "view", "type": "string"}], "path": "/courtyard/asset", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "proof_of_integrity", "required": true, "type": "string"}, {"enum": ["product", "native"], "in": "query", "name": "view", "type": "string"}], "security": ["ApiKeyAuth"]}, "courtyard-asset-estimate": {"bodyParam": null, "bodyRequired": false, "id": "courtyard-asset-estimate", "method": "GET", "params": [{"description": "64-character hexadecimal asset proof", "in": "query", "name": "proof_of_integrity", "required": true, "type": "string", "x-example": "6d101ebdead6cbe434ce2f18aab03a98205ba14b7e273c16a6753307d762d67b"}], "path": "/courtyard/asset/estimate", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "proof_of_integrity", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "courtyard-asset-transactions": {"bodyParam": null, "bodyRequired": false, "id": "courtyard-asset-transactions", "method": "GET", "params": [{"description": "Native 32-byte hexadecimal asset proof", "in": "query", "name": "proof_of_integrity", "required": true, "type": "string", "x-example": "dc5e3c4ed7962573f69ee1c7df913b22e0ec3809d73813af77216df0e6430a96"}], "path": "/courtyard/asset/transactions", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "proof_of_integrity", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "courtyard-collection-attributes": {"bodyParam": null, "bodyRequired": false, "id": "courtyard-collection-attributes", "method": "GET", "params": [{"description": "Exact collection name from a native asset, such as Graded Cards or Graded Coins", "in": "query", "name": "collection", "required": true, "type": "string", "x-example": "Graded Cards"}], "path": "/courtyard/collections/attributes", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "collection", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "courtyard-event": {"bodyParam": null, "bodyRequired": false, "id": "courtyard-event", "method": "GET", "params": [{"description": "Published event slug", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "pkmn-eeveelutions"}], "path": "/courtyard/events/lookup", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "courtyard-events": {"bodyParam": null, "bodyRequired": false, "id": "courtyard-events", "method": "GET", "params": [], "path": "/courtyard/events", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "courtyard-leaderboard": {"bodyParam": null, "bodyRequired": false, "id": "courtyard-leaderboard", "method": "GET", "params": [{"description": "Archive year, paired with month", "in": "query", "maximum": 9999, "minimum": 1, "name": "year", "type": "integer"}, {"description": "Archive month, paired with year", "in": "query", "maximum": 12, "minimum": 1, "name": "month", "type": "integer"}, {"description": "Entries to return, defaults to 100", "in": "query", "maximum": 1000, "minimum": 1, "name": "limit", "type": "integer"}], "path": "/courtyard/leaderboard", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "year", "type": "integer"}, {"in": "query", "name": "month", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "courtyard-market": {"bodyParam": null, "bodyRequired": false, "id": "courtyard-market", "method": "GET", "params": [], "path": "/courtyard/marketplace", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "courtyard-market-facet-values": {"bodyParam": "body", "bodyRequired": true, "id": "courtyard-market-facet-values", "method": "POST", "params": [{"description": "Facet selectors", "in": "body", "name": "body", "required": true, "schema": {"$ref": "#/definitions/courtyard.MarketFacetValueOptions"}}], "path": "/courtyard/marketplace/facet-values", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "courtyard-market-search": {"bodyParam": "body", "bodyRequired": true, "id": "courtyard-market-search", "method": "POST", "params": [{"description": "Marketplace selectors", "in": "body", "name": "body", "required": true, "schema": {"$ref": "#/definitions/courtyard.MarketSearchOptions"}}], "path": "/courtyard/marketplace/search", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "courtyard-ownership": {"bodyParam": null, "bodyRequired": false, "id": "courtyard-ownership", "method": "GET", "params": [{"description": "Published Courtyard account UUID, username, or wallet address", "in": "query", "name": "owner", "required": true, "type": "string", "x-example": "0x66DbFf2Ce099d19b4E8C5Dc8B254EC7aeAF5E642"}, {"description": "Wallet scope", "enum": ["internal", "external", "both"], "in": "query", "name": "wallet_type", "type": "string"}, {"description": "Zero-based row offset", "in": "query", "minimum": 0, "name": "offset", "type": "integer"}, {"description": "Source row limit. Zero uses source behavior.", "in": "query", "minimum": 0, "name": "limit", "type": "integer"}], "path": "/courtyard/assets/ownership", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "owner", "required": true, "type": "string"}, {"enum": ["internal", "external", "both"], "in": "query", "name": "wallet_type", "type": "string"}, {"in": "query", "name": "offset", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "courtyard-pack": {"bodyParam": null, "bodyRequired": false, "id": "courtyard-pack", "method": "GET", "params": [{"description": "Vending-machine pack slug returned by the packs index", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "500-coin-pack"}, {"description": "Product JSON-LD by default, or the native pack record", "enum": ["product", "native"], "in": "query", "name": "view", "type": "string"}], "path": "/courtyard/packs/lookup", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}, {"enum": ["product", "native"], "in": "query", "name": "view", "type": "string"}], "security": ["ApiKeyAuth"]}, "courtyard-pack-catalog": {"bodyParam": null, "bodyRequired": false, "id": "courtyard-pack-catalog", "method": "GET", "params": [{"description": "Order by pulls in the past 24 hours", "enum": ["pulls24h"], "in": "query", "name": "sort", "type": "string"}, {"description": "Use the native card projection", "enum": ["card"], "in": "query", "name": "view", "type": "string"}], "path": "/courtyard/packs/catalog", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["pulls24h"], "in": "query", "name": "sort", "type": "string"}, {"enum": ["card"], "in": "query", "name": "view", "type": "string"}], "security": ["ApiKeyAuth"]}, "courtyard-pack-pulls": {"bodyParam": null, "bodyRequired": false, "id": "courtyard-pack-pulls", "method": "GET", "params": [{"description": "Published vending-machine slug from the pack catalog", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "500-coin-pack"}, {"description": "Positive result limit. Defaults to 20. Courtyard caps the response at 50.", "in": "query", "minimum": 1, "name": "limit", "type": "integer"}], "path": "/courtyard/packs/pulls", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "courtyard-pack-stock": {"bodyParam": null, "bodyRequired": false, "id": "courtyard-pack-stock", "method": "GET", "params": [{"description": "Published vending-machine slug", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "500-coin-pack"}], "path": "/courtyard/packs/stock", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "courtyard-packs": {"bodyParam": null, "bodyRequired": false, "id": "courtyard-packs", "method": "GET", "params": [], "path": "/courtyard/packs", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "courtyard-price-card": {"bodyParam": null, "bodyRequired": false, "id": "courtyard-price-card", "method": "GET", "params": [{"description": "Exact Price Guide category value", "in": "query", "name": "category", "required": true, "type": "string", "x-example": "pokemon"}, {"description": "Exact Price Guide set value", "in": "query", "name": "set", "required": true, "type": "string", "x-example": "charizard-vstar-vs-rayquaza-vmax-s0-japanese"}, {"description": "Exact card value from the set or search result link", "in": "query", "name": "card", "required": true, "type": "string", "x-example": "2022-charizard-vstar-vs-rayquaza-vmax-s0-japanese-charizard-vstar-charizard"}, {"description": "Exact grade value from the card's grades list", "in": "query", "name": "grade", "type": "string"}], "path": "/courtyard/prices/card", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category", "required": true, "type": "string"}, {"in": "query", "name": "set", "required": true, "type": "string"}, {"in": "query", "name": "card", "required": true, "type": "string"}, {"in": "query", "name": "grade", "type": "string"}], "security": ["ApiKeyAuth"]}, "courtyard-price-categories": {"bodyParam": null, "bodyRequired": false, "id": "courtyard-price-categories", "method": "GET", "params": [], "path": "/courtyard/prices/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "courtyard-price-category": {"bodyParam": null, "bodyRequired": false, "id": "courtyard-price-category", "method": "GET", "params": [{"description": "Exact Price Guide category value", "in": "query", "name": "category", "required": true, "type": "string", "x-example": "pokemon"}, {"description": "Exact grader value from this category page", "in": "query", "name": "grader", "type": "string"}, {"description": "Price ordering. Omit for Most traded", "enum": ["price_desc", "price_asc"], "in": "query", "name": "sort", "type": "string"}, {"description": "Results page beginning at one", "in": "query", "name": "page", "type": "integer"}], "path": "/courtyard/prices/category", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category", "required": true, "type": "string"}, {"in": "query", "name": "grader", "type": "string"}, {"enum": ["price_desc", "price_asc"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "courtyard-price-guide": {"bodyParam": null, "bodyRequired": false, "id": "courtyard-price-guide", "method": "GET", "params": [], "path": "/courtyard/prices", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "courtyard-price-search": {"bodyParam": null, "bodyRequired": false, "id": "courtyard-price-search", "method": "GET", "params": [{"description": "Card, set, or player search text, up to 100 characters", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "charizard"}, {"description": "Additional search text, up to 100 characters. Restarts at page one", "in": "query", "name": "refine", "type": "string"}, {"description": "Exact Price Guide category value from courtyard-price-categories", "in": "query", "name": "category", "type": "string"}, {"description": "Exact grader value from the graders list returned by this endpoint", "in": "query", "name": "grader", "type": "string"}, {"description": "Price guide result ordering", "enum": ["relevance", "sales_desc", "price_desc", "price_asc"], "in": "query", "name": "sort", "type": "string"}, {"description": "Results page beginning at one", "in": "query", "name": "page", "type": "integer"}], "path": "/courtyard/prices/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "refine", "type": "string"}, {"in": "query", "name": "category", "type": "string"}, {"in": "query", "name": "grader", "type": "string"}, {"enum": ["relevance", "sales_desc", "price_desc", "price_asc"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "courtyard-price-set": {"bodyParam": null, "bodyRequired": false, "id": "courtyard-price-set", "method": "GET", "params": [{"description": "Exact Price Guide category value", "in": "query", "name": "category", "required": true, "type": "string", "x-example": "pokemon"}, {"description": "Exact set value from the category's set directory", "in": "query", "name": "set", "required": true, "type": "string", "x-example": "charizard-vstar-vs-rayquaza-vmax-s0-japanese"}, {"description": "Exact grader value from this set page", "in": "query", "name": "grader", "type": "string"}, {"description": "Set card ordering. Omit for card number", "enum": ["value", "traded"], "in": "query", "name": "sort", "type": "string"}, {"description": "Results page beginning at one", "in": "query", "name": "page", "type": "integer"}], "path": "/courtyard/prices/set", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category", "required": true, "type": "string"}, {"in": "query", "name": "set", "required": true, "type": "string"}, {"in": "query", "name": "grader", "type": "string"}, {"enum": ["value", "traded"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "courtyard-price-sets": {"bodyParam": null, "bodyRequired": false, "id": "courtyard-price-sets", "method": "GET", "params": [{"description": "Exact Price Guide category value", "in": "query", "name": "category", "required": true, "type": "string", "x-example": "pokemon"}, {"description": "Results page beginning at one", "in": "query", "name": "page", "type": "integer"}], "path": "/courtyard/prices/sets", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "courtyard-recent-pulls": {"bodyParam": null, "bodyRequired": false, "id": "courtyard-recent-pulls", "method": "GET", "params": [{"description": "Pull records to request. Omit for 25. Explicit values use native source behavior.", "in": "query", "name": "limit", "type": "integer"}, {"description": "Optional low-quality image placeholder metadata", "enum": ["lqip"], "in": "query", "name": "image_metadata", "type": "string"}, {"collectionFormat": "multi", "description": "Repeat with exact pack IDs from courtyard-pack-catalog", "in": "query", "items": {"type": "string"}, "name": "vending_machine_ids", "type": "array"}], "path": "/courtyard/pulls/recent", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"enum": ["lqip"], "in": "query", "name": "image_metadata", "type": "string"}, {"collectionFormat": "multi", "in": "query", "name": "vending_machine_ids", "type": "array"}], "security": ["ApiKeyAuth"]}, "courtyard-recently-listed": {"bodyParam": null, "bodyRequired": false, "id": "courtyard-recently-listed", "method": "GET", "params": [{"description": "Result limit. The source defaults to 15 for omitted or nonpositive values and caps results at 50.", "in": "query", "name": "limit", "type": "integer"}], "path": "/courtyard/marketplace/recently-listed", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "courtyard-transaction": {"bodyParam": null, "bodyRequired": false, "id": "courtyard-transaction", "method": "GET", "params": [{"description": "Native 0x-prefixed 32-byte hexadecimal transaction hash", "in": "query", "name": "tx_hash", "required": true, "type": "string", "x-example": "0xf49a672f8d1c22b1413f25636eeea2a541e884e4c0bc0e3d64f2d4635486b293"}], "path": "/courtyard/marketplace/transactions/lookup", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "tx_hash", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "courtyard-user": {"bodyParam": null, "bodyRequired": false, "id": "courtyard-user", "method": "GET", "params": [{"description": "Courtyard username (case-insensitive), account UUID, or 0x wallet address", "in": "query", "name": "user", "required": true, "type": "string", "x-example": "cococards96"}, {"description": "Holdings wallet scope", "enum": ["internal", "external", "both"], "in": "query", "name": "wallet_type", "type": "string"}, {"description": "Zero-based holdings row offset", "in": "query", "minimum": 0, "name": "offset", "type": "integer"}, {"description": "Holdings row limit. Zero uses source behavior.", "in": "query", "minimum": 0, "name": "limit", "type": "integer"}], "path": "/courtyard/user", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "user", "required": true, "type": "string"}, {"enum": ["internal", "external", "both"], "in": "query", "name": "wallet_type", "type": "string"}, {"in": "query", "name": "offset", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["courtyard-activity", "courtyard-asset", "courtyard-asset-estimate", "courtyard-asset-transactions", "courtyard-collection-attributes", "courtyard-event", "courtyard-events", "courtyard-leaderboard", "courtyard-market", "courtyard-market-facet-values", "courtyard-market-search", "courtyard-ownership", "courtyard-pack", "courtyard-pack-catalog", "courtyard-pack-pulls", "courtyard-pack-stock", "courtyard-packs", "courtyard-price-card", "courtyard-price-categories", "courtyard-price-category", "courtyard-price-guide", "courtyard-price-search", "courtyard-price-set", "courtyard-price-sets", "courtyard-recent-pulls", "courtyard-recently-listed", "courtyard-transaction", "courtyard-user"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-courtyard-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('asset') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('courtyard-asset', params, response_type: response_type)
      end
      define_method('asset_estimate') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('courtyard-asset-estimate', params, response_type: response_type)
      end
      define_method('asset_transactions') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('courtyard-asset-transactions', params, response_type: response_type)
      end
      define_method('ownership') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('courtyard-ownership', params, response_type: response_type)
      end
      define_method('collection_attributes') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('courtyard-collection-attributes', params, response_type: response_type)
      end
      define_method('events') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('courtyard-events', params, response_type: response_type)
      end
      define_method('event') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('courtyard-event', params, response_type: response_type)
      end
      define_method('leaderboard') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('courtyard-leaderboard', params, response_type: response_type)
      end
      define_method('market') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('courtyard-market', params, response_type: response_type)
      end
      define_method('activity') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('courtyard-activity', params, response_type: response_type)
      end
      define_method('market_facet_values') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('courtyard-market-facet-values', params, response_type: response_type)
      end
      define_method('recently_listed') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('courtyard-recently-listed', params, response_type: response_type)
      end
      define_method('market_search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('courtyard-market-search', params, response_type: response_type)
      end
      define_method('transaction') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('courtyard-transaction', params, response_type: response_type)
      end
      define_method('packs') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('courtyard-packs', params, response_type: response_type)
      end
      define_method('pack_catalog') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('courtyard-pack-catalog', params, response_type: response_type)
      end
      define_method('pack') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('courtyard-pack', params, response_type: response_type)
      end
      define_method('pack_pulls') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('courtyard-pack-pulls', params, response_type: response_type)
      end
      define_method('pack_stock') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('courtyard-pack-stock', params, response_type: response_type)
      end
      define_method('price_guide') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('courtyard-price-guide', params, response_type: response_type)
      end
      define_method('price_card') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('courtyard-price-card', params, response_type: response_type)
      end
      define_method('price_categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('courtyard-price-categories', params, response_type: response_type)
      end
      define_method('price_category') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('courtyard-price-category', params, response_type: response_type)
      end
      define_method('price_search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('courtyard-price-search', params, response_type: response_type)
      end
      define_method('price_set') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('courtyard-price-set', params, response_type: response_type)
      end
      define_method('price_sets') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('courtyard-price-sets', params, response_type: response_type)
      end
      define_method('recent_pulls') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('courtyard-recent-pulls', params, response_type: response_type)
      end
      define_method('user') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('courtyard-user', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
