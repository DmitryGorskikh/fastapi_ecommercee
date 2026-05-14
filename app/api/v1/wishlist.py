from fastapi import APIRouter, Depends

from app.core.dependencies import get_wishlist_service, get_current_user
from app.services.wishlist import WishListService
from app.schemas.wishlist import WishlistItemResponse
from app.models.user import User

router = APIRouter(prefix="/wishlist", tags=["Wishlist"])


@router.get("/", response_model=list[WishlistItemResponse])
async def get_wishlist(
    service: WishListService = Depends(get_wishlist_service),
    current_user: User = Depends(get_current_user)
):
    return await service.get_wishlist(current_user.id)


@router.post(
    "/{product_id}", response_model=WishlistItemResponse, status_code=201
)
async def add_to_wishlist(
    product_id: int,
    service: WishListService = Depends(get_wishlist_service),
    current_user: User = Depends(get_current_user)
):
    return await service.add_item(current_user.id, product_id)


@router.delete("/{product_id}", status_code=204)
async def delete_from_wishlist(
    product_id: int,
    service: WishListService = Depends(get_wishlist_service),
    current_user: User = Depends(get_current_user)
):
    return await service.remove_item(current_user.id, product_id)
