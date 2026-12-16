from datetime import datetime
from decimal import Decimal
from typing import Literal, Optional

from pydantic import BaseModel, ConfigDict, Field


# Allowed Room Status
RoomStatus = Literal[
    "AVAILABLE",
    "RESERVED",
    "OCCUPIED",
    "DIRTY",
    "CLEANING",
    "MAINTENANCE",
]


# Common Room Fields
class RoomBase(BaseModel):

    room_number: str = Field(
        ...,
        min_length=1,
        max_length=20,
    )

    room_name: Optional[str] = Field(
        None,
        max_length=100,
    )

    room_type: Optional[str] = Field(
        None,
        min_length=1,
        max_length=60,
    )

    room_type_name: Optional[str] = None

    floor_number: Optional[int] = Field(
        default=1,
        ge=0,
    )

    floor: Optional[int] = Field(
        default=None,
        ge=0,
    )

    description: Optional[str] = Field(
        None,
        max_length=500,
    )

    # Room Features
    has_ac: bool = False
    has_wifi: bool = True
    has_balcony: bool = False

    capacity: int = Field(default=2, ge=1)

    price_per_night: Optional[Decimal] = Field(
        default=None,
        gt=0,
        max_digits=10,
        decimal_places=2,
    )

    amenities: Optional[str] = None

    status: RoomStatus = "AVAILABLE"

    is_active: bool = True


# Room Create
class RoomCreate(RoomBase):
    pass


# Room Update
class RoomUpdate(BaseModel):

    room_number: Optional[str] = Field(
        None,
        min_length=1,
        max_length=20,
    )

    room_name: Optional[str] = Field(
        None,
        max_length=100,
    )

    room_type: Optional[str] = Field(
        None,
        min_length=1,
        max_length=60,
    )

    room_type_name: Optional[str] = None

    floor_number: Optional[int] = Field(None, ge=0)
    floor: Optional[int] = Field(None, ge=0)

    description: Optional[str] = Field(
        None,
        max_length=500,
    )

    has_ac: Optional[bool] = None
    has_wifi: Optional[bool] = None
    has_balcony: Optional[bool] = None

    capacity: Optional[int] = Field(None, ge=1)

    price_per_night: Optional[Decimal] = Field(
        None,
        gt=0,
        max_digits=10,
        decimal_places=2,
    )

    amenities: Optional[str] = None
    status: Optional[RoomStatus] = None
    is_active: Optional[bool] = None


# Room Response
class RoomResponse(RoomBase):

    id: int
    has_ac: Optional[bool] = False
    has_wifi: Optional[bool] = True
    has_balcony: Optional[bool] = False
    capacity: Optional[int] = 2
    status: str = "AVAILABLE"
    is_active: Optional[bool] = True
    created_at: datetime
    updated_at: Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)


# Testing Branch Compatibility
class RoomOut(BaseModel):

    id: int
    room_number: str
    room_type: Optional[str] = None
    floor_number: Optional[int] = None
    description: Optional[str] = None
    has_ac: Optional[bool] = False
    has_wifi: Optional[bool] = True
    has_balcony: Optional[bool] = False
    capacity: int
    price_per_night: Optional[Decimal] = None
    is_active: bool = True

    model_config = ConfigDict(from_attributes=True)
