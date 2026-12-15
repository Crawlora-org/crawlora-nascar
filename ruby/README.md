# Crawlora NASCAR API client for Ruby (`crawlora-nascar`)

This Ruby gem calls Crawlora's hosted NASCAR API at `https://api.crawlora.net/api/v1`. It exposes 18 endpoints covering race schedules, tracks, weekend results, driver standings, and lap data; it does not call or scrape NASCAR directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=nascar-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=nascar-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=nascar-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=nascar-ruby-pricing)

## Install

```ruby
gem "crawlora-nascar"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=nascar-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=nascar-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/nascar"

client = Crawlora::Nascar::Client.new
result = client.request("nascar-tracks", JSON.parse("{}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 18 API operations.

```ruby
client = Crawlora::Nascar::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported NASCAR API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-nascar/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=nascar-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=nascar-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-nascar) for account setup, the API operation reference, and release history.
