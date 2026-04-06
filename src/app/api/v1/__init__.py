"""API v1 router — aggregates all v1 endpoint routers."""

from fastapi import APIRouter

from src.app.api.v1.health import router as health_router
from src.app.api.v1.users import router as users_router

api_router = APIRouter()
api_router.include_router(health_router)
api_router.include_router(users_router, prefix="/users", tags=["users"])
