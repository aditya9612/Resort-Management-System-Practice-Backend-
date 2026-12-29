from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


# Schema for adding an image to a room
class RoomImageCreate(BaseModel):
    room_id: int
    image_url: str = Field(..., min_length=1, max_length=500)
    caption: str | None = None
    is_primary: bool = False


# Schema for updating room image information
class RoomImageUpdate(BaseModel):
    image_url: str | None = Field(default=None, min_length=1, max_length=500)
    caption: str | None = None
    is_primary: bool | None = None


# Schema for returning room image information
class RoomImageResponse(BaseModel):
    id: int
    room_id: int
    image_url: str
    caption: str | None
    is_primary: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)