from datetime import datetime
from decimal import Decimal

from sqlalchemy import DateTime, ForeignKey, Numeric, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.connection import Base


class BookingDiscount(Base):
    __tablename__ = "booking_discounts"

    __table_args__ = (
        UniqueConstraint(
            "booking_id",
            "discount_id",
            name="uq_booking_discount"
        ),
    )

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True,
        autoincrement=True
    )

    booking_id: Mapped[int] = mapped_column(
        ForeignKey("bookings.id"),
        nullable=False,
        index=True
    )

    discount_id: Mapped[int] = mapped_column(
        ForeignKey("discounts.id"),
        nullable=False,
        index=True
    )

    discount_amount: Mapped[Decimal] = mapped_column(
        Numeric(12, 2),
        nullable=False
    )

    applied_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        nullable=False
    )

    booking = relationship(
        "Booking",
        back_populates="booking_discounts"
    )

    discount = relationship(
        "Discount",
        back_populates="booking_discounts"
    )
