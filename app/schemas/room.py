
from pydantic import BaseModel, ConfigDict, Field


class RoomCreate(BaseModel):
    room_number: str = Field(min_length=1, max_length=20)
    room_type: str = Field(min_length=2, max_length=60)
    floor_number: int = Field(default=1, ge=0)
    description: str | None = Field(default=None, max_length=500)
    has_ac: bool = False
    has_wifi: bool = True
    has_balcony: bool = False
    capacity: int = Field(default=2, ge=1)
    price_per_night: float = Field(gt=0)


class RoomOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    room_number: str
    room_type: str
    floor_number: int
    description: str | None
    has_ac: bool
    has_wifi: bool
    has_balcony: bool
    capacity: int
    price_per_night: float
    is_active: bool
