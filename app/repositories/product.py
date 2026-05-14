from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from .base import BaseRepository, ActiveMixin
from app.models.product import Product


class ProductRepository(ActiveMixin, BaseRepository[Product]):

    def __init__(self, session: AsyncSession):
        super().__init__(Product, session)

    async def get_by_category(
        self, category_id: int,
        skip: int = 0, limit: int = 100
    ) -> list[Product]:
        result = await self.session.scalars(
            select(self.model).where(
                self.model.category_id == category_id,
                self.model.is_active.is_(True),
            )
        )
        return list(result.all())

    async def get_by_slug(self, slug: str) -> Product | None:
        result = await self.session.scalars(
            select(self.model).where(
                self.model.slug == slug
            )
        )
        return result.first()

    async def update_rating(self, product_id: int, new_rating: float) -> None:
        instance = await self.get_by_id(product_id)
        if instance is not None:
            setattr(instance, "rating", new_rating)
            await self.session.flush()

    async def check_stock(self, product_id: int, quantity: int) -> bool:
        product = await self.get_by_id(product_id)
        if product is None:
            return False
        return product.stock >= quantity
