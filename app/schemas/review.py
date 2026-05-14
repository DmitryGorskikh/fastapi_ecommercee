from datetime import datetime

from pydantic import BaseModel, Field, ConfigDict


class ReviewCreate(BaseModel):
    product_id: int = Field(
        ..., description="ID продукта"
    )
    grade: int = Field(
        ..., ge=1, le=5, description="Оценка"
    )
    comment: str | None = Field(
        None, description="Комментарий"
    )


class ReviewResponse(BaseModel):
    id: int
    user_id: int
    product_id: int
    grade: int
    comment: str | None
    is_active: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
