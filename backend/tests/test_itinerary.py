import pytest
from unittest.mock import AsyncMock, MagicMock, patch
from datetime import datetime


@pytest.mark.asyncio
async def test_create_itinerary_requires_auth(client):
    response = await client.post("/api/v1/itineraries/", json={
        "title": "NYC to LA Trip",
        "legs": [],
    })
    assert response.status_code == 403


@pytest.mark.asyncio
async def test_list_itineraries_requires_auth(client):
    response = await client.get("/api/v1/itineraries/")
    assert response.status_code == 403


@pytest.mark.asyncio
async def test_itinerary_schema_validation():
    from app.services.itinerary_service import ItineraryService
    from app.schemas.itinerary import ItineraryCreate, ItineraryLegCreate

    mock_db = AsyncMock()
    mock_cache = AsyncMock()
    mock_cache.invalidate_pattern = AsyncMock(return_value=0)
    mock_db.add = MagicMock()

    service = ItineraryService(mock_db, mock_cache)

    data = ItineraryCreate(
        title="Test Trip",
        legs=[
            ItineraryLegCreate(
                sequence=1,
                origin="JFK",
                destination="LAX",
                departure_dt=datetime(2026, 7, 1, 8, 0),
                arrival_dt=datetime(2026, 7, 1, 11, 30),
                price=299.99,
            )
        ],
    )

    assert data.title == "Test Trip"
    assert len(data.legs) == 1
    assert data.legs[0].price == 299.99
    assert data.legs[0].origin == "JFK"
