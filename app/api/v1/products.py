from fastapi import APIRouter, Depends

from app.core.dependencies import get_current_seller, get_product_service
from app.services.product import ProductService
from app.schemas.product import ProductCreate, ProductResponse, ProductUpdate
from app.models.user import User

router = APIRouter(prefix="/products", tags=["Products"])


@router.get("/", response_model=list[ProductResponse])
async def get_all(
    skip: int = 0,
    limit: int = 100,
    service: ProductService = Depends(get_product_service),
):
    return await service.get_all(skip, limit)


@router.get("/slug/{slug}", response_model=ProductResponse)
async def get_by_slug(
    slug: str,
    service: ProductService = Depends(get_product_service),
):
    return await service.get_by_slug(slug)


@router.get("/category/{category_id}", response_model=list[ProductResponse])
async def get_by_category(
    category_id: int,
    skip: int = 0,
    limit: int = 100,
    service: ProductService = Depends(get_product_service),
):
    return await service.get_by_category(category_id, skip, limit)


@router.get("/{product_id}", response_model=ProductResponse)
async def get_by_id(
    product_id: int,
    service: ProductService = Depends(get_product_service),
):
    return await service.get_by_id(product_id)


@router.post("/", response_model=ProductResponse, status_code=201)
async def create(
    data: ProductCreate,
    service: ProductService = Depends(get_product_service),
    current_user: User = Depends(get_current_seller),
):
    return await service.create(data, current_user.id)


@router.put("/{product_id}", response_model=ProductResponse)
async def update(
    product_id: int,
    data: ProductUpdate,
    service: ProductService = Depends(get_product_service),
    current_user: User = Depends(get_current_seller),
):
    return await service.update(product_id, data, current_user)


@router.delete("/{product_id}", status_code=204)
async def delete(
    product_id: int,
    service: ProductService = Depends(get_product_service),
    current_user: User = Depends(get_current_seller),
):
    await service.delete(product_id, current_user)
