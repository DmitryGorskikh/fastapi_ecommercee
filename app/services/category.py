from fastapi import HTTPException, status

from app.repositories.category import CategoryRepository
from app.schemas.category import CategoryCreate, CategoryUpdate


class CategoryService:

    def __init__(self, repo: CategoryRepository):
        self.repo = repo

    async def get_all(self, skip: int = 0, limit: int = 100):
        return await self.repo.get_all(skip, limit)

    async def get_by_id(self, id: int):
        result = await self.repo.get_by_id(id)
        if result is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Category with id={id} not found"
            )
        return result

    async def create(self, data: CategoryCreate):
        return await self.repo.create(data.model_dump())

    async def update(self, id: int, data: CategoryUpdate):
        result = await self.repo.update(id, data.model_dump(exclude_none=True))
        if result is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Category with id={id} not found"
            )
        return result

    async def delete(self, id: int):
        deleted = await self.repo.soft_delete(id)
        if not deleted:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Category with id={id} not found"
            )
