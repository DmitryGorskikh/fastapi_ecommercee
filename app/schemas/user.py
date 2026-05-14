from pydantic import BaseModel, Field, ConfigDict, EmailStr


class UserCreate(BaseModel):
    email: EmailStr = Field(
        ..., description="Email пользователя"
    )
    password: str = Field(
        ..., min_length=8, description="Пароль (минимум 8 символов)"
    )
    role: str = Field(
        default="buyer", pattern="^(buyer|seller)$",
        description="Роль: 'buyer' или 'seller'"
    )


class UserResponse(BaseModel):
    id: int = Field(
        ..., description="ID пользователя"
    )
    email: EmailStr = Field(
        ..., description="Email пользователя"
    )
    is_active: bool = Field(
        ..., description="активен ли пользователь"
    )
    role: str = Field(
        ..., description="Роль пользователя"
    )

    model_config = ConfigDict(from_attributes=True)


class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"


class RefreshTokenRequest(BaseModel):
    refresh_token: str
