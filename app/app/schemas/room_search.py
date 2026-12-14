
from pydantic import BaseModel
from typing import Optional


class RoomImageSearchResponse(BaseModel):
    image_url: str
    is_primary: bool


class RoomNumberSearchResponse(BaseModel):
    room_number: str
    floor: int
    room_type: str
    base_price: float
    capacity: int
    status: str
    description: Optional[str]
    amenities: list[str]
    images: list[RoomImageSearchResponse]


class RoomTypeRoomResponse(BaseModel):
    room_number: str
    floor: int
    status: str
    description: Optional[str]
    images: list[RoomImageSearchResponse]


class RoomTypeSearchResponse(BaseModel):
    room_type: str
    base_price: float
    capacity: int
    description: Optional[str]
    amenities: list[str]
    rooms: list[RoomTypeRoomResponse]
