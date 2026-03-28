import pytest
import pytest_asyncio
from httpx import AsyncClient, ASGITransport
from fakeredis.aioredis import FakeRedis
from unittest.mock import AsyncMock, patch, MagicMock
from app.main import app
from app.services.cache_service import CacheService


@pytest.fixture
def fake_redis():
    return FakeRedis()


@pytest_asyncio.fixture
async def cache_service(fake_redis):
    return CacheService(fake_redis)


@pytest_asyncio.fixture
async def client(cache_service):
    async def override_cache():
        return cache_service

    from app.dependencies import get_cache_service
    app.dependency_overrides[get_cache_service] = override_cache

    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as c:
        yield c

    app.dependency_overrides.clear()
