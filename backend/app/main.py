from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from app.config import get_settings
from app.routers import search, itinerary, users

settings = get_settings()


@asynccontextmanager
async def lifespan(app: FastAPI):
    from app.services.cache_service import get_redis
    await get_redis()  # pre-warm the pool so first request isn't slow
    yield
    from app.services.cache_service import _redis_pool
    if _redis_pool:
        await _redis_pool.aclose()


app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "https://travelpulse.example.com"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(search.router, prefix="/api/v1")
app.include_router(itinerary.router, prefix="/api/v1")
app.include_router(users.router, prefix="/api/v1")


@app.get("/health")
async def health():
    return {"status": "ok", "version": settings.app_version}


@app.get("/")
async def root():
    return {"message": "TravelPulse API", "docs": "/docs"}
