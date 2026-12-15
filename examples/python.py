import os

from crawlora_nascar import NASCARClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with NASCARClient(api_key=api_key) as client:
    tracks = client.tracks()
    print('tracks', tracks)
    season_races = client.season_races(season=2025)
    print('season_races', season_races)
