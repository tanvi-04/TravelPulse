import uuid
import time
import random
from datetime import datetime, timedelta
from typing import List
from app.schemas.flight import SearchRequest, SearchResponse, FlightResult
from app.services.cache_service import CacheService, make_cache_key
from app.config import get_settings

settings = get_settings()

CARRIERS = ["AA", "DL", "UA", "SW", "B6", "AS", "NK", "F9"]


# TODO: replace with real Amadeus/Sabre GDS call once we have API keys
def _simulate_flights(request: SearchRequest) -> List[FlightResult]:
    results = []
    base_dt = datetime.combine(request.departure_date, datetime.min.time())

    for _ in range(random.randint(8, 20)):
        dep_offset = timedelta(hours=random.randint(0, 20), minutes=random.choice([0, 15, 30, 45]))
        duration = timedelta(minutes=random.randint(90, 600))
        dep_dt = base_dt + dep_offset
        arr_dt = dep_dt + duration
        stops = random.choices([0, 1, 2], weights=[60, 30, 10])[0]
        if stops > request.max_stops:
            continue

        carrier = random.choice(CARRIERS)
        results.append(FlightResult(
            flight_id=str(uuid.uuid4()),
            origin=request.origin.upper(),
            destination=request.destination.upper(),
            departure_dt=dep_dt,
            arrival_dt=arr_dt,
            carrier=carrier,
            flight_number=f"{carrier}{random.randint(100, 9999)}",
            cabin_class=request.cabin_class,
            price_usd=round(random.uniform(80, 1500), 2),
            seats_available=random.randint(1, 50),
            duration_minutes=int(duration.total_seconds() // 60),
            stops=stops,
        ))

    results.sort(key=lambda f: f.price_usd)
    return results


class SearchService:
    def __init__(self, cache: CacheService):
        self.cache = cache

    async def search(self, request: SearchRequest) -> SearchResponse:
        cache_key = make_cache_key(
            "search",
            origin=request.origin.upper(),
            destination=request.destination.upper(),
            date=str(request.departure_date),
            cabin=request.cabin_class,
            passengers=request.passengers,
            max_stops=request.max_stops,
        )

        t0 = time.perf_counter()
        query_id = str(uuid.uuid4())
        cached = False

        cached_data = await self.cache.get(cache_key)
        if cached_data:
            results = [FlightResult(**r) for r in cached_data]
            cached = True
        else:
            results = _simulate_flights(request)
            await self.cache.set(
                cache_key,
                [r.model_dump() for r in results],
                ttl=settings.search_cache_ttl,
            )

        elapsed_ms = (time.perf_counter() - t0) * 1000

        return SearchResponse(
            query_id=query_id,
            cached=cached,
            result_count=len(results),
            results=results,
            search_time_ms=round(elapsed_ms, 2),
        )
