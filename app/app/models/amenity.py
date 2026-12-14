
from sqlalchemy import ( Column, Integer, String,Boolean,Text,DateTime,ForeignKey,Table)
from sqlalchemy.sql import func
from app.database.connection import Base
from sqlalchemy.orm import relationship

room_type_amenities = Table(
    "room_type_amenities",
    Base.metadata,

    Column(
        "room_type_id",
        Integer,
        ForeignKey("room_types.id"),
        primary_key=True
    ),

    Column(
        "amenity_id",
        Integer,
        ForeignKey("amenities.id"),
        primary_key=True
    )
)


class Amenity(Base):
    __tablename__ = "amenities"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False)
    description = Column(Text, nullable=True)
    status = Column(Boolean, default=True, nullable=False)

    created_at = Column(DateTime(timezone=True), server_default=func.now())


    room_types = relationship(
        "RoomType",
        secondary="room_type_amenities",
        back_populates="amenities"
      )