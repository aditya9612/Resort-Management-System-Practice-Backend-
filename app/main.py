<<<<<<< HEAD

from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.config import settings
from app.database import Base, engine, get_db

# All application routers
from app.routers import (
    auth,
    payments,
    pricing,
    guests,
    rooms,
    bookings,
    room_type,
    staff,
    room,
    amenity,
    admin,
    room_image,
    room_search,
)

app = FastAPI(
    title="Hotel Management System"
)

# Authentication
app.include_router(auth.router)

# Booking and payment modules
app.include_router(payments.router)
app.include_router(pricing.router)
app.include_router(guests.router)
app.include_router(rooms.router)
app.include_router(bookings.router)

# Hotel management modules
app.include_router(room_type.router)
app.include_router(staff.router)
app.include_router(room.router)
app.include_router(amenity.router)
app.include_router(admin.router)
app.include_router(room_image.router)
app.include_router(room_search.router)
=======
from fastapi import FastAPI
from app.core.database import Base, engine
from app.routers import guests, rooms, bookings, payments, pricing

# Starter convenience: creates tables on startup.
# For production, use Alembic migrations instead.
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Booking & Payment API",
    description="Starter backend using FastAPI, MySQL, SQLAlchemy and Pydantic.",
    version="1.0.0",
)

app.include_router(guests.router)
app.include_router(rooms.router)
app.include_router(bookings.router)
app.include_router(pricing.router)
app.include_router(payments.router)

@app.get("/", tags=["Health"])
def health_check():
    return {"message": "Booking & Payment API is running"}
>>>>>>> origin/yukta1
