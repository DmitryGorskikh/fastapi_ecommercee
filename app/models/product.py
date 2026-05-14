from decimal import Decimal

from sqlalchemy import String, Boolean, ForeignKey, Numeric, Text, Index
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base, TimestampMixin


class Product(Base, TimestampMixin):
    __tablename__ = "products"

    __table_args__ = (
        Index("ix_products_category_active", "category_id", "is_active"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    slug: Mapped[str] = mapped_column(
        String(200), unique=True, nullable=False,
        index=True
    )
    name: Mapped[str] = mapped_column(
        String(200), nullable=False, index=True
    )
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    price: Mapped[Decimal] = mapped_column(
        Numeric(10, 2), nullable=False
    )
    stock: Mapped[int] = mapped_column(nullable=False, default=0)
    image_url: Mapped[str | None] = mapped_column(String(500), nullable=True)
    is_active: Mapped[bool] = mapped_column(
        Boolean, nullable=False, default=True
    )
    rating: Mapped[float] = mapped_column(nullable=False, default=0.0)

    category_id: Mapped[int] = mapped_column(
        ForeignKey("categories.id", ondelete="RESTRICT"), nullable=False
    )
    seller_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="RESTRICT"), nullable=False
    )

    category: Mapped["Category"] = relationship(
        back_populates="products", lazy="noload"
    )
    seller: Mapped["User"] = relationship(
        back_populates="products", lazy="noload"
    )
    reviews: Mapped[list["Review"]] = relationship(
        back_populates="product",
        lazy="noload",
        cascade="all, delete-orphan",
    )
    cart_items: Mapped[list["CartItem"]] = relationship(
        back_populates="product", lazy="noload"
    )
    order_items: Mapped[list["OrderItem"]] = relationship(
        back_populates="product", lazy="noload"
    )
    wishlist_items: Mapped[list["WishlistItem"]] = relationship(
        back_populates="product", lazy="noload"
    )
