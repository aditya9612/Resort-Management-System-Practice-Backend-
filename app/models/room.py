
from sqlalchemy import String, Numeric, Boolean
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class Room(Base):
    __tablename__ = "rooms"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)

    room_number: Mapped[str] = mapped_column(
        String(20), unique=True, nullable=False
    )

    room_type: Mapped[str] = mapped_column(
        String(60), nullable=False
    )

    floor_number: Mapped[int] = mapped_column(nullable=False, default=1)

    description: Mapped[str | None] = mapped_column(
        String(500), nullable=True
    )

    has_ac: Mapped[bool] = mapped_column(Boolean, default=False)
    has_wifi: Mapped[bool] = mapped_column(Boolean, default=True)
    has_balcony: Mapped[bool] = mapped_column(Boolean, default=False)

    capacity: Mapped[int] = mapped_column(nullable=False, default=2)

    price_per_night: Mapped[float] = mapped_column(
        Numeric(10, 2), nullable=False
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean, default=True, nullable=False
    )
