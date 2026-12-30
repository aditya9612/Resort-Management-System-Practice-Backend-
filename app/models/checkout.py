
from datetime import datetime

from sqlalchemy import (
    DateTime,
    ForeignKey,
    Integer,
    Numeric,
    String,
    Text,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column

from app.database.connection import Base


class Checkout(Base):
    __tablename__ = "checkouts"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True
    )

    checkout_number: Mapped[str] = mapped_column(
        String(50),
        unique=True,
        nullable=False
    )

    booking_id: Mapped[int] = mapped_column(
        ForeignKey("bookings.id"),
        unique=True,
        nullable=False
    )

    checkin_id: Mapped[int] = mapped_column(
        ForeignKey("checkins.id"),
        unique=True,
        nullable=False
    )

    checked_out_by: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        nullable=False
    )

    actual_checkout_datetime: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False
    )

    extra_charges: Mapped[float] = mapped_column(
        Numeric(12, 2),
        default=0,
        nullable=False
    )

    damage_charges: Mapped[float] = mapped_column(
        Numeric(12, 2),
        default=0,
        nullable=False
    )

    total_additional_charges: Mapped[float] = mapped_column(
        Numeric(12, 2),
        default=0,
        nullable=False
    )

    notes: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        server_default=func.now(),
        nullable=False
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )
