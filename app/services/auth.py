from fastapi import HTTPException, status
from starlette.status import HTTP_400_BAD_REQUEST, HTTP_404_NOT_FOUND

from app.repositories.user import UserRepository
from app.schemas.user import UserCreate, TokenResponse
from app.core.auth import (
    hash_password,
    verify_password,
    create_access_token,
    create_refresh_token,
    decode_token,
)


class AuthService:

    def __init__(self, repo: UserRepository):
        self.repo = repo

    async def register(self, data: UserCreate):
        user_data = data.model_dump()
        if await self.repo.get_by_email(user_data["email"]):
            raise HTTPException(
                status_code=HTTP_400_BAD_REQUEST,
                detail="This email already exists"
            )
        user_data["hashed_password"] = hash_password(user_data.pop("password"))
        return await self.repo.create(user_data)

    async def login(self, email: str, password: str) -> TokenResponse:
        user = await self.repo.get_active_by_email(email)
        if not user or not verify_password(password, user.hashed_password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect email or password"
            )
        token_data = {"sub": user.email}
        return TokenResponse(
            access_token=create_access_token(token_data),
            refresh_token=create_refresh_token(token_data),
        )

    async def refresh(self, refresh_token: str) -> TokenResponse:
        try:
            payload = decode_token(refresh_token)
        except ValueError:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid refresh token"
            )
        if not payload.get("token_type") == "refresh":
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid refresh token"
            )
        email = payload.get("sub")
        if not await self.repo.get_active_by_email(email):
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        return TokenResponse(
            access_token=create_access_token({"sub": email}),
            refresh_token=create_refresh_token({"sub": email}),
        )
