"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class NASCARClient(CrawloraClient):
    """Synchronous NASCAR API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-nascar-python/0.1.0')
        super().__init__(*args, **kwargs)

    def live_feed(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('nascar-live-feed', params, response_type=response_type, timeout=timeout, headers=headers)

    def live_points(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('nascar-live-points', params, response_type=response_type, timeout=timeout, headers=headers)

    def lap_averages(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('nascar-lap-averages', params, response_type=response_type, timeout=timeout, headers=headers)

    def lap_notes(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('nascar-lap-notes', params, response_type=response_type, timeout=timeout, headers=headers)

    def lap_times(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('nascar-lap-times', params, response_type=response_type, timeout=timeout, headers=headers)

    def race_live_feed(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('nascar-race-live-feed', params, response_type=response_type, timeout=timeout, headers=headers)

    def loop_data(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('nascar-loop-data', params, response_type=response_type, timeout=timeout, headers=headers)

    def pit_stops(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('nascar-pit-stops', params, response_type=response_type, timeout=timeout, headers=headers)

    def races(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('nascar-races', params, response_type=response_type, timeout=timeout, headers=headers)

    def season_races(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('nascar-season-races', params, response_type=response_type, timeout=timeout, headers=headers)

    def schedule(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('nascar-schedule', params, response_type=response_type, timeout=timeout, headers=headers)

    def series(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('nascar-series', params, response_type=response_type, timeout=timeout, headers=headers)

    def driver_standings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('nascar-driver-standings', params, response_type=response_type, timeout=timeout, headers=headers)

    def final_driver_standings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('nascar-final-driver-standings', params, response_type=response_type, timeout=timeout, headers=headers)

    def manufacturer_standings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('nascar-manufacturer-standings', params, response_type=response_type, timeout=timeout, headers=headers)

    def owner_standings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('nascar-owner-standings', params, response_type=response_type, timeout=timeout, headers=headers)

    def tracks(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('nascar-tracks', params, response_type=response_type, timeout=timeout, headers=headers)

    def race_weekend(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('nascar-race-weekend', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncNASCARClient(AsyncCrawloraClient):
    """Asynchronous NASCAR API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-nascar-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def live_feed(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('nascar-live-feed', params, response_type=response_type, timeout=timeout, headers=headers)

    async def live_points(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('nascar-live-points', params, response_type=response_type, timeout=timeout, headers=headers)

    async def lap_averages(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('nascar-lap-averages', params, response_type=response_type, timeout=timeout, headers=headers)

    async def lap_notes(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('nascar-lap-notes', params, response_type=response_type, timeout=timeout, headers=headers)

    async def lap_times(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('nascar-lap-times', params, response_type=response_type, timeout=timeout, headers=headers)

    async def race_live_feed(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('nascar-race-live-feed', params, response_type=response_type, timeout=timeout, headers=headers)

    async def loop_data(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('nascar-loop-data', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pit_stops(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('nascar-pit-stops', params, response_type=response_type, timeout=timeout, headers=headers)

    async def races(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('nascar-races', params, response_type=response_type, timeout=timeout, headers=headers)

    async def season_races(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('nascar-season-races', params, response_type=response_type, timeout=timeout, headers=headers)

    async def schedule(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('nascar-schedule', params, response_type=response_type, timeout=timeout, headers=headers)

    async def series(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('nascar-series', params, response_type=response_type, timeout=timeout, headers=headers)

    async def driver_standings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('nascar-driver-standings', params, response_type=response_type, timeout=timeout, headers=headers)

    async def final_driver_standings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('nascar-final-driver-standings', params, response_type=response_type, timeout=timeout, headers=headers)

    async def manufacturer_standings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('nascar-manufacturer-standings', params, response_type=response_type, timeout=timeout, headers=headers)

    async def owner_standings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('nascar-owner-standings', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tracks(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('nascar-tracks', params, response_type=response_type, timeout=timeout, headers=headers)

    async def race_weekend(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('nascar-race-weekend', params, response_type=response_type, timeout=timeout, headers=headers)
