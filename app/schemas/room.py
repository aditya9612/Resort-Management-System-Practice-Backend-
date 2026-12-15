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
