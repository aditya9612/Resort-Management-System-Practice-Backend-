
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Boolean, DateTime, Numeric, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.connection import Base


class RoomType(Base):
    __tablename__ = "room_types"

    # Primary key
    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True,
        autoincrement=True,
    )

    # Room type name
    name: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        index=True,
        nullable=False,
    )

    # Room type description
    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    # Maximum guest capacity
    capacity: Mapped[int] = mapped_column(
        nullable=False,
    )

    # Base price per night
    base_price: Mapped[Decimal] = mapped_column(
        Numeric(10, 2),
        nullable=False,
    )

    # Room type status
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
    rooms: Mapped[list["Room"]] = relationship(
        back_populates="room_type",
    )
