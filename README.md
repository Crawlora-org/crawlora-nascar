# NASCAR clients for Crawlora

Official Crawlora client packages for the hosted NASCAR API. Access 18 API endpoints covering race schedules, tracks, weekend results, driver standings, and lap data from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape NASCAR locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by NASCAR or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=nascar-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=nascar-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=nascar-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=nascar-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/nascar`](javascript/README.md)
- Python: [`crawlora-nascar`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-nascar`](go.mod)
- Ruby: [`crawlora-nascar`](ruby/README.md)
- Java: [`net.crawlora:crawlora-nascar:0.1.0`](java/README.md)
- PHP: [`crawlora/nascar`](php/README.md)
- Rust: [`crawlora-nascar`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=nascar-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=nascar-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=nascar-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 18 selected public NASCAR API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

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

## License

MIT. See [LICENSE](LICENSE).
