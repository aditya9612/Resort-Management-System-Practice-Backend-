
from datetime import datetime, date
from decimal import Decimal

from sqlalchemy import (
    Date,
    DateTime,
    ForeignKey,
    Integer,
    Numeric,
    String,
    Text,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.connection import Base


class Booking(Base):
    __tablename__ = "bookings"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True,
        autoincrement=True
    )

    booking_number: Mapped[str] = mapped_column(
        String(50), unique=True, nullable=False, index=True
    )

    guest_id: Mapped[int] = mapped_column(
        ForeignKey("guests.id"), nullable=False, index=True
    )

    room_id: Mapped[int] = mapped_column(
        ForeignKey("rooms.id"), nullable=False, index=True
    )

    booking_date: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, nullable=False
    )

    check_in_date: Mapped[date] = mapped_column(
        Date, nullable=False
    )

    check_out_date: Mapped[date] = mapped_column(
        Date, nullable=False
    )

    adults: Mapped[int] = mapped_column(
        Integer, default=1, nullable=False
    )

    children: Mapped[int] = mapped_column(
        Integer, default=0, nullable=False
    )

    number_of_nights: Mapped[int] = mapped_column(
        Integer, nullable=False
    )

    price_per_night: Mapped[Decimal] = mapped_column(
        Numeric(12, 2), nullable=False
    )

    subtotal: Mapped[Decimal] = mapped_column(
        Numeric(12, 2), nullable=False
    )

    discount_amount: Mapped[Decimal] = mapped_column(
        Numeric(12, 2), default=Decimal("0.00"), nullable=False
    )

    tax_amount: Mapped[Decimal] = mapped_column(
        Numeric(12, 2), default=Decimal("0.00"), nullable=False
    )

    total_amount: Mapped[Decimal] = mapped_column(
        Numeric(12, 2), nullable=False
    )

    booking_status: Mapped[str] = mapped_column(
        String(30), default="PENDING", nullable=False
    )

    special_requests: Mapped[str | None] = mapped_column(
        Text, nullable=True
    )

    created_by: Mapped[int] = mapped_column(
        ForeignKey("users.id"), nullable=False, index=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, nullable=False
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
        nullable=False
    )

    # Relationships
    guest = relationship("Guest", back_populates="bookings")

    room = relationship("Room", back_populates="bookings")

    booking_guests = relationship(
        "BookingGuest", back_populates="booking"
    )

    status_history = relationship(
        "BookingStatusHistory", back_populates="booking"
    )

    cancellation = relationship(
        "BookingCancellation",
        back_populates="booking",
        uselist=False
    )

    booking_discounts = relationship(
        "BookingDiscount", back_populates="booking"
    )

    payments = relationship(
        "Payment", back_populates="booking"
    )