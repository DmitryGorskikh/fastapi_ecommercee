from fastapi import HTTPException, status

from app.repositories.wishlist import WishListRepository


class WishListService:

    def __init__(self, repo: WishListRepository):
        self.repo = repo

    async def get_wishlist(self, user_id: int):
        return await self.repo.get_by_user(user_id)

    async def add_item(self, user_id: int, product_id: int):
        result = await self.repo.get_item(user_id, product_id)
        if result:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="This product already in wishlist"
            )
        return await self.repo.add_item(user_id, product_id)

    async def remove_item(self, user_id: int, product_id: int):
        result = await self.repo.get_item(user_id, product_id)
        if not result:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="This product not added"
            )
        return await self.repo.remove_item(user_id, product_id)
