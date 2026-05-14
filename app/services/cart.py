from fastapi import HTTPException, status

from app.repositories.cart import CartRepository
from app.repositories.product import ProductRepository
from app.schemas.cart import CartItemCreate, CartItemUpdate


class CartService:
    def __init__(self, repo: CartRepository, product_repo: ProductRepository):
        self.repo = repo
        self.product_repo = product_repo

    async def get_cart(self, user_id: int):
        return await self.repo.get_or_create_cart(user_id)

    async def add_item(self, user_id: int, data: CartItemCreate):
        product = await self.product_repo.get_by_id(data.product_id)
        if not product:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Product {data.product_id} not found"
            )
        if product.stock < data.quantity:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Not enough stock. Available: {product.stock}"
            )

        cart = await self.repo.get_or_create_cart(user_id)
        existing_item = await self.repo.get_cart_item(cart.id, data.product_id)
        if existing_item:
            return await self.repo.update_item_quantity(
                existing_item.id,
                existing_item.quantity + data.quantity
            )
        return await self.repo.add_item(
            cart.id, data.product_id, data.quantity
        )

    async def update_item(
        self, user_id: int, item_id: int, data: CartItemUpdate
    ):
        cart = await self.repo.get_or_create_cart(user_id)
        item = await self.repo.get_item_by_id(item_id)
        if not item or item.cart_id != cart.id:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Cart item not found"
            )
        return await self.repo.update_item_quantity(item_id, data.quantity)

    async def remove_item(self, user_id: int, item_id: int):
        cart = await self.repo.get_or_create_cart(user_id)
        item = await self.repo.get_item_by_id(item_id)
        if not item or item.cart_id != cart.id:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Cart item not found"
            )
        return await self.repo.remove_item(item.id)

    async def clear_cart(self, user_id: int):
        cart = await self.repo.get_or_create_cart(user_id)
        return await self.repo.clear_cart(cart.id)
