
from datetime import datetime

from sqlalchemy import Boolean, DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.connection import Base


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

    # Image URL or file path
    image_url: Mapped[str] = mapped_column(
        String(500),
        nullable=False,
    )

    # Image description
    caption: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True,
    )

    # Main image status
    is_primary: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False,
    )

    # Image creation time
    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
    )

    # ORM relationship
    room: Mapped["Room"] = relationship(
        back_populates="images",
    )
