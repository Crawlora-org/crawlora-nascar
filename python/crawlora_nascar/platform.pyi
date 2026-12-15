from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelNascarResponseDoc = TypedDict('ModelNascarResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[dict[str, Any]],
    'msg': NotRequired[str],
}, total=False)

ModelNascarSeriesResponseDoc = TypedDict('ModelNascarSeriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[list[ModelNascarSeries]],
    'msg': NotRequired[str],
}, total=False)

ModelNascarSeries = TypedDict('ModelNascarSeries', {
    'series_id': NotRequired[int],
    'source_key': NotRequired[str],
}, total=False)

NascarLiveFeedResponse = ModelNascarResponseDoc
NascarLiveFeedParams = TypedDict('NascarLiveFeedParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

NascarLivePointsResponse = ModelNascarResponseDoc
NascarLivePointsParams = TypedDict('NascarLivePointsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

NascarLapAveragesResponse = ModelNascarResponseDoc
NascarLapAveragesParams = TypedDict('NascarLapAveragesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'season': Required[int],
    'series': Required[int],
    'race': Required[int],
}, total=False)

NascarLapNotesResponse = ModelNascarResponseDoc
NascarLapNotesParams = TypedDict('NascarLapNotesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'season': Required[int],
    'series': Required[int],
    'race': Required[int],
}, total=False)

NascarLapTimesResponse = ModelNascarResponseDoc
NascarLapTimesParams = TypedDict('NascarLapTimesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'season': Required[int],
    'series': Required[int],
    'race': Required[int],
    'driver_id': NotRequired[int],
}, total=False)

NascarRaceLiveFeedResponse = ModelNascarResponseDoc
NascarRaceLiveFeedParams = TypedDict('NascarRaceLiveFeedParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'season': Required[int],
    'series': Required[int],
    'race': Required[int],
}, total=False)

NascarLoopDataResponse = ModelNascarResponseDoc
NascarLoopDataParams = TypedDict('NascarLoopDataParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'season': Required[int],
    'series': Required[int],
    'race': Required[int],
}, total=False)

NascarPitStopsResponse = ModelNascarResponseDoc
NascarPitStopsParams = TypedDict('NascarPitStopsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'season': Required[int],
    'series': Required[int],
    'race': Required[int],
}, total=False)

NascarRacesResponse = ModelNascarResponseDoc
NascarRacesParams = TypedDict('NascarRacesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

NascarSeasonRacesResponse = ModelNascarResponseDoc
NascarSeasonRacesParams = TypedDict('NascarSeasonRacesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'season': Required[int],
}, total=False)

NascarScheduleResponse = ModelNascarResponseDoc
NascarScheduleParams = TypedDict('NascarScheduleParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'season': Required[int],
    'series': Required[int],
}, total=False)

NascarSeriesResponse = ModelNascarSeriesResponseDoc
NascarSeriesParams = TypedDict('NascarSeriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'season': NotRequired[int],
}, total=False)

NascarDriverStandingsResponse = ModelNascarResponseDoc
NascarDriverStandingsParams = TypedDict('NascarDriverStandingsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'series': Required[int],
}, total=False)

NascarFinalDriverStandingsResponse = ModelNascarResponseDoc
NascarFinalDriverStandingsParams = TypedDict('NascarFinalDriverStandingsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'season': Required[int],
    'series': Required[int],
}, total=False)

NascarManufacturerStandingsResponse = ModelNascarResponseDoc
NascarManufacturerStandingsParams = TypedDict('NascarManufacturerStandingsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'season': Required[int],
    'series': Required[int],
}, total=False)

NascarOwnerStandingsResponse = ModelNascarResponseDoc
NascarOwnerStandingsParams = TypedDict('NascarOwnerStandingsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'season': Required[int],
    'series': Required[int],
}, total=False)

NascarTracksResponse = ModelNascarResponseDoc
NascarTracksParams = TypedDict('NascarTracksParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

NascarRaceWeekendResponse = ModelNascarResponseDoc
NascarRaceWeekendParams = TypedDict('NascarRaceWeekendParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'season': Required[int],
    'series': Required[int],
    'race': Required[int],
}, total=False)

class NascarGroup:
    @overload
    def live_feed(self, **params: Unpack[NascarLiveFeedStreamParams]) -> BinaryIO: ...
    @overload
    def live_feed(self, **params: Unpack[NascarLiveFeedTextResponseParams]) -> str: ...
    @overload
    def live_feed(self, **params: Unpack[NascarLiveFeedDefaultParams]) -> NascarLiveFeedResponse: ...
    @overload
    def live_points(self, **params: Unpack[NascarLivePointsStreamParams]) -> BinaryIO: ...
    @overload
    def live_points(self, **params: Unpack[NascarLivePointsTextResponseParams]) -> str: ...
    @overload
    def live_points(self, **params: Unpack[NascarLivePointsDefaultParams]) -> NascarLivePointsResponse: ...
    @overload
    def lap_averages(self, **params: Unpack[NascarLapAveragesStreamParams]) -> BinaryIO: ...
    @overload
    def lap_averages(self, **params: Unpack[NascarLapAveragesTextResponseParams]) -> str: ...
    @overload
    def lap_averages(self, **params: Unpack[NascarLapAveragesDefaultParams]) -> NascarLapAveragesResponse: ...
    @overload
    def lap_notes(self, **params: Unpack[NascarLapNotesStreamParams]) -> BinaryIO: ...
    @overload
    def lap_notes(self, **params: Unpack[NascarLapNotesTextResponseParams]) -> str: ...
    @overload
    def lap_notes(self, **params: Unpack[NascarLapNotesDefaultParams]) -> NascarLapNotesResponse: ...
    @overload
    def lap_times(self, **params: Unpack[NascarLapTimesStreamParams]) -> BinaryIO: ...
    @overload
    def lap_times(self, **params: Unpack[NascarLapTimesTextResponseParams]) -> str: ...
    @overload
    def lap_times(self, **params: Unpack[NascarLapTimesDefaultParams]) -> NascarLapTimesResponse: ...
    @overload
    def race_live_feed(self, **params: Unpack[NascarRaceLiveFeedStreamParams]) -> BinaryIO: ...
    @overload
    def race_live_feed(self, **params: Unpack[NascarRaceLiveFeedTextResponseParams]) -> str: ...
    @overload
    def race_live_feed(self, **params: Unpack[NascarRaceLiveFeedDefaultParams]) -> NascarRaceLiveFeedResponse: ...
    @overload
    def loop_data(self, **params: Unpack[NascarLoopDataStreamParams]) -> BinaryIO: ...
    @overload
    def loop_data(self, **params: Unpack[NascarLoopDataTextResponseParams]) -> str: ...
    @overload
    def loop_data(self, **params: Unpack[NascarLoopDataDefaultParams]) -> NascarLoopDataResponse: ...
    @overload
    def pit_stops(self, **params: Unpack[NascarPitStopsStreamParams]) -> BinaryIO: ...
    @overload
    def pit_stops(self, **params: Unpack[NascarPitStopsTextResponseParams]) -> str: ...
    @overload
    def pit_stops(self, **params: Unpack[NascarPitStopsDefaultParams]) -> NascarPitStopsResponse: ...
    @overload
    def races(self, **params: Unpack[NascarRacesStreamParams]) -> BinaryIO: ...
    @overload
    def races(self, **params: Unpack[NascarRacesTextResponseParams]) -> str: ...
    @overload
    def races(self, **params: Unpack[NascarRacesDefaultParams]) -> NascarRacesResponse: ...
    @overload
    def season_races(self, **params: Unpack[NascarSeasonRacesStreamParams]) -> BinaryIO: ...
    @overload
    def season_races(self, **params: Unpack[NascarSeasonRacesTextResponseParams]) -> str: ...
    @overload
    def season_races(self, **params: Unpack[NascarSeasonRacesDefaultParams]) -> NascarSeasonRacesResponse: ...
    @overload
    def schedule(self, **params: Unpack[NascarScheduleStreamParams]) -> BinaryIO: ...
    @overload
    def schedule(self, **params: Unpack[NascarScheduleTextResponseParams]) -> str: ...
    @overload
    def schedule(self, **params: Unpack[NascarScheduleDefaultParams]) -> NascarScheduleResponse: ...
    @overload
    def series(self, **params: Unpack[NascarSeriesStreamParams]) -> BinaryIO: ...
    @overload
    def series(self, **params: Unpack[NascarSeriesTextResponseParams]) -> str: ...
    @overload
    def series(self, **params: Unpack[NascarSeriesDefaultParams]) -> NascarSeriesResponse: ...
    @overload
    def driver_standings(self, **params: Unpack[NascarDriverStandingsStreamParams]) -> BinaryIO: ...
    @overload
    def driver_standings(self, **params: Unpack[NascarDriverStandingsTextResponseParams]) -> str: ...
    @overload
    def driver_standings(self, **params: Unpack[NascarDriverStandingsDefaultParams]) -> NascarDriverStandingsResponse: ...
    @overload
    def final_driver_standings(self, **params: Unpack[NascarFinalDriverStandingsStreamParams]) -> BinaryIO: ...
    @overload
    def final_driver_standings(self, **params: Unpack[NascarFinalDriverStandingsTextResponseParams]) -> str: ...
    @overload
    def final_driver_standings(self, **params: Unpack[NascarFinalDriverStandingsDefaultParams]) -> NascarFinalDriverStandingsResponse: ...
    @overload
    def manufacturer_standings(self, **params: Unpack[NascarManufacturerStandingsStreamParams]) -> BinaryIO: ...
    @overload
    def manufacturer_standings(self, **params: Unpack[NascarManufacturerStandingsTextResponseParams]) -> str: ...
    @overload
    def manufacturer_standings(self, **params: Unpack[NascarManufacturerStandingsDefaultParams]) -> NascarManufacturerStandingsResponse: ...
    @overload
    def owner_standings(self, **params: Unpack[NascarOwnerStandingsStreamParams]) -> BinaryIO: ...
    @overload
    def owner_standings(self, **params: Unpack[NascarOwnerStandingsTextResponseParams]) -> str: ...
    @overload
    def owner_standings(self, **params: Unpack[NascarOwnerStandingsDefaultParams]) -> NascarOwnerStandingsResponse: ...
    @overload
    def tracks(self, **params: Unpack[NascarTracksStreamParams]) -> BinaryIO: ...
    @overload
    def tracks(self, **params: Unpack[NascarTracksTextResponseParams]) -> str: ...
    @overload
    def tracks(self, **params: Unpack[NascarTracksDefaultParams]) -> NascarTracksResponse: ...
    @overload
    def race_weekend(self, **params: Unpack[NascarRaceWeekendStreamParams]) -> BinaryIO: ...
    @overload
    def race_weekend(self, **params: Unpack[NascarRaceWeekendTextResponseParams]) -> str: ...
    @overload
    def race_weekend(self, **params: Unpack[NascarRaceWeekendDefaultParams]) -> NascarRaceWeekendResponse: ...

OperationId = Literal[
    'nascar-live-feed',
    'nascar-live-points',
    'nascar-lap-averages',
    'nascar-lap-notes',
    'nascar-lap-times',
    'nascar-race-live-feed',
    'nascar-loop-data',
    'nascar-pit-stops',
    'nascar-races',
    'nascar-season-races',
    'nascar-schedule',
    'nascar-series',
    'nascar-driver-standings',
    'nascar-final-driver-standings',
    'nascar-manufacturer-standings',
    'nascar-owner-standings',
    'nascar-tracks',
    'nascar-race-weekend',
]

class CrawloraClient:
    nascar: NascarGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['nascar-live-feed'],
        params: NascarLiveFeedParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NascarLiveFeedResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['nascar-live-points'],
        params: NascarLivePointsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NascarLivePointsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['nascar-lap-averages'],
        params: NascarLapAveragesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NascarLapAveragesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['nascar-lap-notes'],
        params: NascarLapNotesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NascarLapNotesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['nascar-lap-times'],
        params: NascarLapTimesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NascarLapTimesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['nascar-race-live-feed'],
        params: NascarRaceLiveFeedParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NascarRaceLiveFeedResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['nascar-loop-data'],
        params: NascarLoopDataParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NascarLoopDataResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['nascar-pit-stops'],
        params: NascarPitStopsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NascarPitStopsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['nascar-races'],
        params: NascarRacesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NascarRacesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['nascar-season-races'],
        params: NascarSeasonRacesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NascarSeasonRacesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['nascar-schedule'],
        params: NascarScheduleParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NascarScheduleResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['nascar-series'],
        params: NascarSeriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NascarSeriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['nascar-driver-standings'],
        params: NascarDriverStandingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NascarDriverStandingsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['nascar-final-driver-standings'],
        params: NascarFinalDriverStandingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NascarFinalDriverStandingsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['nascar-manufacturer-standings'],
        params: NascarManufacturerStandingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NascarManufacturerStandingsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['nascar-owner-standings'],
        params: NascarOwnerStandingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NascarOwnerStandingsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['nascar-tracks'],
        params: NascarTracksParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NascarTracksResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['nascar-race-weekend'],
        params: NascarRaceWeekendParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NascarRaceWeekendResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['nascar-live-feed'],
        params: NascarLiveFeedParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NascarLiveFeedResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['nascar-live-points'],
        params: NascarLivePointsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NascarLivePointsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['nascar-lap-averages'],
        params: NascarLapAveragesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NascarLapAveragesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['nascar-lap-notes'],
        params: NascarLapNotesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NascarLapNotesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['nascar-lap-times'],
        params: NascarLapTimesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NascarLapTimesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['nascar-race-live-feed'],
        params: NascarRaceLiveFeedParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NascarRaceLiveFeedResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['nascar-loop-data'],
        params: NascarLoopDataParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NascarLoopDataResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['nascar-pit-stops'],
        params: NascarPitStopsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NascarPitStopsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['nascar-races'],
        params: NascarRacesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NascarRacesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['nascar-season-races'],
        params: NascarSeasonRacesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NascarSeasonRacesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['nascar-schedule'],
        params: NascarScheduleParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NascarScheduleResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['nascar-series'],
        params: NascarSeriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NascarSeriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['nascar-driver-standings'],
        params: NascarDriverStandingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NascarDriverStandingsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['nascar-final-driver-standings'],
        params: NascarFinalDriverStandingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NascarFinalDriverStandingsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['nascar-manufacturer-standings'],
        params: NascarManufacturerStandingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NascarManufacturerStandingsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['nascar-owner-standings'],
        params: NascarOwnerStandingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NascarOwnerStandingsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['nascar-tracks'],
        params: NascarTracksParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NascarTracksResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['nascar-race-weekend'],
        params: NascarRaceWeekendParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> NascarRaceWeekendResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class NASCARClient(CrawloraClient):
    def __enter__(self) -> NASCARClient: ...
    @overload
    def live_feed(self, **params: Unpack[NascarLiveFeedStreamParams]) -> BinaryIO: ...
    @overload
    def live_feed(self, **params: Unpack[NascarLiveFeedTextResponseParams]) -> str: ...
    @overload
    def live_feed(self, **params: Unpack[NascarLiveFeedDefaultParams]) -> NascarLiveFeedResponse: ...
    @overload
    def live_points(self, **params: Unpack[NascarLivePointsStreamParams]) -> BinaryIO: ...
    @overload
    def live_points(self, **params: Unpack[NascarLivePointsTextResponseParams]) -> str: ...
    @overload
    def live_points(self, **params: Unpack[NascarLivePointsDefaultParams]) -> NascarLivePointsResponse: ...
    @overload
    def lap_averages(self, **params: Unpack[NascarLapAveragesStreamParams]) -> BinaryIO: ...
    @overload
    def lap_averages(self, **params: Unpack[NascarLapAveragesTextResponseParams]) -> str: ...
    @overload
    def lap_averages(self, **params: Unpack[NascarLapAveragesDefaultParams]) -> NascarLapAveragesResponse: ...
    @overload
    def lap_notes(self, **params: Unpack[NascarLapNotesStreamParams]) -> BinaryIO: ...
    @overload
    def lap_notes(self, **params: Unpack[NascarLapNotesTextResponseParams]) -> str: ...
    @overload
    def lap_notes(self, **params: Unpack[NascarLapNotesDefaultParams]) -> NascarLapNotesResponse: ...
    @overload
    def lap_times(self, **params: Unpack[NascarLapTimesStreamParams]) -> BinaryIO: ...
    @overload
    def lap_times(self, **params: Unpack[NascarLapTimesTextResponseParams]) -> str: ...
    @overload
    def lap_times(self, **params: Unpack[NascarLapTimesDefaultParams]) -> NascarLapTimesResponse: ...
    @overload
    def race_live_feed(self, **params: Unpack[NascarRaceLiveFeedStreamParams]) -> BinaryIO: ...
    @overload
    def race_live_feed(self, **params: Unpack[NascarRaceLiveFeedTextResponseParams]) -> str: ...
    @overload
    def race_live_feed(self, **params: Unpack[NascarRaceLiveFeedDefaultParams]) -> NascarRaceLiveFeedResponse: ...
    @overload
    def loop_data(self, **params: Unpack[NascarLoopDataStreamParams]) -> BinaryIO: ...
    @overload
    def loop_data(self, **params: Unpack[NascarLoopDataTextResponseParams]) -> str: ...
    @overload
    def loop_data(self, **params: Unpack[NascarLoopDataDefaultParams]) -> NascarLoopDataResponse: ...
    @overload
    def pit_stops(self, **params: Unpack[NascarPitStopsStreamParams]) -> BinaryIO: ...
    @overload
    def pit_stops(self, **params: Unpack[NascarPitStopsTextResponseParams]) -> str: ...
    @overload
    def pit_stops(self, **params: Unpack[NascarPitStopsDefaultParams]) -> NascarPitStopsResponse: ...
    @overload
    def races(self, **params: Unpack[NascarRacesStreamParams]) -> BinaryIO: ...
    @overload
    def races(self, **params: Unpack[NascarRacesTextResponseParams]) -> str: ...
    @overload
    def races(self, **params: Unpack[NascarRacesDefaultParams]) -> NascarRacesResponse: ...
    @overload
    def season_races(self, **params: Unpack[NascarSeasonRacesStreamParams]) -> BinaryIO: ...
    @overload
    def season_races(self, **params: Unpack[NascarSeasonRacesTextResponseParams]) -> str: ...
    @overload
    def season_races(self, **params: Unpack[NascarSeasonRacesDefaultParams]) -> NascarSeasonRacesResponse: ...
    @overload
    def schedule(self, **params: Unpack[NascarScheduleStreamParams]) -> BinaryIO: ...
    @overload
    def schedule(self, **params: Unpack[NascarScheduleTextResponseParams]) -> str: ...
    @overload
    def schedule(self, **params: Unpack[NascarScheduleDefaultParams]) -> NascarScheduleResponse: ...
    @overload
    def series(self, **params: Unpack[NascarSeriesStreamParams]) -> BinaryIO: ...
    @overload
    def series(self, **params: Unpack[NascarSeriesTextResponseParams]) -> str: ...
    @overload
    def series(self, **params: Unpack[NascarSeriesDefaultParams]) -> NascarSeriesResponse: ...
    @overload
    def driver_standings(self, **params: Unpack[NascarDriverStandingsStreamParams]) -> BinaryIO: ...
    @overload
    def driver_standings(self, **params: Unpack[NascarDriverStandingsTextResponseParams]) -> str: ...
    @overload
    def driver_standings(self, **params: Unpack[NascarDriverStandingsDefaultParams]) -> NascarDriverStandingsResponse: ...
    @overload
    def final_driver_standings(self, **params: Unpack[NascarFinalDriverStandingsStreamParams]) -> BinaryIO: ...
    @overload
    def final_driver_standings(self, **params: Unpack[NascarFinalDriverStandingsTextResponseParams]) -> str: ...
    @overload
    def final_driver_standings(self, **params: Unpack[NascarFinalDriverStandingsDefaultParams]) -> NascarFinalDriverStandingsResponse: ...
    @overload
    def manufacturer_standings(self, **params: Unpack[NascarManufacturerStandingsStreamParams]) -> BinaryIO: ...
    @overload
    def manufacturer_standings(self, **params: Unpack[NascarManufacturerStandingsTextResponseParams]) -> str: ...
    @overload
    def manufacturer_standings(self, **params: Unpack[NascarManufacturerStandingsDefaultParams]) -> NascarManufacturerStandingsResponse: ...
    @overload
    def owner_standings(self, **params: Unpack[NascarOwnerStandingsStreamParams]) -> BinaryIO: ...
    @overload
    def owner_standings(self, **params: Unpack[NascarOwnerStandingsTextResponseParams]) -> str: ...
    @overload
    def owner_standings(self, **params: Unpack[NascarOwnerStandingsDefaultParams]) -> NascarOwnerStandingsResponse: ...
    @overload
    def tracks(self, **params: Unpack[NascarTracksStreamParams]) -> BinaryIO: ...
    @overload
    def tracks(self, **params: Unpack[NascarTracksTextResponseParams]) -> str: ...
    @overload
    def tracks(self, **params: Unpack[NascarTracksDefaultParams]) -> NascarTracksResponse: ...
    @overload
    def race_weekend(self, **params: Unpack[NascarRaceWeekendStreamParams]) -> BinaryIO: ...
    @overload
    def race_weekend(self, **params: Unpack[NascarRaceWeekendTextResponseParams]) -> str: ...
    @overload
    def race_weekend(self, **params: Unpack[NascarRaceWeekendDefaultParams]) -> NascarRaceWeekendResponse: ...

class AsyncNASCARClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncNASCARClient: ...
    nascar: _AsyncNascarGroup
    @overload
    async def live_feed(self, **params: Unpack[NascarLiveFeedStreamParams]) -> BinaryIO: ...
    @overload
    async def live_feed(self, **params: Unpack[NascarLiveFeedTextResponseParams]) -> str: ...
    @overload
    async def live_feed(self, **params: Unpack[NascarLiveFeedDefaultParams]) -> NascarLiveFeedResponse: ...
    @overload
    async def live_points(self, **params: Unpack[NascarLivePointsStreamParams]) -> BinaryIO: ...
    @overload
    async def live_points(self, **params: Unpack[NascarLivePointsTextResponseParams]) -> str: ...
    @overload
    async def live_points(self, **params: Unpack[NascarLivePointsDefaultParams]) -> NascarLivePointsResponse: ...
    @overload
    async def lap_averages(self, **params: Unpack[NascarLapAveragesStreamParams]) -> BinaryIO: ...
    @overload
    async def lap_averages(self, **params: Unpack[NascarLapAveragesTextResponseParams]) -> str: ...
    @overload
    async def lap_averages(self, **params: Unpack[NascarLapAveragesDefaultParams]) -> NascarLapAveragesResponse: ...
    @overload
    async def lap_notes(self, **params: Unpack[NascarLapNotesStreamParams]) -> BinaryIO: ...
    @overload
    async def lap_notes(self, **params: Unpack[NascarLapNotesTextResponseParams]) -> str: ...
    @overload
    async def lap_notes(self, **params: Unpack[NascarLapNotesDefaultParams]) -> NascarLapNotesResponse: ...
    @overload
    async def lap_times(self, **params: Unpack[NascarLapTimesStreamParams]) -> BinaryIO: ...
    @overload
    async def lap_times(self, **params: Unpack[NascarLapTimesTextResponseParams]) -> str: ...
    @overload
    async def lap_times(self, **params: Unpack[NascarLapTimesDefaultParams]) -> NascarLapTimesResponse: ...
    @overload
    async def race_live_feed(self, **params: Unpack[NascarRaceLiveFeedStreamParams]) -> BinaryIO: ...
    @overload
    async def race_live_feed(self, **params: Unpack[NascarRaceLiveFeedTextResponseParams]) -> str: ...
    @overload
    async def race_live_feed(self, **params: Unpack[NascarRaceLiveFeedDefaultParams]) -> NascarRaceLiveFeedResponse: ...
    @overload
    async def loop_data(self, **params: Unpack[NascarLoopDataStreamParams]) -> BinaryIO: ...
    @overload
    async def loop_data(self, **params: Unpack[NascarLoopDataTextResponseParams]) -> str: ...
    @overload
    async def loop_data(self, **params: Unpack[NascarLoopDataDefaultParams]) -> NascarLoopDataResponse: ...
    @overload
    async def pit_stops(self, **params: Unpack[NascarPitStopsStreamParams]) -> BinaryIO: ...
    @overload
    async def pit_stops(self, **params: Unpack[NascarPitStopsTextResponseParams]) -> str: ...
    @overload
    async def pit_stops(self, **params: Unpack[NascarPitStopsDefaultParams]) -> NascarPitStopsResponse: ...
    @overload
    async def races(self, **params: Unpack[NascarRacesStreamParams]) -> BinaryIO: ...
    @overload
    async def races(self, **params: Unpack[NascarRacesTextResponseParams]) -> str: ...
    @overload
    async def races(self, **params: Unpack[NascarRacesDefaultParams]) -> NascarRacesResponse: ...
    @overload
    async def season_races(self, **params: Unpack[NascarSeasonRacesStreamParams]) -> BinaryIO: ...
    @overload
    async def season_races(self, **params: Unpack[NascarSeasonRacesTextResponseParams]) -> str: ...
    @overload
    async def season_races(self, **params: Unpack[NascarSeasonRacesDefaultParams]) -> NascarSeasonRacesResponse: ...
    @overload
    async def schedule(self, **params: Unpack[NascarScheduleStreamParams]) -> BinaryIO: ...
    @overload
    async def schedule(self, **params: Unpack[NascarScheduleTextResponseParams]) -> str: ...
    @overload
    async def schedule(self, **params: Unpack[NascarScheduleDefaultParams]) -> NascarScheduleResponse: ...
    @overload
    async def series(self, **params: Unpack[NascarSeriesStreamParams]) -> BinaryIO: ...
    @overload
    async def series(self, **params: Unpack[NascarSeriesTextResponseParams]) -> str: ...
    @overload
    async def series(self, **params: Unpack[NascarSeriesDefaultParams]) -> NascarSeriesResponse: ...
    @overload
    async def driver_standings(self, **params: Unpack[NascarDriverStandingsStreamParams]) -> BinaryIO: ...
    @overload
    async def driver_standings(self, **params: Unpack[NascarDriverStandingsTextResponseParams]) -> str: ...
    @overload
    async def driver_standings(self, **params: Unpack[NascarDriverStandingsDefaultParams]) -> NascarDriverStandingsResponse: ...
    @overload
    async def final_driver_standings(self, **params: Unpack[NascarFinalDriverStandingsStreamParams]) -> BinaryIO: ...
    @overload
    async def final_driver_standings(self, **params: Unpack[NascarFinalDriverStandingsTextResponseParams]) -> str: ...
    @overload
    async def final_driver_standings(self, **params: Unpack[NascarFinalDriverStandingsDefaultParams]) -> NascarFinalDriverStandingsResponse: ...
    @overload
    async def manufacturer_standings(self, **params: Unpack[NascarManufacturerStandingsStreamParams]) -> BinaryIO: ...
    @overload
    async def manufacturer_standings(self, **params: Unpack[NascarManufacturerStandingsTextResponseParams]) -> str: ...
    @overload
    async def manufacturer_standings(self, **params: Unpack[NascarManufacturerStandingsDefaultParams]) -> NascarManufacturerStandingsResponse: ...
    @overload
    async def owner_standings(self, **params: Unpack[NascarOwnerStandingsStreamParams]) -> BinaryIO: ...
    @overload
    async def owner_standings(self, **params: Unpack[NascarOwnerStandingsTextResponseParams]) -> str: ...
    @overload
    async def owner_standings(self, **params: Unpack[NascarOwnerStandingsDefaultParams]) -> NascarOwnerStandingsResponse: ...
    @overload
    async def tracks(self, **params: Unpack[NascarTracksStreamParams]) -> BinaryIO: ...
    @overload
    async def tracks(self, **params: Unpack[NascarTracksTextResponseParams]) -> str: ...
    @overload
    async def tracks(self, **params: Unpack[NascarTracksDefaultParams]) -> NascarTracksResponse: ...
    @overload
    async def race_weekend(self, **params: Unpack[NascarRaceWeekendStreamParams]) -> BinaryIO: ...
    @overload
    async def race_weekend(self, **params: Unpack[NascarRaceWeekendTextResponseParams]) -> str: ...
    @overload
    async def race_weekend(self, **params: Unpack[NascarRaceWeekendDefaultParams]) -> NascarRaceWeekendResponse: ...

class _AsyncNascarGroup:
    @overload
    async def live_feed(self, **params: Unpack[NascarLiveFeedStreamParams]) -> BinaryIO: ...
    @overload
    async def live_feed(self, **params: Unpack[NascarLiveFeedTextResponseParams]) -> str: ...
    @overload
    async def live_feed(self, **params: Unpack[NascarLiveFeedDefaultParams]) -> NascarLiveFeedResponse: ...
    @overload
    async def live_points(self, **params: Unpack[NascarLivePointsStreamParams]) -> BinaryIO: ...
    @overload
    async def live_points(self, **params: Unpack[NascarLivePointsTextResponseParams]) -> str: ...
    @overload
    async def live_points(self, **params: Unpack[NascarLivePointsDefaultParams]) -> NascarLivePointsResponse: ...
    @overload
    async def lap_averages(self, **params: Unpack[NascarLapAveragesStreamParams]) -> BinaryIO: ...
    @overload
    async def lap_averages(self, **params: Unpack[NascarLapAveragesTextResponseParams]) -> str: ...
    @overload
    async def lap_averages(self, **params: Unpack[NascarLapAveragesDefaultParams]) -> NascarLapAveragesResponse: ...
    @overload
    async def lap_notes(self, **params: Unpack[NascarLapNotesStreamParams]) -> BinaryIO: ...
    @overload
    async def lap_notes(self, **params: Unpack[NascarLapNotesTextResponseParams]) -> str: ...
    @overload
    async def lap_notes(self, **params: Unpack[NascarLapNotesDefaultParams]) -> NascarLapNotesResponse: ...
    @overload
    async def lap_times(self, **params: Unpack[NascarLapTimesStreamParams]) -> BinaryIO: ...
    @overload
    async def lap_times(self, **params: Unpack[NascarLapTimesTextResponseParams]) -> str: ...
    @overload
    async def lap_times(self, **params: Unpack[NascarLapTimesDefaultParams]) -> NascarLapTimesResponse: ...
    @overload
    async def race_live_feed(self, **params: Unpack[NascarRaceLiveFeedStreamParams]) -> BinaryIO: ...
    @overload
    async def race_live_feed(self, **params: Unpack[NascarRaceLiveFeedTextResponseParams]) -> str: ...
    @overload
    async def race_live_feed(self, **params: Unpack[NascarRaceLiveFeedDefaultParams]) -> NascarRaceLiveFeedResponse: ...
    @overload
    async def loop_data(self, **params: Unpack[NascarLoopDataStreamParams]) -> BinaryIO: ...
    @overload
    async def loop_data(self, **params: Unpack[NascarLoopDataTextResponseParams]) -> str: ...
    @overload
    async def loop_data(self, **params: Unpack[NascarLoopDataDefaultParams]) -> NascarLoopDataResponse: ...
    @overload
    async def pit_stops(self, **params: Unpack[NascarPitStopsStreamParams]) -> BinaryIO: ...
    @overload
    async def pit_stops(self, **params: Unpack[NascarPitStopsTextResponseParams]) -> str: ...
    @overload
    async def pit_stops(self, **params: Unpack[NascarPitStopsDefaultParams]) -> NascarPitStopsResponse: ...
    @overload
    async def races(self, **params: Unpack[NascarRacesStreamParams]) -> BinaryIO: ...
    @overload
    async def races(self, **params: Unpack[NascarRacesTextResponseParams]) -> str: ...
    @overload
    async def races(self, **params: Unpack[NascarRacesDefaultParams]) -> NascarRacesResponse: ...
    @overload
    async def season_races(self, **params: Unpack[NascarSeasonRacesStreamParams]) -> BinaryIO: ...
    @overload
    async def season_races(self, **params: Unpack[NascarSeasonRacesTextResponseParams]) -> str: ...
    @overload
    async def season_races(self, **params: Unpack[NascarSeasonRacesDefaultParams]) -> NascarSeasonRacesResponse: ...
    @overload
    async def schedule(self, **params: Unpack[NascarScheduleStreamParams]) -> BinaryIO: ...
    @overload
    async def schedule(self, **params: Unpack[NascarScheduleTextResponseParams]) -> str: ...
    @overload
    async def schedule(self, **params: Unpack[NascarScheduleDefaultParams]) -> NascarScheduleResponse: ...
    @overload
    async def series(self, **params: Unpack[NascarSeriesStreamParams]) -> BinaryIO: ...
    @overload
    async def series(self, **params: Unpack[NascarSeriesTextResponseParams]) -> str: ...
    @overload
    async def series(self, **params: Unpack[NascarSeriesDefaultParams]) -> NascarSeriesResponse: ...
    @overload
    async def driver_standings(self, **params: Unpack[NascarDriverStandingsStreamParams]) -> BinaryIO: ...
    @overload
    async def driver_standings(self, **params: Unpack[NascarDriverStandingsTextResponseParams]) -> str: ...
    @overload
    async def driver_standings(self, **params: Unpack[NascarDriverStandingsDefaultParams]) -> NascarDriverStandingsResponse: ...
    @overload
    async def final_driver_standings(self, **params: Unpack[NascarFinalDriverStandingsStreamParams]) -> BinaryIO: ...
    @overload
    async def final_driver_standings(self, **params: Unpack[NascarFinalDriverStandingsTextResponseParams]) -> str: ...
    @overload
    async def final_driver_standings(self, **params: Unpack[NascarFinalDriverStandingsDefaultParams]) -> NascarFinalDriverStandingsResponse: ...
    @overload
    async def manufacturer_standings(self, **params: Unpack[NascarManufacturerStandingsStreamParams]) -> BinaryIO: ...
    @overload
    async def manufacturer_standings(self, **params: Unpack[NascarManufacturerStandingsTextResponseParams]) -> str: ...
    @overload
    async def manufacturer_standings(self, **params: Unpack[NascarManufacturerStandingsDefaultParams]) -> NascarManufacturerStandingsResponse: ...
    @overload
    async def owner_standings(self, **params: Unpack[NascarOwnerStandingsStreamParams]) -> BinaryIO: ...
    @overload
    async def owner_standings(self, **params: Unpack[NascarOwnerStandingsTextResponseParams]) -> str: ...
    @overload
    async def owner_standings(self, **params: Unpack[NascarOwnerStandingsDefaultParams]) -> NascarOwnerStandingsResponse: ...
    @overload
    async def tracks(self, **params: Unpack[NascarTracksStreamParams]) -> BinaryIO: ...
    @overload
    async def tracks(self, **params: Unpack[NascarTracksTextResponseParams]) -> str: ...
    @overload
    async def tracks(self, **params: Unpack[NascarTracksDefaultParams]) -> NascarTracksResponse: ...
    @overload
    async def race_weekend(self, **params: Unpack[NascarRaceWeekendStreamParams]) -> BinaryIO: ...
    @overload
    async def race_weekend(self, **params: Unpack[NascarRaceWeekendTextResponseParams]) -> str: ...
    @overload
    async def race_weekend(self, **params: Unpack[NascarRaceWeekendDefaultParams]) -> NascarRaceWeekendResponse: ...

NascarLiveFeedDefaultParams = TypedDict('NascarLiveFeedDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

NascarLiveFeedTextResponseParams = TypedDict('NascarLiveFeedTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

NascarLiveFeedStreamParams = TypedDict('NascarLiveFeedStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

NascarLivePointsDefaultParams = TypedDict('NascarLivePointsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

NascarLivePointsTextResponseParams = TypedDict('NascarLivePointsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

NascarLivePointsStreamParams = TypedDict('NascarLivePointsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

NascarLapAveragesDefaultParams = TypedDict('NascarLapAveragesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'season': Required[int],
    'series': Required[int],
    'race': Required[int],
}, total=False)

NascarLapAveragesTextResponseParams = TypedDict('NascarLapAveragesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'season': Required[int],
    'series': Required[int],
    'race': Required[int],
}, total=False)

NascarLapAveragesStreamParams = TypedDict('NascarLapAveragesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'season': Required[int],
    'series': Required[int],
    'race': Required[int],
}, total=False)

NascarLapNotesDefaultParams = TypedDict('NascarLapNotesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'season': Required[int],
    'series': Required[int],
    'race': Required[int],
}, total=False)

NascarLapNotesTextResponseParams = TypedDict('NascarLapNotesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'season': Required[int],
    'series': Required[int],
    'race': Required[int],
}, total=False)

NascarLapNotesStreamParams = TypedDict('NascarLapNotesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'season': Required[int],
    'series': Required[int],
    'race': Required[int],
}, total=False)

NascarLapTimesDefaultParams = TypedDict('NascarLapTimesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'season': Required[int],
    'series': Required[int],
    'race': Required[int],
    'driver_id': NotRequired[int],
}, total=False)

NascarLapTimesTextResponseParams = TypedDict('NascarLapTimesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'season': Required[int],
    'series': Required[int],
    'race': Required[int],
    'driver_id': NotRequired[int],
}, total=False)

NascarLapTimesStreamParams = TypedDict('NascarLapTimesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'season': Required[int],
    'series': Required[int],
    'race': Required[int],
    'driver_id': NotRequired[int],
}, total=False)

NascarRaceLiveFeedDefaultParams = TypedDict('NascarRaceLiveFeedDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'season': Required[int],
    'series': Required[int],
    'race': Required[int],
}, total=False)

NascarRaceLiveFeedTextResponseParams = TypedDict('NascarRaceLiveFeedTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'season': Required[int],
    'series': Required[int],
    'race': Required[int],
}, total=False)

NascarRaceLiveFeedStreamParams = TypedDict('NascarRaceLiveFeedStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'season': Required[int],
    'series': Required[int],
    'race': Required[int],
}, total=False)

NascarLoopDataDefaultParams = TypedDict('NascarLoopDataDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'season': Required[int],
    'series': Required[int],
    'race': Required[int],
}, total=False)

NascarLoopDataTextResponseParams = TypedDict('NascarLoopDataTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'season': Required[int],
    'series': Required[int],
    'race': Required[int],
}, total=False)

NascarLoopDataStreamParams = TypedDict('NascarLoopDataStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'season': Required[int],
    'series': Required[int],
    'race': Required[int],
}, total=False)

NascarPitStopsDefaultParams = TypedDict('NascarPitStopsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'season': Required[int],
    'series': Required[int],
    'race': Required[int],
}, total=False)

NascarPitStopsTextResponseParams = TypedDict('NascarPitStopsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'season': Required[int],
    'series': Required[int],
    'race': Required[int],
}, total=False)

NascarPitStopsStreamParams = TypedDict('NascarPitStopsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'season': Required[int],
    'series': Required[int],
    'race': Required[int],
}, total=False)

NascarRacesDefaultParams = TypedDict('NascarRacesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

NascarRacesTextResponseParams = TypedDict('NascarRacesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

NascarRacesStreamParams = TypedDict('NascarRacesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

NascarSeasonRacesDefaultParams = TypedDict('NascarSeasonRacesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'season': Required[int],
}, total=False)

NascarSeasonRacesTextResponseParams = TypedDict('NascarSeasonRacesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'season': Required[int],
}, total=False)

NascarSeasonRacesStreamParams = TypedDict('NascarSeasonRacesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'season': Required[int],
}, total=False)

NascarScheduleDefaultParams = TypedDict('NascarScheduleDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'season': Required[int],
    'series': Required[int],
}, total=False)

NascarScheduleTextResponseParams = TypedDict('NascarScheduleTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'season': Required[int],
    'series': Required[int],
}, total=False)

NascarScheduleStreamParams = TypedDict('NascarScheduleStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'season': Required[int],
    'series': Required[int],
}, total=False)

NascarSeriesDefaultParams = TypedDict('NascarSeriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'season': NotRequired[int],
}, total=False)

NascarSeriesTextResponseParams = TypedDict('NascarSeriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'season': NotRequired[int],
}, total=False)

NascarSeriesStreamParams = TypedDict('NascarSeriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'season': NotRequired[int],
}, total=False)

NascarDriverStandingsDefaultParams = TypedDict('NascarDriverStandingsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'series': Required[int],
}, total=False)

NascarDriverStandingsTextResponseParams = TypedDict('NascarDriverStandingsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'series': Required[int],
}, total=False)

NascarDriverStandingsStreamParams = TypedDict('NascarDriverStandingsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'series': Required[int],
}, total=False)

NascarFinalDriverStandingsDefaultParams = TypedDict('NascarFinalDriverStandingsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'season': Required[int],
    'series': Required[int],
}, total=False)

NascarFinalDriverStandingsTextResponseParams = TypedDict('NascarFinalDriverStandingsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'season': Required[int],
    'series': Required[int],
}, total=False)

NascarFinalDriverStandingsStreamParams = TypedDict('NascarFinalDriverStandingsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'season': Required[int],
    'series': Required[int],
}, total=False)

NascarManufacturerStandingsDefaultParams = TypedDict('NascarManufacturerStandingsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'season': Required[int],
    'series': Required[int],
}, total=False)

NascarManufacturerStandingsTextResponseParams = TypedDict('NascarManufacturerStandingsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'season': Required[int],
    'series': Required[int],
}, total=False)

NascarManufacturerStandingsStreamParams = TypedDict('NascarManufacturerStandingsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'season': Required[int],
    'series': Required[int],
}, total=False)

NascarOwnerStandingsDefaultParams = TypedDict('NascarOwnerStandingsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'season': Required[int],
    'series': Required[int],
}, total=False)

NascarOwnerStandingsTextResponseParams = TypedDict('NascarOwnerStandingsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'season': Required[int],
    'series': Required[int],
}, total=False)

NascarOwnerStandingsStreamParams = TypedDict('NascarOwnerStandingsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'season': Required[int],
    'series': Required[int],
}, total=False)

NascarTracksDefaultParams = TypedDict('NascarTracksDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

NascarTracksTextResponseParams = TypedDict('NascarTracksTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

NascarTracksStreamParams = TypedDict('NascarTracksStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

NascarRaceWeekendDefaultParams = TypedDict('NascarRaceWeekendDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'season': Required[int],
    'series': Required[int],
    'race': Required[int],
}, total=False)

NascarRaceWeekendTextResponseParams = TypedDict('NascarRaceWeekendTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'season': Required[int],
    'series': Required[int],
    'race': Required[int],
}, total=False)

NascarRaceWeekendStreamParams = TypedDict('NascarRaceWeekendStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'season': Required[int],
    'series': Required[int],
    'race': Required[int],
}, total=False)
