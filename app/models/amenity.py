
from datetime import datetime

from sqlalchemy import Boolean, DateTime, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.connection import Base


class Amenity(Base):
    __tablename__ = "amenities"

    # Primary key
    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True,
        autoincrement=True,
    )

    # Amenity name
    name: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        index=True,
        nullable=False,
    )

    # Amenity description
    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    # Amenity status
    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False,
    )

    # Record creation time
    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
    )

    # ORM relationship
    room_amenities: Mapped[list["RoomAmenity"]] = relationship(
        back_populates="amenity",
        cascade="all, delete-orphan",
    )
