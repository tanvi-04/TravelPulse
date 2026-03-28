import pytest
from app.services.cache_service import CacheService, make_cache_key


@pytest.mark.asyncio
async def test_cache_set_and_get(cache_service):
    key = "test:key:1"
    value = {"flights": [{"id": "abc", "price": 199.99}]}
    await cache_service.set(key, value, ttl=60)
    result = await cache_service.get(key)
    assert result == value


@pytest.mark.asyncio
async def test_cache_miss(cache_service):
    result = await cache_service.get("nonexistent:key")
    assert result is None


@pytest.mark.asyncio
async def test_cache_delete(cache_service):
    key = "test:delete:key"
    await cache_service.set(key, {"data": 1})
    await cache_service.delete(key)
    assert await cache_service.get(key) is None


@pytest.mark.asyncio
async def test_cache_key_order_independent():
    # kwargs order shouldn't affect the key
    k1 = make_cache_key("search", origin="JFK", destination="LAX", date="2026-06-01")
    k2 = make_cache_key("search", destination="LAX", origin="JFK", date="2026-06-01")
    assert k1 == k2


@pytest.mark.asyncio
async def test_invalidate_pattern_only_hits_matching_keys(cache_service):
    await cache_service.set("itineraries:user:42:list", {"data": "a"})
    await cache_service.set("itineraries:user:42:detail", {"data": "b"})
    await cache_service.set("itineraries:user:99:list", {"data": "c"})

    deleted = await cache_service.invalidate_pattern("itineraries:user:42*")
    assert deleted == 2

    assert await cache_service.get("itineraries:user:42:list") is None
    assert await cache_service.get("itineraries:user:99:list") is not None  # untouched


@pytest.mark.asyncio
async def test_cache_exists(cache_service):
    key = "test:exists:key"
    assert not await cache_service.exists(key)
    await cache_service.set(key, {"x": 1})
    assert await cache_service.exists(key)
