from fastapi import HTTPException, status

from app.repositories.order import OrderRepository
from app.repositories.cart import CartRepository
from app.models.order import Order, OrderStatus
from app.repositories.product import ProductRepository


class OrderService:
    def __init__(
        self, order_repo: OrderRepository, cart_repo: CartRepository,
        product_repo: ProductRepository
    ):
        self.order_repo = order_repo
        self.cart_repo = cart_repo
        self.product_repo = product_repo

    async def get_orders(
        self, user_id: int, skip: int, limit: int
    ) -> list[Order]:
        return await self.order_repo.get_by_user(user_id, skip, limit)

    async def get_order(
        self, order_id: int, user_id: int
    ) -> Order:
        order = await self.order_repo.get_by_id_with_items(order_id)
        if not order:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Order with id={order_id} not found"
            )
        if order.user_id != user_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Only order owner can access this order"
            )
        return order

    async def create_order(self, user_id: int) -> Order:
        cart = await self.cart_repo.get_cart_by_user(user_id)
        if not cart or not cart.items:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Cart is empty"
            )
        for item in cart.items:
            if item.product.stock < item.quantity:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Not enough stock for '{item.product.name}'. "
                    f"Available: {item.product.stock}"
                )

        order = await self.order_repo.create_from_cart(user_id, cart.items)

        for item in cart.items:
            await self.product_repo.update(
                item.product_id,
                {"stock": item.product.stock - item.quantity}
            )

        await self.cart_repo.clear_cart(cart.id)
        return order

    async def cancel_order(self, order_id: int, user_id: int):
        order = await self.get_order(order_id, user_id)
        if order.status != OrderStatus.pending:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Cancel is not availible"
            )
        return await self.order_repo.update(
            order.id, {"status": "cancelled"}
        )
