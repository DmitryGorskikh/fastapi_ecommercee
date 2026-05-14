from fastapi import HTTPException, status

from app.repositories.review import ReviewRepository
from app.schemas.review import ReviewCreate


class ReviewService:

    def __init__(self, repo: ReviewRepository):
        self.repo = repo

    async def get_by_product(
        self, product_id: int, skip: int, limit: int
    ):
        return await self.repo.get_by_product(product_id, skip, limit)

    async def get_by_user(self, user_id: int):
        return await self.repo.get_by_user(user_id)

    async def create(self, data: ReviewCreate, user_id: int):
        review_data = data.model_dump()
        review_data["user_id"] = user_id
        review = await self.repo.create(review_data)
        await self.repo.update_product_rating(data.product_id)
        return review

    async def delete(self, id: int, current_user):
        review = await self.repo.get_by_id(id)
        if not review:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
        if review.user_id != current_user.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Only owner can delete this review"
            )
        return await self.repo.soft_delete(id)
