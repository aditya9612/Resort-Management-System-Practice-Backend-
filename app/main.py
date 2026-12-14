
from fastapi import FastAPI, Depends

from app.core.database import Base, engine
from app.auth import get_current_user

from app.routers import (
    auth,
    guests,
    rooms,
    bookings,
    payments,
    pricing
)


# Create database tables
Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="Booking & Payment API",
    description="Starter backend using FastAPI, MySQL, SQLAlchemy and Pydantic.",
    version="1.0.0",
)


# Authentication router
app.include_router(auth.router)

# Existing routers
app.include_router(guests.router)
app.include_router(rooms.router)
app.include_router(bookings.router)
app.include_router(pricing.router)
app.include_router(payments.router)


# Health check API
@app.get("/", tags=["Health"])
def health_check():
    return {
        "message": "Booking & Payment API is running"
    }


# Protected profile API
@app.get("/auth/me", tags=["Authentication"])
def get_my_profile(user_id: str = Depends(get_current_user)):
    return {
        "message": "You are authenticated successfully",
        "user_id": user_id
    }
