from fastapi import APIRouter, Depends

from app.core.dependencies import get_order_service, get_current_user
from app.services.order import OrderService
from app.schemas.order import OrderResponse
from app.models.user import User


router = APIRouter(prefix="/orders", tags=["Orders"])


@router.get("/", response_model=list[OrderResponse])
async def get_orders(
    skip: int = 0,
    limit: int = 100,
    service: OrderService = Depends(get_order_service),
    current_user: User = Depends(get_current_user)
):
    return await service.get_orders(current_user.id, skip, limit)


@router.get("/{order_id}", response_model=OrderResponse)
async def get_order(
    order_id: int,
    service: OrderService = Depends(get_order_service),
    current_user: User = Depends(get_current_user)
):
    return await service.get_order(order_id, current_user.id)


@router.post("/", response_model=OrderResponse, status_code=201)
async def create_order(
    service: OrderService = Depends(get_order_service),
    current_user: User = Depends(get_current_user)
):
    return await service.create_order(current_user.id)


@router.post("/{order_id}/cancel", response_model=OrderResponse)
async def cancel_order(
    order_id: int,
    service: OrderService = Depends(get_order_service),
    current_user: User = Depends(get_current_user)
):
    return await service.cancel_order(order_id, current_user.id)
