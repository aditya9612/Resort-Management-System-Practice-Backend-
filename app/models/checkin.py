
from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    ForeignKey,
    Text,
    Index
)
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database import Base


class CheckIn(Base):

    __tablename__ = "checkins"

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

    actual_checkin_time = Column(
        DateTime,
        nullable=False,
        server_default=func.now()
    )

    id_proof_type = Column(
        String(50),
        nullable=True
    )

    id_proof_number = Column(
        String(100),
        nullable=True
    )

    number_of_guests = Column(
        Integer,
        nullable=False,
        default=1
    )

    notes = Column(
        Text,
        nullable=True
    )

    checked_in_by = Column(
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

    __table_args__ = (
        Index(
            "ix_checkins_room_time",
            "room_id",
            "actual_checkin_time"
        ),
    )

    def __repr__(self):

        return (
            f"<CheckIn("
            f"id={self.id}, "
            f"booking_id={self.booking_id}, "
            f"guest_id={self.guest_id}"
            f")>"
        )
