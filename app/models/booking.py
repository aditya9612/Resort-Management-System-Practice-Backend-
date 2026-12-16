
from datetime import date, datetime
from decimal import Decimal

from sqlalchemy import (
    Date,
    DateTime,
    Enum,
    ForeignKey,
    Index,
    Integer,
    Numeric,
    String,
    Text,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func

from app.database import Base


class Booking(Base):
    __tablename__ = "bookings"

    # Primary Key
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True,
        index=True
    )

    # User Foreign Key
    user_id: Mapped[int | None] = mapped_column(
        ForeignKey("users.id"),
        nullable=True,
        index=True
    )

    # Booking Number
    booking_number: Mapped[str] = mapped_column(
        String(30),
        unique=True,
        nullable=False,
        index=True
    )

    # Guest Foreign Key
    guest_id: Mapped[int] = mapped_column(
        ForeignKey("guests.id"),
        nullable=False,
        index=True
    )

    # Room Foreign Key
    room_id: Mapped[int] = mapped_column(
        ForeignKey("rooms.id"),
        nullable=False,
        index=True
    )

    # Booking Dates
    check_in_date: Mapped[date] = mapped_column(
        Date,
        nullable=False
    )

    check_out_date: Mapped[date] = mapped_column(
        Date,
        nullable=False
    )

    # Guest Details
    adults: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=1
    )

    children: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=0
    )

    # Price Details
    total_nights: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    price_per_night: Mapped[Decimal] = mapped_column(
        Numeric(10, 2),
        nullable=False
    )

    total_amount: Mapped[Decimal] = mapped_column(
        Numeric(10, 2),
        nullable=False
    )

    # Special Requests
    special_requests: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    # Booking Status
    status: Mapped[str] = mapped_column(
        Enum(
            "PENDING",
            "CONFIRMED",
            "CHECKED_IN",
            "CHECKED_OUT",
            "CANCELLED",
            name="booking_status"
        ),
        nullable=False,
        default="PENDING",
        index=True
    )

    # Booking Source
    booking_source: Mapped[str | None] = mapped_column(
        String(50),
        nullable=True
    )

    # Timestamps
    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.now()
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.now(),
        onupdate=func.now()
    )

    # Relationships
    guest: Mapped["Guest"] = relationship(
        "Guest",
        back_populates="bookings"
    )

    room: Mapped["Room"] = relationship(
        "Room",
        back_populates="bookings"
    )

    payments: Mapped[list["Payment"]] = relationship(
        "Payment",
        back_populates="booking"
    )

    # Database Indexes
    __table_args__ = (
        Index(
            "ix_bookings_dates",
            "check_in_date",
            "check_out_date"
        ),
    )

    def __repr__(self):
        return (
            f"<Booking("
            f"id={self.id}, "
            f"booking_number='{self.booking_number}', "
            f"status='{self.status}'"
            f")>"
        )
