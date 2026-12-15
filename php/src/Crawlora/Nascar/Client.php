<?php

declare(strict_types=1);

namespace Crawlora\Nascar;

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

    public const PLATFORM = 'nascar';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 18;
    public const OPERATION_IDS = ["nascar-driver-standings", "nascar-final-driver-standings", "nascar-lap-averages", "nascar-lap-notes", "nascar-lap-times", "nascar-live-feed", "nascar-live-points", "nascar-loop-data", "nascar-manufacturer-standings", "nascar-owner-standings", "nascar-pit-stops", "nascar-race-live-feed", "nascar-race-weekend", "nascar-races", "nascar-schedule", "nascar-season-races", "nascar-series", "nascar-tracks"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"nascar-driver-standings": {"bodyParam": null, "bodyRequired": false, "id": "nascar-driver-standings", "method": "GET", "params": [{"description": "Source series ID from series discovery (current season)", "in": "path", "name": "series", "required": true, "type": "integer"}], "path": "/nascar/standings/drivers/{series}", "pathParams": ["series"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "nascar-final-driver-standings": {"bodyParam": null, "bodyRequired": false, "id": "nascar-final-driver-standings", "method": "GET", "params": [{"description": "Four-digit native season", "in": "path", "name": "season", "required": true, "type": "integer"}, {"description": "Source series ID from series discovery", "in": "path", "name": "series", "required": true, "type": "integer"}], "path": "/nascar/standings/final-drivers/{season}/{series}", "pathParams": ["season", "series"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "nascar-lap-averages": {"bodyParam": null, "bodyRequired": false, "id": "nascar-lap-averages", "method": "GET", "params": [{"description": "Four-digit native season", "in": "path", "name": "season", "required": true, "type": "integer"}, {"description": "Source series ID from series discovery", "in": "path", "name": "series", "required": true, "type": "integer"}, {"description": "Source race ID from the selected season and series", "in": "path", "name": "race", "required": true, "type": "integer"}], "path": "/nascar/race/{season}/{series}/{race}/lap-averages", "pathParams": ["season", "series", "race"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "nascar-lap-notes": {"bodyParam": null, "bodyRequired": false, "id": "nascar-lap-notes", "method": "GET", "params": [{"description": "Four-digit native season", "in": "path", "name": "season", "required": true, "type": "integer"}, {"description": "Source series ID from series discovery", "in": "path", "name": "series", "required": true, "type": "integer"}, {"description": "Source race ID from the selected season and series", "in": "path", "name": "race", "required": true, "type": "integer"}], "path": "/nascar/race/{season}/{series}/{race}/lap-notes", "pathParams": ["season", "series", "race"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "nascar-lap-times": {"bodyParam": null, "bodyRequired": false, "id": "nascar-lap-times", "method": "GET", "params": [{"description": "Four-digit native season", "in": "path", "name": "season", "required": true, "type": "integer"}, {"description": "Source series ID from series discovery", "in": "path", "name": "series", "required": true, "type": "integer"}, {"description": "Source race ID from the selected season and series", "in": "path", "name": "race", "required": true, "type": "integer"}, {"description": "Optional NASCAR driver id (NASCARDriverID) to keep one car's laps", "in": "query", "name": "driver_id", "type": "integer"}], "path": "/nascar/race/{season}/{series}/{race}/lap-times", "pathParams": ["season", "series", "race"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "driver_id", "type": "integer"}], "security": ["ApiKeyAuth"]}, "nascar-live-feed": {"bodyParam": null, "bodyRequired": false, "id": "nascar-live-feed", "method": "GET", "params": [], "path": "/nascar/live-feed", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "nascar-live-points": {"bodyParam": null, "bodyRequired": false, "id": "nascar-live-points", "method": "GET", "params": [], "path": "/nascar/live-points", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "nascar-loop-data": {"bodyParam": null, "bodyRequired": false, "id": "nascar-loop-data", "method": "GET", "params": [{"description": "Four-digit native season", "in": "path", "name": "season", "required": true, "type": "integer"}, {"description": "Source series ID from series discovery", "in": "path", "name": "series", "required": true, "type": "integer"}, {"description": "Source race ID from the selected season and series", "in": "path", "name": "race", "required": true, "type": "integer"}], "path": "/nascar/race/{season}/{series}/{race}/loop-data", "pathParams": ["season", "series", "race"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "nascar-manufacturer-standings": {"bodyParam": null, "bodyRequired": false, "id": "nascar-manufacturer-standings", "method": "GET", "params": [{"description": "Four-digit native season", "in": "path", "name": "season", "required": true, "type": "integer"}, {"description": "Source series ID from series discovery", "in": "path", "name": "series", "required": true, "type": "integer"}], "path": "/nascar/standings/manufacturers/{season}/{series}", "pathParams": ["season", "series"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "nascar-owner-standings": {"bodyParam": null, "bodyRequired": false, "id": "nascar-owner-standings", "method": "GET", "params": [{"description": "Four-digit native season", "in": "path", "name": "season", "required": true, "type": "integer"}, {"description": "Source series ID from series discovery", "in": "path", "name": "series", "required": true, "type": "integer"}], "path": "/nascar/standings/owners/{season}/{series}", "pathParams": ["season", "series"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "nascar-pit-stops": {"bodyParam": null, "bodyRequired": false, "id": "nascar-pit-stops", "method": "GET", "params": [{"description": "Four-digit native season", "in": "path", "name": "season", "required": true, "type": "integer"}, {"description": "Source series ID from series discovery", "in": "path", "name": "series", "required": true, "type": "integer"}, {"description": "Source race ID from the selected season and series", "in": "path", "name": "race", "required": true, "type": "integer"}], "path": "/nascar/race/{season}/{series}/{race}/pit-stops", "pathParams": ["season", "series", "race"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "nascar-race-live-feed": {"bodyParam": null, "bodyRequired": false, "id": "nascar-race-live-feed", "method": "GET", "params": [{"description": "Four-digit native season", "in": "path", "name": "season", "required": true, "type": "integer"}, {"description": "Source series ID from series discovery", "in": "path", "name": "series", "required": true, "type": "integer"}, {"description": "Source race ID from the selected season and series", "in": "path", "name": "race", "required": true, "type": "integer"}], "path": "/nascar/race/{season}/{series}/{race}/live-feed", "pathParams": ["season", "series", "race"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "nascar-race-weekend": {"bodyParam": null, "bodyRequired": false, "id": "nascar-race-weekend", "method": "GET", "params": [{"description": "Four-digit native season", "in": "path", "name": "season", "required": true, "type": "integer"}, {"description": "Source series ID from series/race discovery", "in": "path", "name": "series", "required": true, "type": "integer"}, {"description": "Source race ID from selected season and series", "in": "path", "name": "race", "required": true, "type": "integer"}], "path": "/nascar/weekend/{season}/{series}/{race}", "pathParams": ["season", "series", "race"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "nascar-races": {"bodyParam": null, "bodyRequired": false, "id": "nascar-races", "method": "GET", "params": [], "path": "/nascar/races", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "nascar-schedule": {"bodyParam": null, "bodyRequired": false, "id": "nascar-schedule", "method": "GET", "params": [{"description": "Four-digit native season", "in": "path", "name": "season", "required": true, "type": "integer"}, {"description": "Source series ID from series discovery", "in": "path", "name": "series", "required": true, "type": "integer"}], "path": "/nascar/schedule/{season}/{series}", "pathParams": ["season", "series"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "nascar-season-races": {"bodyParam": null, "bodyRequired": false, "id": "nascar-season-races", "method": "GET", "params": [{"description": "Four-digit native season year", "in": "path", "name": "season", "required": true, "type": "integer"}], "path": "/nascar/races/{season}", "pathParams": ["season"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "nascar-series": {"bodyParam": null, "bodyRequired": false, "id": "nascar-series", "method": "GET", "params": [{"description": "Published native season; omission uses current UTC year", "in": "query", "name": "season", "type": "integer"}], "path": "/nascar/series", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season", "type": "integer"}], "security": ["ApiKeyAuth"]}, "nascar-tracks": {"bodyParam": null, "bodyRequired": false, "id": "nascar-tracks", "method": "GET", "params": [], "path": "/nascar/tracks", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}}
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
            'User-Agent: crawlora-nascar-php/0.1.0',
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

    public function live_feed(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("nascar-live-feed", $params, $responseType);
    }
    public function live_points(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("nascar-live-points", $params, $responseType);
    }
    public function lap_averages(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("nascar-lap-averages", $params, $responseType);
    }
    public function lap_notes(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("nascar-lap-notes", $params, $responseType);
    }
    public function lap_times(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("nascar-lap-times", $params, $responseType);
    }
    public function race_live_feed(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("nascar-race-live-feed", $params, $responseType);
    }
    public function loop_data(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("nascar-loop-data", $params, $responseType);
    }
    public function pit_stops(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("nascar-pit-stops", $params, $responseType);
    }
    public function races(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("nascar-races", $params, $responseType);
    }
    public function season_races(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("nascar-season-races", $params, $responseType);
    }
    public function schedule(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("nascar-schedule", $params, $responseType);
    }
    public function series(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("nascar-series", $params, $responseType);
    }
    public function driver_standings(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("nascar-driver-standings", $params, $responseType);
    }
    public function final_driver_standings(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("nascar-final-driver-standings", $params, $responseType);
    }
    public function manufacturer_standings(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("nascar-manufacturer-standings", $params, $responseType);
    }
    public function owner_standings(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("nascar-owner-standings", $params, $responseType);
    }
    public function tracks(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("nascar-tracks", $params, $responseType);
    }
    public function race_weekend(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("nascar-race-weekend", $params, $responseType);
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
