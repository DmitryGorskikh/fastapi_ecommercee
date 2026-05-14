from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_async_db
from app.core.auth import decode_token
from app.models.user import User
from app.repositories.cart import CartRepository
from app.repositories.order import OrderRepository
from app.repositories.user import UserRepository
from app.repositories.category import CategoryRepository
from app.repositories.product import ProductRepository
from app.services.auth import AuthService
from app.services.cart import CartService
from app.services.category import CategoryService
from app.services.order import OrderService
from app.services.product import ProductService
from app.repositories.review import ReviewRepository
from app.services.review import ReviewService
from app.repositories.wishlist import WishListRepository
from app.services.wishlist import WishListService

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")


async def get_db(
    session: AsyncSession = Depends(get_async_db)
) -> AsyncSession:
    return session


def get_user_repo(
    db: AsyncSession = Depends(get_db)
) -> UserRepository:
    return UserRepository(db)


def get_category_repo(
    db: AsyncSession = Depends(get_db)
) -> CategoryRepository:
    return CategoryRepository(db)


def get_product_repo(
    db: AsyncSession = Depends(get_db)
) -> ProductRepository:
    return ProductRepository(db)


def get_review_repo(db: AsyncSession = Depends(get_db)) -> ReviewRepository:
    return ReviewRepository(db)


def get_cart_repo(db: AsyncSession = Depends(get_db)) -> CartRepository:
    return CartRepository(db)


def get_order_repo(db: AsyncSession = Depends(get_db)) -> OrderRepository:
    return OrderRepository(db)


def get_wishlist_repo(
    db: AsyncSession = Depends(get_db)
) -> WishListRepository:
    return WishListRepository(db)


def get_auth_service(
    repo: UserRepository = Depends(get_user_repo)
) -> AuthService:
    return AuthService(repo)


def get_category_service(
    repo: CategoryRepository = Depends(get_category_repo)
) -> CategoryService:
    return CategoryService(repo)


def get_product_service(
    repo: ProductRepository = Depends(get_product_repo)
) -> ProductService:
    return ProductService(repo)


def get_review_service(
    repo: ReviewRepository = Depends(get_review_repo)
) -> ReviewService:
    return ReviewService(repo)


def get_cart_service(
    repo: CartRepository = Depends(get_cart_repo),
    product_repo: ProductRepository = Depends(get_product_repo)
):
    return CartService(repo, product_repo)


def get_order_service(
    order_repo: OrderRepository = Depends(get_order_repo),
    cart_repo: CartRepository = Depends(get_cart_repo),
    product_repo: ProductRepository = Depends(get_product_repo)
) -> OrderService:
    return OrderService(order_repo, cart_repo, product_repo)


def get_wishlist_service(
    repo: WishListRepository = Depends(get_wishlist_repo)
) -> WishListService:
    return WishListService(repo)


async def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: AsyncSession = Depends(get_db),
) -> User:
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = decode_token(token)
    except ValueError:
        raise credentials_exception

    if payload.get("token_type") != "access":
        raise credentials_exception

    email: str | None = payload.get("sub")
    if not email:
        raise credentials_exception

    repo = UserRepository(db)
    user = await repo.get_active_by_email(email)
    if not user:
        raise credentials_exception
    return user


async def get_current_seller(
    current_user: User = Depends(get_current_user),
) -> User:
    if current_user.role.value != "seller":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only sellers can perform this action"
        )
    return current_user


async def get_current_buyer(
    current_user: User = Depends(get_current_user),
) -> User:
    if current_user.role.value != "buyer":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only buyers can perform this action"
        )
    return current_user
