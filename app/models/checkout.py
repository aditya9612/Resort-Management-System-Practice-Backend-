
from sqlalchemy import (
    Column,
    Integer,
    DateTime,
    Numeric,
    ForeignKey,
    Text,
    String
)
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database import Base


class CheckOut(Base):

    __tablename__ = "checkouts"

    id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    booking_id = Column(
        Integer,
        ForeignKey("bookings.id"),
        nullable=False,
        unique=True,
        index=True
    )

    guest_id = Column(
        Integer,
        ForeignKey("guests.id"),
        nullable=False,
        index=True
    )

    room_id = Column(
        Integer,
        ForeignKey("rooms.id"),
        nullable=False,
        index=True
    )

    actual_checkout_time = Column(
        DateTime,
        nullable=False,
        server_default=func.now()
    )

    room_charges = Column(
        Numeric(10, 2),
        nullable=False,
        default=0
    )

    food_charges = Column(
        Numeric(10, 2),
        nullable=False,
        default=0
    )

    service_charges = Column(
        Numeric(10, 2),
        nullable=False,
        default=0
    )

    extra_charges = Column(
        Numeric(10, 2),
        nullable=False,
        default=0
    )

    discount = Column(
        Numeric(10, 2),
        nullable=False,
        default=0
    )

    tax_amount = Column(
        Numeric(10, 2),
        nullable=False,
        default=0
    )

    final_amount = Column(
        Numeric(10, 2),
        nullable=False,
        default=0
    )

    payment_status = Column(
        String(30),
        nullable=False,
        default="PENDING"
    )

    notes = Column(
        Text,
        nullable=True
    )

    checked_out_by = Column(
        String(100),
        nullable=True
    )

    created_at = Column(
        DateTime,
        nullable=False,
        server_default=func.now()
    )

    booking = relationship("Booking")
    guest = relationship("Guest")
    room = relationship("Room")

    def __repr__(self):

        return (
            f"<CheckOut("
            f"id={self.id}, "
            f"booking_id={self.booking_id}, "
            f"final_amount={self.final_amount}"
            f")>"
        )
