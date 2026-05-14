from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, delete
from sqlalchemy.orm import selectinload

from .base import BaseRepository, ActiveMixin
from app.models.cart import Cart, CartItem


class CartRepository(ActiveMixin, BaseRepository[Cart]):
    def __init__(self, session: AsyncSession):
        super().__init__(Cart, session)

    async def get_cart_by_user(self, user_id: int) -> Cart:
        result = await self.session.scalar(
            select(self.model).where(
                self.model.user_id == user_id
            ).options(selectinload(self.model.items).selectinload(
                CartItem.product
            ))
        )
        return result

    async def get_or_create_cart(self, user_id: int) -> Cart:
        cart = await self.get_cart_by_user(user_id)
        if not cart:
            cart = await self.create({"user_id": user_id})
            cart = await self.get_cart_by_user(user_id)
        return cart

    async def get_cart_item(
        self, cart_id: int, product_id: int
    ) -> CartItem | None:
        result = await self.session.scalar(
            select(CartItem).where(
                CartItem.cart_id == cart_id,
                CartItem.product_id == product_id
            )
        )
        return result

    async def add_item(
        self, cart_id: int, product_id: int, quantity: int
    ) -> CartItem:
        instance = CartItem(
            cart_id=cart_id,
            product_id=product_id,
            quantity=quantity
        )
        self.session.add(instance)
        await self.session.flush()
        result = await self.session.scalar(
            select(CartItem)
            .where(CartItem.id == instance.id)
            .options(selectinload(CartItem.product))
        )
        return result

    async def update_item_quantity(
        self, item_id: int, quantity: int
    ) -> CartItem | None:
        instance = await self.session.get(CartItem, item_id)
        if instance is None:
            return None
        setattr(instance, "quantity", quantity)
        await self.session.flush()
        await self.session.refresh(instance)
        return instance

    async def remove_item(self, item_id: int) -> bool:
        instance = await self.session.get(CartItem, item_id)
        if instance is None:
            return False
        await self.session.delete(instance)
        await self.session.flush()
        return True

    async def clear_cart(self, cart_id: int) -> None:
        await self.session.execute(
            delete(CartItem).where(CartItem.cart_id == cart_id)
        )
        await self.session.flush()

    async def get_item_by_id(self, item_id: int) -> CartItem | None:
        return await self.session.get(CartItem, item_id)
