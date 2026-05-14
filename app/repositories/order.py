from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import selectinload

from .base import BaseRepository
from app.models.order import Order, OrderItem


class OrderRepository(BaseRepository[Order]):
    def __init__(self, session: AsyncSession):
        super().__init__(Order, session)

    async def get_by_user(
        self, user_id: int, skip: int = 0, limit: int = 100
    ) -> list[Order]:
        result = await self.session.scalars(
            select(Order)
            .where(Order.user_id == user_id).options(
                selectinload(self.model.items).selectinload(
                    OrderItem.product
                )
            ).offset(skip).limit(limit)
        )
        return list(result.all())

    async def get_by_id_with_items(self, order_id: int):
        result = await self.session.scalar(
            select(self.model).where(
                self.model.id == order_id
            ).options(selectinload(self.model.items).selectinload(
                OrderItem.product
            ))
        )
        return result

    async def create_from_cart(
        self, user_id: int, cart_items: list
    ) -> Order:
        total_amount = sum(
            item.product.price * item.quantity for item in cart_items
        )
        order = await self.create(
            {"user_id": user_id, "total_amount": total_amount}
        )

        for item in cart_items:
            order_item = OrderItem(
                quantity=item.quantity,
                unit_price=item.product.price,
                total_price=item.quantity * item.product.price,
                product_id=item.product_id,
                order_id=order.id,
            )
            self.session.add(order_item)

        await self.session.flush()
        order_id = order.id
        self.session.expire(order)
        return await self.get_by_id_with_items(order_id)
