from datetime import datetime

from pydantic import BaseModel, ConfigDict


# Schema for assigning an amenity to a room
class RoomAmenityCreate(BaseModel):
    room_id: int
    amenity_id: int


# Schema for returning room-amenity information
class RoomAmenityResponse(BaseModel):
    id: int
    room_id: int
    amenity_id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)