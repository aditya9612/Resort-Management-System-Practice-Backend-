
from pydantic import BaseModel, ConfigDict, Field
from typing import Optional


class RoomCreate(BaseModel):
    room_number: str = Field(min_length=1, max_length=20)
    room_type: str = Field(min_length=2, max_length=60)
    capacity: int = Field(default=2, ge=1)
    price_per_night: float = Field(gt=0)
    is_active: bool = True


class RoomUpdate(BaseModel):
    room_number: Optional[str] = Field(default=None, min_length=1, max_length=20)
    room_type: Optional[str] = Field(default=None, min_length=2, max_length=60)
    capacity: Optional[int] = Field(default=None, ge=1)
    price_per_night: Optional[float] = Field(default=None, gt=0)
    is_active: Optional[bool] = None


class RoomOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    room_number: str
    room_type: str
    capacity: int
    price_per_night: float
    is_active: bool
