from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


# Schema for creating a room
class RoomCreate(BaseModel):
    room_number: str = Field(..., min_length=1, max_length=20)
    room_type_id: int
    floor: int | None = None
    description: str | None = None
    status: str = Field(default="available", max_length=30)


# Schema for updating a room
class RoomUpdate(BaseModel):
    room_number: str | None = Field(default=None, min_length=1, max_length=20)
    room_type_id: int | None = None
    floor: int | None = None
    description: str | None = None
    status: str | None = Field(default=None, max_length=30)


# Schema for returning room information
class RoomResponse(BaseModel):
    id: int
    room_number: str
    room_type_id: int
    floor: int | None
    description: str | None
    status: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)