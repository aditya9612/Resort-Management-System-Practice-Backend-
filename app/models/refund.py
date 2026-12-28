from datetime import datetime
from decimal import Decimal

from sqlalchemy import String, DateTime, Numeric, ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.connection import Base


class Refund(Base):
    __tablename__ = "refunds"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True,
        autoincrement=True
    )

    refund_number: Mapped[str] = mapped_column(
        String(50),
        unique=True,
        nullable=False
    )

    payment_id: Mapped[int] = mapped_column(
        ForeignKey("payments.id"),
        nullable=False,
        index=True
    )

    booking_id: Mapped[int] = mapped_column(
        ForeignKey("bookings.id"),
        nullable=False,
        index=True
    )

    amount: Mapped[Decimal] = mapped_column(
        Numeric(12, 2),
        nullable=False
    )

    refund_reason: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    refund_method: Mapped[str | None] = mapped_column(
        String(30),
        nullable=True
    )

    refund_status: Mapped[str] = mapped_column(
        String(30),
        default="PENDING",
        nullable=False
    )

    processed_by: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        nullable=False
    )

    processed_at: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        nullable=False
    )

    payment = relationship(
        "Payment",
        back_populates="refunds"
    )