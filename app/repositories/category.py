from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from .base import BaseRepository, ActiveMixin
from app.models.category import Category


class CategoryRepository(ActiveMixin, BaseRepository[Category]):
    def __init__(self, session: AsyncSession):
        super().__init__(Category, session)

    async def get_children(self, parent_id: int) -> list[Category]:
        result = await self.session.scalars(
            select(self.model).where(self.model.parent_id == parent_id)
        )
        return list(result.all())
