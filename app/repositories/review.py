from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func

from .base import BaseRepository, ActiveMixin
from app.models.review import Review


class ReviewRepository(ActiveMixin, BaseRepository[Review]):

    def __init__(self, session: AsyncSession):
        super().__init__(Review, session)

    async def get_by_product(
        self, product_id: int, skip: int, limit: int
    ) -> list[Review]:
        result = await self.session.scalars(
            select(self.model)
            .where(
                self.model.is_active.is_(True),
                self.model.product_id == product_id
            )
            .offset(skip)
            .limit(limit)
        )
        return list(result.all())

    async def get_by_user(self, user_id: int) -> list[Review]:
        result = await self.session.scalars(
            select(self.model)
            .where(
                self.model.is_active.is_(True),
                self.model.user_id == user_id
            )
        )
        return list(result.all())

    async def get_average_rating(self, product_id: int) -> float:
        result = await select(func.avg(self.model.grade)).where(
            self.model.product_id == product_id,
            self.model.is_active.is_(True)
        )
        avg = result.scalar()
        return float(avg) if avg is not None else 0.0

    async def update_product_rating(self, product_id: int) -> None:
        from app.models.product import Product
        avg = await self.get_average_rating(product_id)
        product = await self.session.get(Product, product_id)
        if product is not None:
            setattr(product, "rating", avg)
            await self.session.flush()
