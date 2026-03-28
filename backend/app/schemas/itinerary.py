from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List
from decimal import Decimal


class ItineraryLegCreate(BaseModel):
    sequence: int
    origin: str
    destination: str
    departure_dt: datetime
    arrival_dt: datetime
    carrier: Optional[str] = None
    flight_number: Optional[str] = None
    cabin_class: str = "economy"
    price: Optional[float] = None


class ItineraryCreate(BaseModel):
    title: str
    legs: List[ItineraryLegCreate]
    currency: str = "USD"


class ItineraryLegOut(BaseModel):
    id: int
    sequence: int
    origin: str
    destination: str
    departure_dt: datetime
    arrival_dt: datetime
    carrier: Optional[str]
    flight_number: Optional[str]
    cabin_class: str
    price: Optional[float]

    model_config = {"from_attributes": True}


class ItineraryOut(BaseModel):
    id: int
    user_id: int
    title: str
    status: str
    total_price: Optional[float]
    currency: str
    created_at: datetime
    legs: List[ItineraryLegOut]

    model_config = {"from_attributes": True}
