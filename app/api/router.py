from fastapi import APIRouter

from app.api.v1 import (
    auth, categories, products, review, cart, orders, wishlist
)

router = APIRouter(prefix="/api/v1")

router.include_router(auth.router)
router.include_router(categories.router)
router.include_router(products.router)
router.include_router(review.router)
router.include_router(cart.router)
router.include_router(orders.router)
router.include_router(wishlist.router)
