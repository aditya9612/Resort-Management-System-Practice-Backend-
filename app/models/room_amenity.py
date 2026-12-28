from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.connection import Base
from app.models.room import Room


class RoomAmenity(Base):
    __tablename__ = "room_amenities"

    # Primary key
    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True,
        autoincrement=True,
    )

    # Room foreign key
    room_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("rooms.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    # Amenity name
    amenity_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    # Amenity description
    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    # Record creation time
    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
    )

    # Record last update time
    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
        nullable=False,
    )

    # ORM relationship
    room: Mapped["Room"] = relationship(
        back_populates="room_amenities",
    )

    def __repr__(self) -> str:
        return (
            f"<RoomAmenity(id={self.id}, "
            f"room_id={self.room_id}, "
            f"amenity_name='{self.amenity_name}')>"
        )