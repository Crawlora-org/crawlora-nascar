# Crawlora NASCAR API client for Java

The official Java client for Crawlora's hosted NASCAR API. It exposes 18 endpoints covering race schedules, tracks, weekend results, driver standings, and lap data. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=nascar-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=nascar-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=nascar-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=nascar-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-nascar</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=nascar-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=nascar-java-console) to get an API key.

```java
import net.crawlora.nascar.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.tracks(Map.of());
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported NASCAR API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-nascar/blob/main/docs/usage.md) also lists parameters and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/nascar/live-feed` | `nascar-live-feed` | Get NASCAR’s latest published global session feed |
| `GET` | `/nascar/live-points` | `nascar-live-points` | Get NASCAR live projected points |
| `GET` | `/nascar/race/{season}/{series}/{race}/lap-averages` | `nascar-lap-averages` | Get NASCAR practice lap averages for a race weekend |
| `GET` | `/nascar/race/{season}/{series}/{race}/lap-notes` | `nascar-lap-notes` | Get NASCAR lap-by-lap race notes |
| `GET` | `/nascar/race/{season}/{series}/{race}/lap-times` | `nascar-lap-times` | Get NASCAR lap-by-lap times for a race |
| `GET` | `/nascar/race/{season}/{series}/{race}/live-feed` | `nascar-race-live-feed` | Get a NASCAR race's last published session snapshot |
| `GET` | `/nascar/race/{season}/{series}/{race}/loop-data` | `nascar-loop-data` | Get NASCAR loop data (advanced driver stats) for a race |
| `GET` | `/nascar/race/{season}/{series}/{race}/pit-stops` | `nascar-pit-stops` | Get NASCAR pit stops for a race |
| `GET` | `/nascar/races` | `nascar-races` | Get the current-season NASCAR race feed |
| `GET` | `/nascar/races/{season}` | `nascar-season-races` | Get a NASCAR season race feed |
| `GET` | `/nascar/schedule/{season}/{series}` | `nascar-schedule` | Get the NASCAR session schedule for a season and series |
| `GET` | `/nascar/series` | `nascar-series` | Discover NASCAR source series IDs |
| `GET` | `/nascar/standings/drivers/{series}` | `nascar-driver-standings` | Get NASCAR driver championship standings |
| `GET` | `/nascar/standings/final-drivers/{season}/{series}` | `nascar-final-driver-standings` | Get NASCAR driver points for a past or current season |
| `GET` | `/nascar/standings/manufacturers/{season}/{series}` | `nascar-manufacturer-standings` | Get NASCAR manufacturer standings for a season |
| `GET` | `/nascar/standings/owners/{season}/{series}` | `nascar-owner-standings` | Get NASCAR owner (car) standings for a season |
| `GET` | `/nascar/tracks` | `nascar-tracks` | Get the NASCAR track catalog |
| `GET` | `/nascar/weekend/{season}/{series}/{race}` | `nascar-race-weekend` | Get NASCAR race-weekend results and sessions |

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=nascar-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-nascar)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=nascar-java-api-docs)
