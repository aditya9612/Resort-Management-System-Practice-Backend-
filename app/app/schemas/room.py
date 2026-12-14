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