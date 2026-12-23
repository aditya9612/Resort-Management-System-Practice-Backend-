<<<<<<< HEAD

from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    Numeric,
    Boolean,
    DateTime,
    Enum,
    Index
)
from sqlalchemy.sql import func

from app.database import Base
from sqlalchemy.orm import relationship

class Room(Base):

    __tablename__ = "rooms"

    id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    bookings = relationship(
    "Booking",
    back_populates="room"
)

    room_number = Column(
        String(20),
        unique=True,
        nullable=False,
        index=True
    )

    room_name = Column(
        String(100),
        nullable=True
    )

    room_type = Column(
        String(50),
        nullable=False,
        index=True
    )

    floor_number = Column(
        Integer,
        nullable=True
    )

    capacity = Column(
        Integer,
        nullable=False,
        default=2
    )

    price_per_night = Column(
        Numeric(10, 2),
        nullable=False
    )

    description = Column(
        Text,
        nullable=True
    )

    amenities = Column(
        Text,
        nullable=True
    )

    status = Column(
        Enum(
            "AVAILABLE",
            "RESERVED",
            "OCCUPIED",
            "DIRTY",
            "CLEANING",
            "MAINTENANCE",
            name="room_status"
        ),
        nullable=False,
        default="AVAILABLE",
        index=True
    )

    is_active = Column(
        Boolean,
        nullable=False,
        default=True
    )

    created_at = Column(
        DateTime,
        nullable=False,
        server_default=func.now()
    )

    updated_at = Column(
        DateTime,
        nullable=False,
        server_default=func.now(),
        onupdate=func.now()
    )

    __table_args__ = (
        Index(
            "ix_rooms_type_status",
            "room_type",
            "status"
        ),
    )

    def __repr__(self):

        return (
            f"<Room("
            f"id={self.id}, "
            f"room_number='{self.room_number}', "
            f"status='{self.status}'"
            f")>"
        )
=======
from sqlalchemy import String, Numeric, Boolean
from sqlalchemy.orm import Mapped, mapped_column
from app.core.database import Base

class Room(Base):
    __tablename__ = "rooms"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    room_number: Mapped[str] = mapped_column(String(20), unique=True, nullable=False)
    room_type: Mapped[str] = mapped_column(String(60), nullable=False)
    capacity: Mapped[int] = mapped_column(nullable=False, default=2)
    price_per_night: Mapped[float] = mapped_column(Numeric(10, 2), nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
>>>>>>> origin/Yukta1
