from pydantic import BaseModel, Field, ConfigDict
from decimal import Decimal


class ProductCreate(BaseModel):
    name: str = Field(
        ..., min_length=3, max_length=200,
        description="Назвние продукта"
    )
    description: str | None = Field(
        None, max_length=1000,
        description="Описание продукта, если есть"
    )
    price: Decimal = Field(
        ..., gt=0, description="Цена товара"
    )
    stock: int = Field(
        ..., ge=0, description="Количество товара"
    )
    category_id: int = Field(
        ..., description="ID категории товара"
    )
    slug: str = Field(
        ..., min_length=3, max_length=200
    )


class ProductUpdate(BaseModel):
    name: str | None = Field(
        None, min_length=3, max_length=50,
        description="Назвние продукта"
    )
    description: str | None = Field(
        None, max_length=1000,
        description="Описание продукта, если есть"
    )
    price: Decimal | None = Field(
        None, gt=0, description="Цена товара"
    )
    stock: int | None = Field(
        None, ge=0, description="Количество товара"
    )
    category_id: int | None = Field(
        None, description="ID категории товара"
    )
    slug: str | None = Field(
        None, min_length=3, max_length=200
    )


class ProductResponse(BaseModel):
    id: int = Field(..., description="ID товара")
    name: str = Field(
        ..., description="Назвние продукта"
    )
    description: str | None = Field(
        None, description="Описание продукта, если есть"
    )
    price: Decimal = Field(
        ..., description="Цена товара"
    )
    stock: int = Field(
        ..., description="Количество товара"
    )
    image_url: str | None = Field(
        None, description="Фото товара"
    )
    is_active: bool = Field(
        ..., description="Доступен ли товар"
    )
    rating: float = Field(
        ..., description="Рейтинг товара"
    )
    category_id: int = Field(
        ..., description="ID категории товара"
    )
    seller_id: int = Field(
        ..., description="ID продавца"
    )
    slug: str = Field(
        ..., description="URL-slug товара"
    )

    model_config = ConfigDict(from_attributes=True)


class ProductListResponse(BaseModel):
    items: list[ProductResponse] = Field(
        description="Товары для текущей страницы"
    )
    total: int = Field(
        ge=0, description="Общее количество товаров"
    )
    page: int = Field(
        ge=1, description="Номер текущей страницы"
    )
    page_size: int = Field(
        ge=1, description="Количество элементов на странице"
    )
