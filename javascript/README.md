# @crawlora-org/nascar — NASCAR API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted NASCAR API.
It exposes 18 API endpoints for race schedules, tracks, weekend results, driver standings, and lap data through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=nascar-javascript-homepage). It does not run a browser or scrape NASCAR locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by NASCAR or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=nascar-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=nascar-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=nascar-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=nascar-javascript-pricing)

## Install

```sh
npm install @crawlora-org/nascar
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=nascar-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=nascar-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { NASCARClient } from "@crawlora-org/nascar";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new NASCARClient({ apiKey });
const result1 = await client.tracks({});
console.log(result1);
const result2 = await client.seasonRaces({ season: 2025 });
console.log(result2);
```

The client also exports `Client` as an alias for `NASCARClient`. Operation
methods are available directly in camelCase and through the `nascar`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-nascar/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-nascar/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported NASCAR API endpoints

This package exposes each route below as a direct method and through the `nascar` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-nascar/blob/main/docs/usage.md) for complete input details.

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

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
