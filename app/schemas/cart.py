from decimal import Decimal

from pydantic import BaseModel, Field, ConfigDict

from .product import ProductResponse


class CartItemCreate(BaseModel):
    product_id: int = Field(
        ..., description="ID продукта"
    )
    quantity: int = Field(
        ..., ge=1, description="количество"
    )


class CartItemUpdate(BaseModel):
    quantity: int = Field(
        ..., ge=1, description="количество"
    )


class CartItemResponse(BaseModel):
    id: int
    quantity: int
    product: ProductResponse

    model_config = ConfigDict(from_attributes=True)


class CartResponse(BaseModel):
    user_id: int
    items: list[CartItemResponse]
    total_quantity: int
    total_price: Decimal

    model_config = ConfigDict(from_attributes=True)
