from datetime import date
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.room import Room

router = APIRouter(prefix="/api/v1/pricing", tags=["Pricing"])

@router.get("/calculate")
def calculate_price(room_id: int, check_in: date, check_out: date, discount_percent: float = 0, db: Session = Depends(get_db)):
    room = db.get(Room, room_id)
    if not room: raise HTTPException(status_code=404, detail="Room not found")
    if check_out <= check_in: raise HTTPException(status_code=400, detail="Invalid date range")
    if discount_percent < 0 or discount_percent > 100:
        raise HTTPException(status_code=400, detail="discount_percent must be between 0 and 100")
    nights = (check_out - check_in).days
    subtotal = float(room.price_per_night) * nights
    discount = subtotal * discount_percent / 100
    return {"room_id": room_id, "nights": nights, "price_per_night": float(room.price_per_night),
            "subtotal": round(subtotal, 2), "discount_percent": discount_percent,
            "discount_amount": round(discount, 2), "total_amount": round(subtotal-discount, 2)}
