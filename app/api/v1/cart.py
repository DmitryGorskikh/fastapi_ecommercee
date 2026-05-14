from fastapi import APIRouter, Depends

from app.core.dependencies import get_cart_service, get_current_user
from app.services.cart import CartService
from app.schemas.cart import (
    CartItemCreate, CartItemResponse, CartItemUpdate, CartResponse
)
from app.models.user import User


router = APIRouter(prefix="/cart", tags=["Cart"])


@router.get("/", response_model=CartResponse)
async def get_user_cart(
    service: CartService = Depends(get_cart_service),
    current_user: User = Depends(get_current_user)
):
    return await service.get_cart(current_user.id)


@router.post("/items", response_model=CartItemResponse)
async def add_item(
    data: CartItemCreate,
    service: CartService = Depends(get_cart_service),
    current_user: User = Depends(get_current_user)
):
    return await service.add_item(current_user.id, data)


@router.put("/items/{item_id}", response_model=CartItemResponse)
async def update_cartitem(
    item_id: int,
    data: CartItemUpdate,
    service: CartService = Depends(get_cart_service),
    current_user: User = Depends(get_current_user)
):
    return await service.update_item(current_user.id, item_id, data)


@router.delete("/items/{item_id}", status_code=204)
async def delete_cartitem(
    item_id: int,
    service: CartService = Depends(get_cart_service),
    current_user: User = Depends(get_current_user)
):
    return await service.remove_item(current_user.id, item_id)


@router.delete("/", status_code=204)
async def delete_cartitems_from_cart(
    service: CartService = Depends(get_cart_service),
    current_user: User = Depends(get_current_user)
):
    return await service.clear_cart(current_user.id)
