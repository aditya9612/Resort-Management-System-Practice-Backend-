from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


# Create Room Type Schema
class RoomTypeCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    description: Optional[str] = None
    base_price: float = Field(..., gt=0)
    capacity: int = Field(..., gt=0)


# Update Room Type Schema
class RoomTypeUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=2, max_length=100)
    description: Optional[str] = None
    base_price: Optional[float] = Field(None, gt=0)
    capacity: Optional[int] = Field(None, gt=0)
    status: Optional[bool] = None


# Room Type Response Schema
class RoomTypeResponse(BaseModel):
    id: int
    name: str
    description: Optional[str]
    base_price: float
    capacity: int
    status: bool
    created_at: datetime
    updated_at: Optional[datetime]

    model_config = {"from_attributes": True}


class RoomTypeAmenityAssign(BaseModel):
    amenity_names: list[str]
