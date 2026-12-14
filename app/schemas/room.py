
from datetime import datetime
from decimal import Decimal
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


# Allowed Room Status
ROOM_STATUSES = [
    "AVAILABLE",
    "RESERVED",
    "OCCUPIED",
    "DIRTY",
    "CLEANING",
    "MAINTENANCE"
]


# Common Room Fields
class RoomBase(BaseModel):

    room_number: str = Field(..., min_length=1, max_length=20)

    room_name: Optional[str] = Field(None, max_length=100)

    room_type: str = Field(..., min_length=1, max_length=50)

    floor_number: Optional[int] = None

    capacity: int = Field(default=2, ge=1)

    price_per_night: Decimal = Field(..., gt=0, max_digits=10, decimal_places=2)

    description: Optional[str] = None

    amenities: Optional[str] = None

    status: str = "AVAILABLE"

    is_active: bool = True


# Schema for Creating Room
class RoomCreate(RoomBase):
    pass


# Schema for Updating Room
class RoomUpdate(BaseModel):

    room_number: Optional[str] = Field(None, min_length=1, max_length=20)

    room_name: Optional[str] = Field(None, max_length=100)

    room_type: Optional[str] = Field(None, min_length=1, max_length=50)

    floor_number: Optional[int] = None

    capacity: Optional[int] = Field(None, ge=1)

    price_per_night: Optional[Decimal] = Field(
        None,
        gt=0,
        max_digits=10,
        decimal_places=2
    )

    description: Optional[str] = None

    amenities: Optional[str] = None

    status: Optional[str] = None

    is_active: Optional[bool] = None


# Schema for API Response
class RoomResponse(RoomBase):

    id: int

    created_at: datetime

    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
