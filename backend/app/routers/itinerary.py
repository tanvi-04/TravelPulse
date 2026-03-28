from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from app.schemas.itinerary import ItineraryCreate, ItineraryOut
from app.services.itinerary_service import ItineraryService
from app.services.cache_service import CacheService
from app.dependencies import get_db, get_cache_service, get_current_user
from app.models.user import User

router = APIRouter(prefix="/itineraries", tags=["itineraries"])


@router.post("/", response_model=ItineraryOut, status_code=status.HTTP_201_CREATED)
async def create_itinerary(
    data: ItineraryCreate,
    db: AsyncSession = Depends(get_db),
    cache: CacheService = Depends(get_cache_service),
    current_user: User = Depends(get_current_user),
):
    service = ItineraryService(db, cache)
    itinerary = await service.create(current_user.id, data)
    return itinerary


@router.get("/", response_model=List[ItineraryOut])
async def list_itineraries(
    db: AsyncSession = Depends(get_db),
    cache: CacheService = Depends(get_cache_service),
    current_user: User = Depends(get_current_user),
):
    service = ItineraryService(db, cache)
    return await service.get_by_user(current_user.id)


@router.get("/{itinerary_id}", response_model=ItineraryOut)
async def get_itinerary(
    itinerary_id: int,
    db: AsyncSession = Depends(get_db),
    cache: CacheService = Depends(get_cache_service),
    current_user: User = Depends(get_current_user),
):
    service = ItineraryService(db, cache)
    itinerary = await service.get_by_id(itinerary_id, current_user.id)
    if not itinerary:
        raise HTTPException(status_code=404, detail="Itinerary not found")
    return itinerary


@router.delete("/{itinerary_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_itinerary(
    itinerary_id: int,
    db: AsyncSession = Depends(get_db),
    cache: CacheService = Depends(get_cache_service),
    current_user: User = Depends(get_current_user),
):
    service = ItineraryService(db, cache)
    deleted = await service.delete(itinerary_id, current_user.id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Itinerary not found")
