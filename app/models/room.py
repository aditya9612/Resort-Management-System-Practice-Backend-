from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.connection import Base

if TYPE_CHECKING:
    from app.models.room_type import RoomType
    from app.models.room_amenity import RoomAmenity
    from app.models.room_image import RoomImage
    from app.models.booking import Booking


class Room(Base):
    __tablename__ = "rooms"

    # Primary key
    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True,
        autoincrement=True,
    )

    # Room number
    room_number: Mapped[str] = mapped_column(
        String(20),
        unique=True,
        index=True,
        nullable=False,
    )

    # Room type foreign key
    room_type_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("room_types.id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )

    # Room floor
    floor: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True,
    )

    # Room description
    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    # Room status
    status: Mapped[str] = mapped_column(
        String(30),
        default="available",
        nullable=False,
        index=True,
    )

    # Room creation time
    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
    )

    # ORM relationships
    room_type: Mapped["RoomType"] = relationship(
        back_populates="rooms",
    )

    room_amenities: Mapped[list["RoomAmenity"]] = relationship(
        back_populates="room",
        cascade="all, delete-orphan",
    )

    images: Mapped[list["RoomImage"]] = relationship(
        back_populates="room",
        cascade="all, delete-orphan",
    )

    bookings: Mapped[list["Booking"]] = relationship(
        back_populates="room",
    )