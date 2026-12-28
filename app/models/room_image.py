from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, ForeignKey, Integer, String, Text, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.connection import Base

if TYPE_CHECKING:
    from app.models.room import Room


class RoomImage(Base):
    __tablename__ = "room_images"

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

    # Image URL
    image_url: Mapped[str] = mapped_column(
        String(500),
        nullable=False,
    )

    # Is this the primary image for the room
    is_primary: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False,
    )

    # Image description / alt text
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
        back_populates="images",
    )

    def __repr__(self) -> str:
        return (
            f"<RoomImage(id={self.id}, "
            f"room_id={self.room_id}, "
            f"is_primary={self.is_primary})>"
        )