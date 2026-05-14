from decimal import Decimal

import enum
from sqlalchemy import ForeignKey, Numeric, Enum as SAEnum, Index
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base, TimestampMixin


class OrderStatus(str, enum.Enum):
    pending = "pending"       # ожидает оплаты
    paid = "paid"             # оплачен
    shipped = "shipped"       # отправлен
    delivered = "delivered"   # доставлен
    cancelled = "cancelled"   # отменён


class Order(Base, TimestampMixin):
    __tablename__ = "orders"

    __table_args__ = (
        Index("ix_orders_user_status", "user_id", "status"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    status: Mapped[OrderStatus] = mapped_column(
        SAEnum(OrderStatus, name="orderstatus"),
        nullable=False,
        default=OrderStatus.pending,
    )
    total_amount: Mapped[Decimal] = mapped_column(
        Numeric(12, 2), nullable=False
    )
    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="RESTRICT"), nullable=False
    )

    user: Mapped["User"] = relationship(back_populates="orders", lazy="noload")
    items: Mapped[list["OrderItem"]] = relationship(
        back_populates="order",
        lazy="noload",
        cascade="all, delete-orphan",
    )


class OrderItem(Base, TimestampMixin):
    __tablename__ = "order_items"

    id: Mapped[int] = mapped_column(primary_key=True)
    quantity: Mapped[int] = mapped_column(nullable=False)
    unit_price: Mapped[Decimal] = mapped_column(
        Numeric(10, 2), nullable=False
    )
    total_price: Mapped[Decimal] = mapped_column(
        Numeric(12, 2), nullable=False
    )

    order_id: Mapped[int] = mapped_column(
        ForeignKey("orders.id", ondelete="CASCADE"), nullable=False
    )
    product_id: Mapped[int] = mapped_column(
        ForeignKey("products.id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )

    order: Mapped["Order"] = relationship(back_populates="items", lazy="noload")
    product: Mapped["Product"] = relationship(
        back_populates="order_items", lazy="noload"
    )
