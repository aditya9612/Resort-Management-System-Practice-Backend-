from sqlalchemy import (
    Boolean,
    Column,
    DateTime,
    Enum,
    ForeignKey,
    Index,
    Integer,
    Numeric,
    String,
    Text,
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
        autoincrement=True,
    )

    # Room Information
    room_number = Column(
        String(20),
        unique=True,
        nullable=False,
        index=True,
    )

    room_name = Column(
        String(100),
        nullable=True,
    )

    room_type = Column(
        String(60),
        nullable=True,
        index=True,
    )

    room_type_id = Column(
        Integer,
        ForeignKey("room_types.id"),
        nullable=True,
    )

    floor_number = Column(
        Integer,
        nullable=True,
        default=1,
    )

    floor = Column(
        Integer,
        nullable=True,
        default=1,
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
        default=2,
    )

    price_per_night = Column(
        Numeric(10, 2),
        nullable=True,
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
            name="room_status",
        ),
        nullable=False,
        default="AVAILABLE",
        index=True,
    )

    is_active = Column(
        Boolean,
        nullable=False,
        default=True,
    )

    # Timestamps
    created_at = Column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )

    updated_at = Column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
    )

    # Booking Relationship
    bookings = relationship(
        "Booking",
        back_populates="room",
    )

    # Database Index
    __table_args__ = (
        Index(
            "ix_rooms_type_status",
            "room_type",
            "status",
        ),
    )

    @property
    def room_type_name(self):
        return self.room_type

    @room_type_name.setter
    def room_type_name(self, value):
        if value is not None and not self.room_type:
            self.room_type = value

    def __repr__(self):
        return (
            f"<Room("
            f"id={self.id}, "
            f"room_number='{self.room_number}', "
            f"status='{self.status}'"
            f")>"
        )
