from pydantic import BaseModel, Field, ConfigDict


class CategoryCreate(BaseModel):
    name: str = Field(
        ..., min_length=3, max_length=100,
        description="Название категории (3-100 символов)"
    )
    parent_id: int | None = Field(
        None, description="ID родительской категории, если есть"
    )


class CategoryUpdate(BaseModel):
    name: str | None = Field(
        None, min_length=3, max_length=100,
        description="Название категории (3-100 символов)"
    )
    parent_id: int | None = Field(
        None, description="ID родительской категории, если есть"
    )


class CategoryResponse(BaseModel):
    id: int = Field(..., description="ID категории")
    name: str = Field(..., description="Название категории")
    parent_id: int | None = Field(
        None, description="ID родительской категории"
    )
    is_active: bool = Field(..., description="Активна ли категория")

    model_config = ConfigDict(from_attributes=True)
