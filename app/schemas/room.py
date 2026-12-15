<<<<<<< HEAD
<<<<<<< HEAD

from datetime import datetime
from decimal import Decimal
from typing import Optional, Literal

from pydantic import BaseModel, ConfigDict, Field


# Allowed Room Status
RoomStatus = Literal[
    "AVAILABLE",
    "RESERVED",
    "OCCUPIED",
    "DIRTY",
    "CLEANING",
    "MAINTENANCE"
]


# Common Room Fields
class RoomBase(BaseModel):

    room_number: str = Field(
        ...,
        min_length=1,
        max_length=20
    )

    room_name: Optional[str] = Field(
        None,
        max_length=100
    )

    room_type: str = Field(
        ...,
        min_length=1,
        max_length=60
    )

    floor_number: Optional[int] = Field(
        default=1,
        ge=0
    )

    description: Optional[str] = Field(
        None,
        max_length=500
    )

    # Room Features
    has_ac: bool = False
    has_wifi: bool = True
    has_balcony: bool = False

    capacity: int = Field(default=2, ge=1)

    price_per_night: Decimal = Field(
        ...,
        gt=0,
        max_digits=10,
        decimal_places=2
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
        max_length=20
    )

    room_name: Optional[str] = Field(
        None,
        max_length=100
    )

    room_type: Optional[str] = Field(
        None,
        min_length=1,
        max_length=60
    )

    floor_number: Optional[int] = Field(None, ge=0)

    description: Optional[str] = Field(
        None,
        max_length=500
    )

    has_ac: Optional[bool] = None
    has_wifi: Optional[bool] = None
    has_balcony: Optional[bool] = None

    capacity: Optional[int] = Field(None, ge=1)

    price_per_night: Optional[Decimal] = Field(
        None,
        gt=0,
        max_digits=10,
        decimal_places=2
    )

    amenities: Optional[str] = None
    status: Optional[RoomStatus] = None
    is_active: Optional[bool] = None


# Room Response
class RoomResponse(RoomBase):

    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


# Testing Branch Compatibility
class RoomOut(BaseModel):

    id: int
    room_number: str
    room_type: str
    floor_number: int
    description: Optional[str] = None
    has_ac: bool
    has_wifi: bool
    has_balcony: bool
    capacity: int
    price_per_night: Decimal
    is_active: bool

    model_config = ConfigDict(from_attributes=True)
=======
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


# Create Room Schema
class RoomCreate(BaseModel):
    room_number: str = Field(..., min_length=1, max_length=20)
    room_type_name: str
    floor: int = Field(..., ge=0)
    status: str = "AVAILABLE"
    description: Optional[str] = None


# Update Room Schema
class RoomUpdate(BaseModel):
    room_number: Optional[str] = None
    room_type_name: Optional[str] = None
    floor: Optional[int] = None
    status: Optional[str] = None
    description: Optional[str] = None


# Room Response Schema
class RoomResponse(BaseModel):
    id: int
    room_number: str
    room_type_name: str
    floor: int
    status: str
    description: Optional[str]
    created_at: datetime
    updated_at: Optional[datetime]
>>>>>>> origin/snehal
=======
from pydantic import BaseModel, ConfigDict, Field

class RoomCreate(BaseModel):
    room_number: str = Field(min_length=1, max_length=20)
    room_type: str = Field(min_length=2, max_length=60)
    capacity: int = Field(default=2, ge=1)
    price_per_night: float = Field(gt=0)

class RoomOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    room_number: str
    room_type: str
    capacity: int
    price_per_night: float
    is_active: bool
>>>>>>> origin/yukta1
