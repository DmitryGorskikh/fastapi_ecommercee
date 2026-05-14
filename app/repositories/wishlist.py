from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, delete
from sqlalchemy.orm import selectinload

from .base import BaseRepository
from app.models.wishlist import WishlistItem


class WishListRepository(BaseRepository[WishlistItem]):
    def __init__(self, session: AsyncSession):
        super().__init__(WishlistItem, session)

    async def get_by_user(self, user_id: int):
        result = await self.session.scalars(
            select(self.model).where(
                self.model.user_id == user_id
            ).options(selectinload(self.model.product))
        )
        return list(result.all())

    async def get_item(self, user_id: int, product_id: int):
        result = await self.session.scalar(
            select(self.model).where(
                self.model.product_id == product_id,
                self.model.user_id == user_id
            )
        )
        return result

    async def add_item(self, user_id: int, product_id: int):
        return await self.create(
            {"user_id": user_id, "product_id": product_id}
        )

    async def remove_item(self, user_id: int, product_id: int):
        return await self.session.execute(
            delete(self.model).where(
                self.model.product_id == product_id,
                self.model.user_id == user_id
            )
        )
