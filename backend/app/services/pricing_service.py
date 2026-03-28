from decimal import Decimal
from typing import Optional, Dict, Any
from app.db.dynamo import PricingRepository
from app.services.cache_service import CacheService, make_cache_key
from app.config import get_settings

settings = get_settings()


class PricingService:
    def __init__(self, cache: CacheService):
        self.repo = PricingRepository()
        self.cache = cache

    async def get_price(self, origin: str, destination: str, travel_date: str) -> Optional[Dict[str, Any]]:
        route_key = f"{origin}#{destination}"
        cache_key = make_cache_key("pricing", route=route_key, date=travel_date)

        cached = await self.cache.get(cache_key)
        if cached:
            return cached

        item = self.repo.get_price(route_key, travel_date)
        if item:
            # DynamoDB returns Decimal for numbers, json.dumps blows up on those
            item = {k: float(v) if isinstance(v, Decimal) else v for k, v in item.items()}
            await self.cache.set(cache_key, item, ttl=settings.cache_ttl_seconds)

        return item

    async def upsert_price(self, origin: str, destination: str, travel_date: str, price_usd: float, meta: dict = None) -> None:
        route_key = f"{origin}#{destination}"
        item = {
            "route_key": route_key,
            "travel_date": travel_date,
            "price_usd": Decimal(str(price_usd)),
            "origin": origin,
            "destination": destination,
        }
        if meta:
            item.update(meta)
        self.repo.put_price(item)
        cache_key = make_cache_key("pricing", route=route_key, date=travel_date)
        await self.cache.delete(cache_key)  # bust cache so next read gets fresh price
