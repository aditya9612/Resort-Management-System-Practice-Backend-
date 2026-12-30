
from datetime import datetime

from sqlalchemy import (
    Boolean,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Text,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column

from app.database.connection import Base


class Checkin(Base):
    __tablename__ = "checkins"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True
    )

    checkin_number: Mapped[str] = mapped_column(
        String(50),
        unique=True,
        nullable=False
    )

    booking_id: Mapped[int] = mapped_column(
        ForeignKey("bookings.id"),
        unique=True,
        nullable=False
    )

    guest_id: Mapped[int] = mapped_column(
        ForeignKey("guests.id"),
        nullable=False
    )

    room_id: Mapped[int] = mapped_column(
        ForeignKey("rooms.id"),
        nullable=False
    )

    checked_in_by: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        nullable=False
    )

    actual_checkin_datetime: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False
    )

    id_proof_verified: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False
    )

    number_of_guests: Mapped[int] = mapped_column(
        Integer,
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
