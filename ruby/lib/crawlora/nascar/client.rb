require "json"
require "net/http"
require "uri"

module Crawlora
  module Nascar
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
      {"nascar-driver-standings": {"bodyParam": null, "bodyRequired": false, "id": "nascar-driver-standings", "method": "GET", "params": [{"description": "Source series ID from series discovery (current season)", "in": "path", "name": "series", "required": true, "type": "integer"}], "path": "/nascar/standings/drivers/{series}", "pathParams": ["series"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "nascar-final-driver-standings": {"bodyParam": null, "bodyRequired": false, "id": "nascar-final-driver-standings", "method": "GET", "params": [{"description": "Four-digit native season", "in": "path", "name": "season", "required": true, "type": "integer"}, {"description": "Source series ID from series discovery", "in": "path", "name": "series", "required": true, "type": "integer"}], "path": "/nascar/standings/final-drivers/{season}/{series}", "pathParams": ["season", "series"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "nascar-lap-averages": {"bodyParam": null, "bodyRequired": false, "id": "nascar-lap-averages", "method": "GET", "params": [{"description": "Four-digit native season", "in": "path", "name": "season", "required": true, "type": "integer"}, {"description": "Source series ID from series discovery", "in": "path", "name": "series", "required": true, "type": "integer"}, {"description": "Source race ID from the selected season and series", "in": "path", "name": "race", "required": true, "type": "integer"}], "path": "/nascar/race/{season}/{series}/{race}/lap-averages", "pathParams": ["season", "series", "race"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "nascar-lap-notes": {"bodyParam": null, "bodyRequired": false, "id": "nascar-lap-notes", "method": "GET", "params": [{"description": "Four-digit native season", "in": "path", "name": "season", "required": true, "type": "integer"}, {"description": "Source series ID from series discovery", "in": "path", "name": "series", "required": true, "type": "integer"}, {"description": "Source race ID from the selected season and series", "in": "path", "name": "race", "required": true, "type": "integer"}], "path": "/nascar/race/{season}/{series}/{race}/lap-notes", "pathParams": ["season", "series", "race"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "nascar-lap-times": {"bodyParam": null, "bodyRequired": false, "id": "nascar-lap-times", "method": "GET", "params": [{"description": "Four-digit native season", "in": "path", "name": "season", "required": true, "type": "integer"}, {"description": "Source series ID from series discovery", "in": "path", "name": "series", "required": true, "type": "integer"}, {"description": "Source race ID from the selected season and series", "in": "path", "name": "race", "required": true, "type": "integer"}, {"description": "Optional NASCAR driver id (NASCARDriverID) to keep one car's laps", "in": "query", "name": "driver_id", "type": "integer"}], "path": "/nascar/race/{season}/{series}/{race}/lap-times", "pathParams": ["season", "series", "race"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "driver_id", "type": "integer"}], "security": ["ApiKeyAuth"]}, "nascar-live-feed": {"bodyParam": null, "bodyRequired": false, "id": "nascar-live-feed", "method": "GET", "params": [], "path": "/nascar/live-feed", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "nascar-live-points": {"bodyParam": null, "bodyRequired": false, "id": "nascar-live-points", "method": "GET", "params": [], "path": "/nascar/live-points", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "nascar-loop-data": {"bodyParam": null, "bodyRequired": false, "id": "nascar-loop-data", "method": "GET", "params": [{"description": "Four-digit native season", "in": "path", "name": "season", "required": true, "type": "integer"}, {"description": "Source series ID from series discovery", "in": "path", "name": "series", "required": true, "type": "integer"}, {"description": "Source race ID from the selected season and series", "in": "path", "name": "race", "required": true, "type": "integer"}], "path": "/nascar/race/{season}/{series}/{race}/loop-data", "pathParams": ["season", "series", "race"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "nascar-manufacturer-standings": {"bodyParam": null, "bodyRequired": false, "id": "nascar-manufacturer-standings", "method": "GET", "params": [{"description": "Four-digit native season", "in": "path", "name": "season", "required": true, "type": "integer"}, {"description": "Source series ID from series discovery", "in": "path", "name": "series", "required": true, "type": "integer"}], "path": "/nascar/standings/manufacturers/{season}/{series}", "pathParams": ["season", "series"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "nascar-owner-standings": {"bodyParam": null, "bodyRequired": false, "id": "nascar-owner-standings", "method": "GET", "params": [{"description": "Four-digit native season", "in": "path", "name": "season", "required": true, "type": "integer"}, {"description": "Source series ID from series discovery", "in": "path", "name": "series", "required": true, "type": "integer"}], "path": "/nascar/standings/owners/{season}/{series}", "pathParams": ["season", "series"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "nascar-pit-stops": {"bodyParam": null, "bodyRequired": false, "id": "nascar-pit-stops", "method": "GET", "params": [{"description": "Four-digit native season", "in": "path", "name": "season", "required": true, "type": "integer"}, {"description": "Source series ID from series discovery", "in": "path", "name": "series", "required": true, "type": "integer"}, {"description": "Source race ID from the selected season and series", "in": "path", "name": "race", "required": true, "type": "integer"}], "path": "/nascar/race/{season}/{series}/{race}/pit-stops", "pathParams": ["season", "series", "race"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "nascar-race-live-feed": {"bodyParam": null, "bodyRequired": false, "id": "nascar-race-live-feed", "method": "GET", "params": [{"description": "Four-digit native season", "in": "path", "name": "season", "required": true, "type": "integer"}, {"description": "Source series ID from series discovery", "in": "path", "name": "series", "required": true, "type": "integer"}, {"description": "Source race ID from the selected season and series", "in": "path", "name": "race", "required": true, "type": "integer"}], "path": "/nascar/race/{season}/{series}/{race}/live-feed", "pathParams": ["season", "series", "race"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "nascar-race-weekend": {"bodyParam": null, "bodyRequired": false, "id": "nascar-race-weekend", "method": "GET", "params": [{"description": "Four-digit native season", "in": "path", "name": "season", "required": true, "type": "integer"}, {"description": "Source series ID from series/race discovery", "in": "path", "name": "series", "required": true, "type": "integer"}, {"description": "Source race ID from selected season and series", "in": "path", "name": "race", "required": true, "type": "integer"}], "path": "/nascar/weekend/{season}/{series}/{race}", "pathParams": ["season", "series", "race"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "nascar-races": {"bodyParam": null, "bodyRequired": false, "id": "nascar-races", "method": "GET", "params": [], "path": "/nascar/races", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "nascar-schedule": {"bodyParam": null, "bodyRequired": false, "id": "nascar-schedule", "method": "GET", "params": [{"description": "Four-digit native season", "in": "path", "name": "season", "required": true, "type": "integer"}, {"description": "Source series ID from series discovery", "in": "path", "name": "series", "required": true, "type": "integer"}], "path": "/nascar/schedule/{season}/{series}", "pathParams": ["season", "series"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "nascar-season-races": {"bodyParam": null, "bodyRequired": false, "id": "nascar-season-races", "method": "GET", "params": [{"description": "Four-digit native season year", "in": "path", "name": "season", "required": true, "type": "integer"}], "path": "/nascar/races/{season}", "pathParams": ["season"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "nascar-series": {"bodyParam": null, "bodyRequired": false, "id": "nascar-series", "method": "GET", "params": [{"description": "Published native season; omission uses current UTC year", "in": "query", "name": "season", "type": "integer"}], "path": "/nascar/series", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season", "type": "integer"}], "security": ["ApiKeyAuth"]}, "nascar-tracks": {"bodyParam": null, "bodyRequired": false, "id": "nascar-tracks", "method": "GET", "params": [], "path": "/nascar/tracks", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["nascar-driver-standings", "nascar-final-driver-standings", "nascar-lap-averages", "nascar-lap-notes", "nascar-lap-times", "nascar-live-feed", "nascar-live-points", "nascar-loop-data", "nascar-manufacturer-standings", "nascar-owner-standings", "nascar-pit-stops", "nascar-race-live-feed", "nascar-race-weekend", "nascar-races", "nascar-schedule", "nascar-season-races", "nascar-series", "nascar-tracks"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-nascar-ruby/0.1.0", transport: nil)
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

            define_method('live_feed') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('nascar-live-feed', params, response_type: response_type)
      end
      define_method('live_points') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('nascar-live-points', params, response_type: response_type)
      end
      define_method('lap_averages') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('nascar-lap-averages', params, response_type: response_type)
      end
      define_method('lap_notes') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('nascar-lap-notes', params, response_type: response_type)
      end
      define_method('lap_times') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('nascar-lap-times', params, response_type: response_type)
      end
      define_method('race_live_feed') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('nascar-race-live-feed', params, response_type: response_type)
      end
      define_method('loop_data') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('nascar-loop-data', params, response_type: response_type)
      end
      define_method('pit_stops') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('nascar-pit-stops', params, response_type: response_type)
      end
      define_method('races') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('nascar-races', params, response_type: response_type)
      end
      define_method('season_races') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('nascar-season-races', params, response_type: response_type)
      end
      define_method('schedule') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('nascar-schedule', params, response_type: response_type)
      end
      define_method('series') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('nascar-series', params, response_type: response_type)
      end
      define_method('driver_standings') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('nascar-driver-standings', params, response_type: response_type)
      end
      define_method('final_driver_standings') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('nascar-final-driver-standings', params, response_type: response_type)
      end
      define_method('manufacturer_standings') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('nascar-manufacturer-standings', params, response_type: response_type)
      end
      define_method('owner_standings') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('nascar-owner-standings', params, response_type: response_type)
      end
      define_method('tracks') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('nascar-tracks', params, response_type: response_type)
      end
      define_method('race_weekend') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('nascar-race-weekend', params, response_type: response_type)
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
