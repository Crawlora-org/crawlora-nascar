# crawlora-nascar — NASCAR API client for Python

Python client for Crawlora's hosted NASCAR API. It exposes 18 API endpoints covering race schedules, tracks, weekend results, driver standings, and lap data. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=nascar-python-homepage); the package does not run a browser or scrape
NASCAR locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
NASCAR or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=nascar-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=nascar-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=nascar-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=nascar-python-pricing)

## Install

```sh
python -m pip install crawlora-nascar
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=nascar-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=nascar-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_nascar import NASCARClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with NASCARClient(api_key=api_key) as client:
    result_1 = client.tracks()
    print(result_1)
    result_2 = client.season_races(season=2025)
    print(result_2)
```

The package also exports `Client` as an alias for `NASCARClient`. Operation
methods are available directly in snake_case and through the `nascar`
group. The async package client is `AsyncNASCARClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-nascar/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-nascar/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_nascar import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.tracks()
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-nascar/blob/main/examples/python.py) for a complete usage example.

## Supported NASCAR API endpoints

This package exposes every route below through direct snake_case methods and the `nascar` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-nascar/blob/main/docs/usage.md) for complete input details.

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

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
