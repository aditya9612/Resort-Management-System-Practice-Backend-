
from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.connection import Base


class RoomAmenity(Base):
    __tablename__ = "room_amenities"

    __table_args__ = (
        UniqueConstraint(
            "room_id",
            "amenity_id",
            name="uq_room_amenity",
        ),
    )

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

    # Amenity foreign key
    amenity_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("amenities.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    # Record creation time
    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
    )

    # ORM relationships
    room: Mapped["Room"] = relationship(
        back_populates="room_amenities",
    )

    amenity: Mapped["Amenity"] = relationship(
        back_populates="room_amenities",
    )
