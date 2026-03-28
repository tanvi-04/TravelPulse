from pydantic import BaseModel
from datetime import datetime
from typing import Optional


# Flight is transient (search results), not persisted to PostgreSQL.
# Pricing is in DynamoDB; itinerary legs reference flight data via JSON.

class Flight(BaseModel):
    flight_id: str
    origin: str
    destination: str
    departure_dt: datetime
    arrival_dt: datetime
    carrier: str
    flight_number: str
    cabin_class: str = "economy"
    price_usd: float
    seats_available: int
    duration_minutes: int
    stops: int = 0

    @property
    def route_key(self) -> str:
        return f"{self.origin}#{self.destination}"
