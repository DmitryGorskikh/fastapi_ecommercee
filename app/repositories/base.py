from typing import Generic, TypeVar, Type

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.db.base import Base

T = TypeVar("T", bound=Base)


class BaseRepository(Generic[T]):
    def __init__(self, model: Type[T], session: AsyncSession):
        self.model = model
        self.session = session

    async def get_by_id(self, id: int) -> T | None:
        return await self.session.get(self.model, id)

    async def get_all(self, skip: int = 0, limit: int = 100) -> list[T]:
        result = await self.session.scalars(
            select(self.model).offset(skip).limit(limit)
        )
        return list(result.all())

    async def create(self, data: dict) -> T:
        instance = self.model(**data)
        self.session.add(instance)
        await self.session.flush()
        await self.session.refresh(instance)
        return instance

    async def update(self, id: int, data: dict) -> T | None:
        instance = await self.get_by_id(id)
        if instance is None:
            return None
        for field, value in data.items():
            if value is not None:
                setattr(instance, field, value)
        self.session.add(instance)
        await self.session.flush()
        await self.session.refresh(instance)
        return instance

    async def delete(self, id: int) -> bool:
        instance = await self.get_by_id(id)
        if instance is None:
            return False
        await self.session.delete(instance)
        await self.session.flush()
        return True


class ActiveMixin:
    """
    Добавляет методы для моделей с полем is_active.
    Наследуется вместе с BaseRepository.
    """

    session: AsyncSession
    model: type

    async def get_active_all(
        self, skip: int = 0, limit: int = 100
    ) -> list:
        result = await self.session.scalars(
            select(self.model)
            .where(self.model.is_active.is_(True))
            .offset(skip)
            .limit(limit)
        )
        return list(result.all())

    async def soft_delete(self, id: int) -> bool:
        instance = await self.get_by_id(id)
        if instance is None:
            return False
        setattr(instance, "is_active", False)
        await self.session.flush()
        return True
