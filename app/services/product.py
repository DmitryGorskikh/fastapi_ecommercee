from fastapi import HTTPException, status

from app.repositories.product import ProductRepository
from app.schemas.product import ProductCreate, ProductUpdate


class ProductService:

    def __init__(self, repo: ProductRepository):
        self.repo = repo

    async def get_all(self, skip: int = 0, limit: int = 100):
        return await self.repo.get_all(skip, limit)

    async def get_by_id(self, id: int):
        result = await self.repo.get_by_id(id)
        if result is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Product with id={id} not found"
            )
        return result

    async def get_by_category(
        self, category_id: int,
        skip: int = 0, limit: int = 100
    ):
        return await self.repo.get_by_category(
            category_id, skip, limit
        )

    async def get_by_slug(self, slug: str):
        result = await self.repo.get_by_slug(slug)
        if result is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Product with slug={slug} not found"
            )
        return result

    async def create(self, data: ProductCreate, seller_id: int):
        product_data = data.model_dump()
        product_data['seller_id'] = seller_id
        return await self.repo.create(product_data)

    async def update(self, id: int, data: ProductUpdate, current_user):
        product = await self.get_by_id(id)
        if product.seller_id != current_user.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Only owner can change product"
            )
        return await self.repo.update(id, data.model_dump(exclude_none=True))

    async def delete(self, id: int, current_user):
        product = await self.get_by_id(id)
        if product.seller_id != current_user.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Only owner can delete this product"
            )
        if not product.is_active:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Product is already inactive"
            )
        return await self.repo.soft_delete(id)

    async def validate_stock(
        self, product_id: int, quantity: int
    ) -> None:
        check_stock = await self.repo.check_stock(product_id, quantity)
        if not check_stock:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Not enough stock for product {product_id}"
            )
