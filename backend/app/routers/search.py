from fastapi import APIRouter, Depends
from app.schemas.flight import SearchRequest, SearchResponse
from app.services.search_service import SearchService
from app.services.cache_service import CacheService
from app.dependencies import get_cache_service

router = APIRouter(prefix="/search", tags=["search"])


@router.post("/flights", response_model=SearchResponse)
async def search_flights(
    request: SearchRequest,
    cache: CacheService = Depends(get_cache_service),
):
    service = SearchService(cache)
    return await service.search(request)
