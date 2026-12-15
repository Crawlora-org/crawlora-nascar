# NASCAR API endpoint reference and client usage

This reference lists all 18 public NASCAR API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/nascar`, `crawlora-nascar`, and `crawlora-nascar` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape NASCAR locally; Crawlora is independent from and not endorsed by NASCAR or its owners.

The package tracks the public API contract revision `sha256:48caf3cf2be3378a752f3cc30b3f135815b844ed2c85451947e033dbfd3fe7cd` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `nascar`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `driverStandings` | `driver_standings` | `nascar.driver_standings` | `GET /nascar/standings/drivers/{series}` | `series` (path, required) | Get NASCAR driver championship standings |
| `finalDriverStandings` | `final_driver_standings` | `nascar.final_driver_standings` | `GET /nascar/standings/final-drivers/{season}/{series}` | `season` (path, required), `series` (path, required) | Get NASCAR driver points for a past or current season |
| `lapAverages` | `lap_averages` | `nascar.lap_averages` | `GET /nascar/race/{season}/{series}/{race}/lap-averages` | `season` (path, required), `series` (path, required), `race` (path, required) | Get NASCAR practice lap averages for a race weekend |
| `lapNotes` | `lap_notes` | `nascar.lap_notes` | `GET /nascar/race/{season}/{series}/{race}/lap-notes` | `season` (path, required), `series` (path, required), `race` (path, required) | Get NASCAR lap-by-lap race notes |
| `lapTimes` | `lap_times` | `nascar.lap_times` | `GET /nascar/race/{season}/{series}/{race}/lap-times` | `season` (path, required), `series` (path, required), `race` (path, required), `driver_id` (query, optional) | Get NASCAR lap-by-lap times for a race |
| `liveFeed` | `live_feed` | `nascar.live_feed` | `GET /nascar/live-feed` | — | Get NASCAR’s latest published global session feed |
| `livePoints` | `live_points` | `nascar.live_points` | `GET /nascar/live-points` | — | Get NASCAR live projected points |
| `loopData` | `loop_data` | `nascar.loop_data` | `GET /nascar/race/{season}/{series}/{race}/loop-data` | `season` (path, required), `series` (path, required), `race` (path, required) | Get NASCAR loop data (advanced driver stats) for a race |
| `manufacturerStandings` | `manufacturer_standings` | `nascar.manufacturer_standings` | `GET /nascar/standings/manufacturers/{season}/{series}` | `season` (path, required), `series` (path, required) | Get NASCAR manufacturer standings for a season |
| `ownerStandings` | `owner_standings` | `nascar.owner_standings` | `GET /nascar/standings/owners/{season}/{series}` | `season` (path, required), `series` (path, required) | Get NASCAR owner (car) standings for a season |
| `pitStops` | `pit_stops` | `nascar.pit_stops` | `GET /nascar/race/{season}/{series}/{race}/pit-stops` | `season` (path, required), `series` (path, required), `race` (path, required) | Get NASCAR pit stops for a race |
| `raceLiveFeed` | `race_live_feed` | `nascar.race_live_feed` | `GET /nascar/race/{season}/{series}/{race}/live-feed` | `season` (path, required), `series` (path, required), `race` (path, required) | Get a NASCAR race's last published session snapshot |
| `races` | `races` | `nascar.races` | `GET /nascar/races` | — | Get the current-season NASCAR race feed |
| `raceWeekend` | `race_weekend` | `nascar.race_weekend` | `GET /nascar/weekend/{season}/{series}/{race}` | `season` (path, required), `series` (path, required), `race` (path, required) | Get NASCAR race-weekend results and sessions |
| `schedule` | `schedule` | `nascar.schedule` | `GET /nascar/schedule/{season}/{series}` | `season` (path, required), `series` (path, required) | Get the NASCAR session schedule for a season and series |
| `seasonRaces` | `season_races` | `nascar.season_races` | `GET /nascar/races/{season}` | `season` (path, required) | Get a NASCAR season race feed |
| `series` | `series` | `nascar.series` | `GET /nascar/series` | `season` (query, optional) | Discover NASCAR source series IDs |
| `tracks` | `tracks` | `nascar.tracks` | `GET /nascar/tracks` | — | Get the NASCAR track catalog |

## Client forms

- JavaScript: import `NASCARClient` (also exported as `Client`) from `@crawlora-org/nascar`; use `new NASCARClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `NASCARClient` (also exported as `Client`) from `crawlora_nascar`; use `with NASCARClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncNASCARClient`, used with `async with` and `await`.
- Rust: add `crawlora-nascar` with Cargo; import `Client` and the generated operation parameter struct, then call `client.nascar.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-nascar/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
