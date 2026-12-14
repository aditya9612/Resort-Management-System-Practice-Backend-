
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class RoomImageCreate(BaseModel):
    room_number: str = Field(..., min_length=1, max_length=20)
    image_url: str = Field(..., min_length=1)
    is_primary: bool = False

class RoomImageUpdate(BaseModel):
    image_url: Optional[str] = Field(None, min_length=1)
    is_primary: Optional[bool] = None
    
class RoomImageResponse(BaseModel):
    id: int
    room_id: int
    image_url: str
    is_primary: bool
    created_at: datetime

    model_config = {"from_attributes": True}
