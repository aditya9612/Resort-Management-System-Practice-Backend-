<<<<<<< HEAD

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

from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database import Base


class Room(Base):

    __tablename__ = "rooms"

    # Primary Key
    id = Column(
        Integer,
        primary_key=True,
        index=True,
        autoincrement=True
    )

    # Room Information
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
        String(60),
        nullable=False,
        index=True
    )

    floor_number = Column(
        Integer,
        nullable=True,
        default=1
    )

    # Room Features
    description = Column(Text, nullable=True)
    amenities = Column(Text, nullable=True)

    has_ac = Column(Boolean, default=False)
    has_wifi = Column(Boolean, default=True)
    has_balcony = Column(Boolean, default=False)

    # Capacity and Pricing
    capacity = Column(
        Integer,
        nullable=False,
        default=2
    )

    price_per_night = Column(
        Numeric(10, 2),
        nullable=False
    )

    # Room Status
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

    # Timestamps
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

    # Booking Relationship
    bookings = relationship(
        "Booking",
        back_populates="room"
    )

    # Database Index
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
from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.sql import func

from app.database.connection import Base

=======
from sqlalchemy import String, Numeric, Boolean
from sqlalchemy.orm import Mapped, mapped_column
from app.core.database import Base
>>>>>>> origin/yukta1

class Room(Base):
    __tablename__ = "rooms"

<<<<<<< HEAD
    id = Column(Integer, primary_key=True, index=True)
    room_number = Column(String(20), unique=True, nullable=False)

    room_type_id = Column(
        Integer,
        ForeignKey("room_types.id"),
        nullable=False
    )

    floor = Column(Integer, nullable=False)
    status = Column(String(30), default="AVAILABLE", nullable=False)
    description = Column(Text, nullable=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now()
    )
>>>>>>> origin/snehal
=======
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    room_number: Mapped[str] = mapped_column(String(20), unique=True, nullable=False)
    room_type: Mapped[str] = mapped_column(String(60), nullable=False)
    capacity: Mapped[int] = mapped_column(nullable=False, default=2)
    price_per_night: Mapped[float] = mapped_column(Numeric(10, 2), nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
>>>>>>> origin/yukta1
