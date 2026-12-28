from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


# Schema for creating a room type
class RoomTypeCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    description: str | None = None
    capacity: int = Field(default=2, gt=0)
    base_price: Decimal = Field(..., gt=0)


# Schema for updating a room type
class RoomTypeUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=100)
    description: str | None = None
    capacity: int | None = Field(default=None, gt=0)
    base_price: Decimal | None = Field(default=None, gt=0)
    is_active: bool | None = None


# Schema for returning room type information
class RoomTypeResponse(BaseModel):
    id: int
    name: str
    description: str | None
    capacity: int
    base_price: Decimal
    is_active: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)