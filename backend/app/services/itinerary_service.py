from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from typing import List, Optional
from app.models.itinerary import Itinerary, ItineraryLeg
from app.schemas.itinerary import ItineraryCreate, ItineraryOut
from app.services.cache_service import CacheService
from decimal import Decimal


class ItineraryService:
    def __init__(self, db: AsyncSession, cache: CacheService):
        self.db = db
        self.cache = cache

    async def create(self, user_id: int, data: ItineraryCreate) -> Itinerary:
        total = sum(leg.price or 0 for leg in data.legs)
        itinerary = Itinerary(
            user_id=user_id,
            title=data.title,
            currency=data.currency,
            total_price=Decimal(str(total)),
        )
        self.db.add(itinerary)
        await self.db.flush()

        for leg_data in data.legs:
            leg = ItineraryLeg(
                itinerary_id=itinerary.id,
                **leg_data.model_dump(),
            )
            self.db.add(leg)

        await self.db.commit()
        await self.db.refresh(itinerary)
        await self._invalidate_user_cache(user_id)
        return itinerary

    async def get_by_user(self, user_id: int) -> List[Itinerary]:
        # not caching the list — ORM objects don't serialize cleanly and stale lists
        # caused a bug in the past where deleted trips kept showing up
        stmt = (
            select(Itinerary)
            .where(Itinerary.user_id == user_id)
            .options(selectinload(Itinerary.legs))
            .order_by(Itinerary.created_at.desc())
        )
        result = await self.db.execute(stmt)
        return result.scalars().all()

    async def get_by_id(self, itinerary_id: int, user_id: int) -> Optional[Itinerary]:
        stmt = (
            select(Itinerary)
            .where(Itinerary.id == itinerary_id, Itinerary.user_id == user_id)
            .options(selectinload(Itinerary.legs))
        )
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def delete(self, itinerary_id: int, user_id: int) -> bool:
        itinerary = await self.get_by_id(itinerary_id, user_id)
        if not itinerary:
            return False
        await self.db.delete(itinerary)
        await self.db.commit()
        await self._invalidate_user_cache(user_id)
        return True

    async def _invalidate_user_cache(self, user_id: int) -> None:
        await self.cache.invalidate_pattern(f"itineraries:user:{user_id}*")
