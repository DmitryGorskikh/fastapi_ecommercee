from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from .base import BaseRepository
from app.models.user import User


class UserRepository(BaseRepository[User]):

    def __init__(self, session: AsyncSession):
        super().__init__(User, session)

    async def get_by_email(self, email: str) -> User | None:
        result = await self.session.scalars(
            select(self.model).where(self.model.email == email)
        )
        return result.first()

    async def get_active_by_email(self, email: str) -> User | None:
        result = await self.session.scalars(
            select(self.model).where(
                self.model.email == email,
                self.model.is_active.is_(True)
            )
        )
        return result.first()
