from fastapi import APIRouter, Depends

from app.core.dependencies import get_category_service, get_current_user
from app.services.category import CategoryService
from app.schemas.category import (
    CategoryCreate, CategoryUpdate, CategoryResponse
)
from app.models.user import User

router = APIRouter(prefix="/categories", tags=["Categories"])


@router.get("/", response_model=list[CategoryResponse])
async def get_all(
    skip: int = 0,
    limit: int = 100,
    service: CategoryService = Depends(get_category_service),
):
    return await service.get_all(skip, limit)


@router.get("/{id}", response_model=CategoryResponse)
async def get_by_id(
    id: int,
    service: CategoryService = Depends(get_category_service),
):
    return await service.get_by_id(id)


@router.post("/", response_model=CategoryResponse, status_code=201)
async def create(
    data: CategoryCreate,
    service: CategoryService = Depends(get_category_service),
    current_user: User = Depends(get_current_user),
):
    return await service.create(data)


@router.put("/{id}", response_model=CategoryResponse)
async def update(
    id: int,
    data: CategoryUpdate,
    service: CategoryService = Depends(get_category_service),
    current_user: User = Depends(get_current_user),
):
    return await service.update(id, data)


@router.delete("/{id}", status_code=204)
async def delete(
    id: int,
    service: CategoryService = Depends(get_category_service),
    current_user: User = Depends(get_current_user),
):
    await service.delete(id)
