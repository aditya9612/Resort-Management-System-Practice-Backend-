
from sqlalchemy import (
    Column,
    Integer,
    String,
    Date,
    DateTime,
    Numeric,
    Text,
    ForeignKey,
    Enum,
    Index,
    func,
)
from sqlalchemy.orm import relationship

from app.database import Base


class Booking(Base):
    __tablename__ = "bookings"

    # Primary Key
    id = Column(Integer, primary_key=True, autoincrement=True, index=True)

    # Booking Number
    booking_number = Column(String(30), unique=True, nullable=False, index=True)

    # Foreign Keys
    guest_id = Column(Integer, ForeignKey("guests.id"), nullable=False, index=True)
    room_id = Column(Integer, ForeignKey("rooms.id"), nullable=False, index=True)

    # Booking Dates
    check_in_date = Column(Date, nullable=False)
    check_out_date = Column(Date, nullable=False)

    # Guest Details
    adults = Column(Integer, nullable=False, default=1)
    children = Column(Integer, nullable=False, default=0)
    number_of_guests = Column(Integer, nullable=False, default=1)

    # Price Details
    total_nights = Column(Integer, nullable=False)
    price_per_night = Column(Numeric(10, 2), nullable=False)
    total_amount = Column(Numeric(10, 2), nullable=False)

    # Special Requests
    special_requests = Column(Text, nullable=True)

    # Booking Status
    status = Column(
        Enum(
            "PENDING",
            "PENDING_PAYMENT",
            "CONFIRMED",
            "CHECKED_IN",
            "CHECKED_OUT",
            "CANCELLED",
            name="booking_status",
        ),
        nullable=False,
        default="PENDING",
        index=True,
    )

    # Booking Source
    booking_source = Column(String(50), nullable=True)

    # Timestamps
    created_at = Column(DateTime, nullable=False, server_default=func.now())
    updated_at = Column(
        DateTime,
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
    )

    # Relationships
    guest = relationship("Guest", back_populates="bookings")
    room = relationship("Room", back_populates="bookings")
    payments = relationship("Payment", back_populates="booking")

    # Indexes
    __table_args__ = (
        Index("ix_bookings_dates", "check_in_date", "check_out_date"),
    )

    def __repr__(self):
        return (
            f"<Booking(id={self.id}, "
            f"booking_number='{self.booking_number}', "
            f"status='{self.status}')>"
        )
