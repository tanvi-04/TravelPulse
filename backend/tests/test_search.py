import pytest
from datetime import date


@pytest.mark.asyncio
async def test_search_flights_basic(client):
    response = await client.post("/api/v1/search/flights", json={
        "origin": "JFK",
        "destination": "LAX",
        "departure_date": str(date.today()),
        "passengers": 1,
        "cabin_class": "economy",
    })
    assert response.status_code == 200
    data = response.json()
    assert data["result_count"] >= 0
    assert data["cached"] is False
    assert "query_id" in data
    assert "search_time_ms" in data


@pytest.mark.asyncio
async def test_search_flights_cached(client):
    payload = {
        "origin": "ORD",
        "destination": "MIA",
        "departure_date": "2026-06-15",
        "passengers": 1,
        "cabin_class": "economy",
    }
    r1 = await client.post("/api/v1/search/flights", json=payload)
    assert r1.status_code == 200
    assert r1.json()["cached"] is False

    # exact same query — should come back from redis this time
    r2 = await client.post("/api/v1/search/flights", json=payload)
    assert r2.status_code == 200
    assert r2.json()["cached"] is True


@pytest.mark.asyncio
async def test_results_sorted_by_price(client):
    response = await client.post("/api/v1/search/flights", json={
        "origin": "SFO",
        "destination": "BOS",
        "departure_date": "2026-07-01",
        "passengers": 2,
        "cabin_class": "business",
    })
    assert response.status_code == 200
    results = response.json()["results"]
    prices = [r["price_usd"] for r in results]
    assert prices == sorted(prices)


@pytest.mark.asyncio
async def test_health_endpoint(client):
    response = await client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"
