from sqlalchemy import String, Boolean, Enum as SAEnum
from sqlalchemy.orm import Mapped, mapped_column, relationship
import enum

from app.db.base import Base, TimestampMixin


class UserRole(str, enum.Enum):
    buyer = "buyer"
    seller = "seller"
    admin = "admin"


class User(Base, TimestampMixin):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(
        String(255), unique=True, nullable=False, index=True
    )
    hashed_password: Mapped[str] = mapped_column(
        String(255), nullable=False
    )
    role: Mapped[UserRole] = mapped_column(
        SAEnum(UserRole, name="userrole"), nullable=False,
        default=UserRole.buyer
    )
    is_active: Mapped[bool] = mapped_column(
        Boolean, nullable=False, default=True
    )

    products: Mapped[list["Product"]] = relationship(
        back_populates="seller", lazy="noload"
    )
    reviews: Mapped[list["Review"]] = relationship(
        back_populates="user", lazy="noload"
    )
    cart: Mapped["Cart"] = relationship(
        back_populates="user", lazy="noload", uselist=False
    )
    orders: Mapped[list["Order"]] = relationship(
        back_populates="user", lazy="noload"
    )
    wishlist_items: Mapped[list["WishlistItem"]] = relationship(
        back_populates="user", lazy="noload"
    )
