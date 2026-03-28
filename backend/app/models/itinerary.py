from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, JSON, Numeric
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db.postgres import Base


class Itinerary(Base):
    __tablename__ = "itineraries"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    title = Column(String, nullable=False)
    status = Column(String, default="draft")  # draft, confirmed, cancelled
    total_price = Column(Numeric(10, 2))
    currency = Column(String(3), default="USD")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    owner = relationship("User", back_populates="itineraries")
    legs = relationship("ItineraryLeg", back_populates="itinerary", cascade="all, delete-orphan")


class ItineraryLeg(Base):
    __tablename__ = "itinerary_legs"

    id = Column(Integer, primary_key=True, index=True)
    itinerary_id = Column(Integer, ForeignKey("itineraries.id"), nullable=False, index=True)
    sequence = Column(Integer, nullable=False)
    origin = Column(String(3), nullable=False)   # IATA code
    destination = Column(String(3), nullable=False)
    departure_dt = Column(DateTime(timezone=True), nullable=False)
    arrival_dt = Column(DateTime(timezone=True), nullable=False)
    carrier = Column(String)
    flight_number = Column(String)
    cabin_class = Column(String, default="economy")
    price = Column(Numeric(10, 2))
    meta = Column(JSON, default=dict)

    itinerary = relationship("Itinerary", back_populates="legs")
