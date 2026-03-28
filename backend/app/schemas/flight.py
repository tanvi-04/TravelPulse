from pydantic import BaseModel
from datetime import date, datetime
from typing import Optional, List


class SearchRequest(BaseModel):
    origin: str          # IATA code, e.g. "JFK"
    destination: str     # IATA code, e.g. "LAX"
    departure_date: date
    return_date: Optional[date] = None
    passengers: int = 1
    cabin_class: str = "economy"
    max_stops: int = 2


class FlightResult(BaseModel):
    flight_id: str
    origin: str
    destination: str
    departure_dt: datetime
    arrival_dt: datetime
    carrier: str
    flight_number: str
    cabin_class: str
    price_usd: float
    seats_available: int
    duration_minutes: int
    stops: int


class SearchResponse(BaseModel):
    query_id: str
    cached: bool
    result_count: int
    results: List[FlightResult]
    search_time_ms: float
