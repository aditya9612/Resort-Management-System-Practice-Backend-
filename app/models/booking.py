<<<<<<< HEAD

from sqlalchemy import (
    Column,
    Integer,
    String,
    Date,
    DateTime,
    Numeric,
    ForeignKey,
    Enum,
    Text,
    Index
)

from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database import Base


class Booking(Base):

    __tablename__ = "bookings"

    # Primary Key
    id = Column(
        Integer,
        primary_key=True,
        autoincrement=True,
        index=True
    )

    # User who created the booking
    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=True,
        index=True
    )

    # Booking Number
    booking_number = Column(
        String(30),
        unique=True,
        nullable=False,
        index=True
    )

    # Guest Foreign Key
    guest_id = Column(
        Integer,
        ForeignKey("guests.id"),
        nullable=False,
        index=True
    )

    # Room Foreign Key
    room_id = Column(
        Integer,
        ForeignKey("rooms.id"),
        nullable=False,
        index=True
    )

    # Booking Dates
    check_in_date = Column(Date, nullable=False)
    check_out_date = Column(Date, nullable=False)

    # Guest Details
    adults = Column(Integer, nullable=False, default=1)
    children = Column(Integer, nullable=False, default=0)

    # Booking Price Details
    total_nights = Column(Integer, nullable=False)

    price_per_night = Column(
        Numeric(10, 2),
        nullable=False
    )

    total_amount = Column(
        Numeric(10, 2),
        nullable=False
    )

    # Special Requests
    special_requests = Column(Text, nullable=True)

    # Booking Status
    status = Column(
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
    booking_source = Column(String(50), nullable=True)

    # Timestamps
    created_at = Column(
        DateTime,
        nullable=False,
        server_default=func.now()
    )

    updated_at = Column(
        DateTime,
        nullable=False,
        server_default=func.now(),
        onupdate=func.now()
    )

    # Relationships
    guest = relationship(
        "Guest",
        back_populates="bookings"
    )

    room = relationship(
        "Room",
        back_populates="bookings"
    )

    payments = relationship(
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
=======
from datetime import date
from sqlalchemy import Date, ForeignKey, String, Numeric
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.core.database import Base

class Booking(Base):
    __tablename__ = "bookings"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    guest_id: Mapped[int] = mapped_column(ForeignKey("guests.id"), nullable=False)
    room_id: Mapped[int] = mapped_column(ForeignKey("rooms.id"), nullable=False)
    check_in: Mapped[date] = mapped_column(Date, nullable=False)
    check_out: Mapped[date] = mapped_column(Date, nullable=False)
    number_of_guests: Mapped[int] = mapped_column(nullable=False, default=1)
    total_amount: Mapped[float] = mapped_column(Numeric(10, 2), nullable=False)
    status: Mapped[str] = mapped_column(String(30), nullable=False, default="PENDING_PAYMENT")

    guest = relationship("Guest", back_populates="bookings")
    room = relationship("Room")
    payments = relationship("Payment", back_populates="booking")
>>>>>>> origin/yukta1
