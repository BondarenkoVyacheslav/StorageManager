from fastapi import APIRouter

from app.api.v1.endpoints import companies, users, storages, items, histories

api_router = APIRouter()
api_router.include_router(companies.router, prefix="/companies", tags=["companies"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(storages.router, prefix="/storages", tags=["storages"])
api_router.include_router(items.router, prefix="/items", tags=["items"])
api_router.include_router(histories.router, prefix="/histories", tags=["histories"])
