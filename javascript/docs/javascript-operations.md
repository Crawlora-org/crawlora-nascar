# Crawlora NASCAR JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `18`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| nascar | `nascar.liveFeed` | `nascar-live-feed` | `GET /nascar/live-feed` | none | `ApiKeyAuth` | `NascarLiveFeedResponse` |  |
| nascar | `nascar.livePoints` | `nascar-live-points` | `GET /nascar/live-points` | none | `ApiKeyAuth` | `NascarLivePointsResponse` |  |
| nascar | `nascar.lapAverages` | `nascar-lap-averages` | `GET /nascar/race/{season}/{series}/{race}/lap-averages` | `season` (path number required)<br>`series` (path number required)<br>`race` (path number required) | `ApiKeyAuth` | `NascarLapAveragesResponse` |  |
| nascar | `nascar.lapNotes` | `nascar-lap-notes` | `GET /nascar/race/{season}/{series}/{race}/lap-notes` | `season` (path number required)<br>`series` (path number required)<br>`race` (path number required) | `ApiKeyAuth` | `NascarLapNotesResponse` |  |
| nascar | `nascar.lapTimes` | `nascar-lap-times` | `GET /nascar/race/{season}/{series}/{race}/lap-times` | `season` (path number required)<br>`series` (path number required)<br>`race` (path number required)<br>`driver_id` (query number) | `ApiKeyAuth` | `NascarLapTimesResponse` |  |
| nascar | `nascar.raceLiveFeed` | `nascar-race-live-feed` | `GET /nascar/race/{season}/{series}/{race}/live-feed` | `season` (path number required)<br>`series` (path number required)<br>`race` (path number required) | `ApiKeyAuth` | `NascarRaceLiveFeedResponse` |  |
| nascar | `nascar.loopData` | `nascar-loop-data` | `GET /nascar/race/{season}/{series}/{race}/loop-data` | `season` (path number required)<br>`series` (path number required)<br>`race` (path number required) | `ApiKeyAuth` | `NascarLoopDataResponse` |  |
| nascar | `nascar.pitStops` | `nascar-pit-stops` | `GET /nascar/race/{season}/{series}/{race}/pit-stops` | `season` (path number required)<br>`series` (path number required)<br>`race` (path number required) | `ApiKeyAuth` | `NascarPitStopsResponse` |  |
| nascar | `nascar.races` | `nascar-races` | `GET /nascar/races` | none | `ApiKeyAuth` | `NascarRacesResponse` |  |
| nascar | `nascar.seasonRaces` | `nascar-season-races` | `GET /nascar/races/{season}` | `season` (path number required) | `ApiKeyAuth` | `NascarSeasonRacesResponse` |  |
| nascar | `nascar.schedule` | `nascar-schedule` | `GET /nascar/schedule/{season}/{series}` | `season` (path number required)<br>`series` (path number required) | `ApiKeyAuth` | `NascarScheduleResponse` |  |
| nascar | `nascar.series` | `nascar-series` | `GET /nascar/series` | `season` (query number) | `ApiKeyAuth` | `NascarSeriesResponse` |  |
| nascar | `nascar.driverStandings` | `nascar-driver-standings` | `GET /nascar/standings/drivers/{series}` | `series` (path number required) | `ApiKeyAuth` | `NascarDriverStandingsResponse` |  |
| nascar | `nascar.finalDriverStandings` | `nascar-final-driver-standings` | `GET /nascar/standings/final-drivers/{season}/{series}` | `season` (path number required)<br>`series` (path number required) | `ApiKeyAuth` | `NascarFinalDriverStandingsResponse` |  |
| nascar | `nascar.manufacturerStandings` | `nascar-manufacturer-standings` | `GET /nascar/standings/manufacturers/{season}/{series}` | `season` (path number required)<br>`series` (path number required) | `ApiKeyAuth` | `NascarManufacturerStandingsResponse` |  |
| nascar | `nascar.ownerStandings` | `nascar-owner-standings` | `GET /nascar/standings/owners/{season}/{series}` | `season` (path number required)<br>`series` (path number required) | `ApiKeyAuth` | `NascarOwnerStandingsResponse` |  |
| nascar | `nascar.tracks` | `nascar-tracks` | `GET /nascar/tracks` | none | `ApiKeyAuth` | `NascarTracksResponse` |  |
| nascar | `nascar.raceWeekend` | `nascar-race-weekend` | `GET /nascar/weekend/{season}/{series}/{race}` | `season` (path number required)<br>`series` (path number required)<br>`race` (path number required) | `ApiKeyAuth` | `NascarRaceWeekendResponse` |  |
