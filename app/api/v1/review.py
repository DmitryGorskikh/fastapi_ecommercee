from fastapi import APIRouter, Depends

from app.core.dependencies import (
    get_current_buyer, get_review_service, get_current_user
)
from app.services.review import ReviewService
from app.schemas.review import ReviewCreate, ReviewResponse
from app.models.user import User

router = APIRouter(prefix="/reviews", tags=["Reviews"])


@router.get("/product/{product_id}", response_model=list[ReviewResponse])
async def get_reviews_by_product(
    product_id: int,
    skip: int = 0,
    limit: int = 100,
    service: ReviewService = Depends(get_review_service),
):
    return await service.get_by_product(product_id, skip, limit)


@router.get("/user/{user_id}", response_model=list[ReviewResponse])
async def get_reviews_by_user(
    user_id: int, service: ReviewService = Depends(get_review_service)
):
    return await service.get_by_user(user_id)


@router.post("/", response_model=ReviewResponse)
async def create(
    data: ReviewCreate,
    service: ReviewService = Depends(get_review_service),
    current_user: User = Depends(get_current_buyer)
):
    return await service.create(data, current_user.id)


@router.delete("/{review_id}", status_code=204)
async def delete_review(
    review_id: int,
    service: ReviewService = Depends(get_review_service),
    current_user: User = Depends(get_current_user)
):
    return await service.delete(review_id, current_user)
