# Crawlora NASCAR Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `18`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| nascar | `nascar.live_feed` | `nascar-live-feed` | `GET /nascar/live-feed` | none | `ApiKeyAuth` | `NascarLiveFeedResponse` |  |
| nascar | `nascar.live_points` | `nascar-live-points` | `GET /nascar/live-points` | none | `ApiKeyAuth` | `NascarLivePointsResponse` |  |
| nascar | `nascar.lap_averages` | `nascar-lap-averages` | `GET /nascar/race/{season}/{series}/{race}/lap-averages` | `season` (path i64 required)<br>`series` (path i64 required)<br>`race` (path i64 required) | `ApiKeyAuth` | `NascarLapAveragesResponse` |  |
| nascar | `nascar.lap_notes` | `nascar-lap-notes` | `GET /nascar/race/{season}/{series}/{race}/lap-notes` | `season` (path i64 required)<br>`series` (path i64 required)<br>`race` (path i64 required) | `ApiKeyAuth` | `NascarLapNotesResponse` |  |
| nascar | `nascar.lap_times` | `nascar-lap-times` | `GET /nascar/race/{season}/{series}/{race}/lap-times` | `season` (path i64 required)<br>`series` (path i64 required)<br>`race` (path i64 required)<br>`driver_id` (query i64) | `ApiKeyAuth` | `NascarLapTimesResponse` |  |
| nascar | `nascar.race_live_feed` | `nascar-race-live-feed` | `GET /nascar/race/{season}/{series}/{race}/live-feed` | `season` (path i64 required)<br>`series` (path i64 required)<br>`race` (path i64 required) | `ApiKeyAuth` | `NascarRaceLiveFeedResponse` |  |
| nascar | `nascar.loop_data` | `nascar-loop-data` | `GET /nascar/race/{season}/{series}/{race}/loop-data` | `season` (path i64 required)<br>`series` (path i64 required)<br>`race` (path i64 required) | `ApiKeyAuth` | `NascarLoopDataResponse` |  |
| nascar | `nascar.pit_stops` | `nascar-pit-stops` | `GET /nascar/race/{season}/{series}/{race}/pit-stops` | `season` (path i64 required)<br>`series` (path i64 required)<br>`race` (path i64 required) | `ApiKeyAuth` | `NascarPitStopsResponse` |  |
| nascar | `nascar.races` | `nascar-races` | `GET /nascar/races` | none | `ApiKeyAuth` | `NascarRacesResponse` |  |
| nascar | `nascar.season_races` | `nascar-season-races` | `GET /nascar/races/{season}` | `season` (path i64 required) | `ApiKeyAuth` | `NascarSeasonRacesResponse` |  |
| nascar | `nascar.schedule` | `nascar-schedule` | `GET /nascar/schedule/{season}/{series}` | `season` (path i64 required)<br>`series` (path i64 required) | `ApiKeyAuth` | `NascarScheduleResponse` |  |
| nascar | `nascar.series` | `nascar-series` | `GET /nascar/series` | `season` (query i64) | `ApiKeyAuth` | `NascarSeriesResponse` |  |
| nascar | `nascar.driver_standings` | `nascar-driver-standings` | `GET /nascar/standings/drivers/{series}` | `series` (path i64 required) | `ApiKeyAuth` | `NascarDriverStandingsResponse` |  |
| nascar | `nascar.final_driver_standings` | `nascar-final-driver-standings` | `GET /nascar/standings/final-drivers/{season}/{series}` | `season` (path i64 required)<br>`series` (path i64 required) | `ApiKeyAuth` | `NascarFinalDriverStandingsResponse` |  |
| nascar | `nascar.manufacturer_standings` | `nascar-manufacturer-standings` | `GET /nascar/standings/manufacturers/{season}/{series}` | `season` (path i64 required)<br>`series` (path i64 required) | `ApiKeyAuth` | `NascarManufacturerStandingsResponse` |  |
| nascar | `nascar.owner_standings` | `nascar-owner-standings` | `GET /nascar/standings/owners/{season}/{series}` | `season` (path i64 required)<br>`series` (path i64 required) | `ApiKeyAuth` | `NascarOwnerStandingsResponse` |  |
| nascar | `nascar.tracks` | `nascar-tracks` | `GET /nascar/tracks` | none | `ApiKeyAuth` | `NascarTracksResponse` |  |
| nascar | `nascar.race_weekend` | `nascar-race-weekend` | `GET /nascar/weekend/{season}/{series}/{race}` | `season` (path i64 required)<br>`series` (path i64 required)<br>`race` (path i64 required) | `ApiKeyAuth` | `NascarRaceWeekendResponse` |  |
