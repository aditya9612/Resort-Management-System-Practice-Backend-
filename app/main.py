
from fastapi import FastAPI

from app.core.database import Base, engine

# Models
from app.models import user, amenity, room_image, room_type

# Routers
from app.routers import (
    guests,
    rooms,
    bookings,
    payments,
    pricing,
    staff,
    auth,
    admin,
    amenity as amenity_router,
    room_image as room_image_router,
    room_search,
    room_type as room_type_router,
)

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
app.include_router(staff.router)
app.include_router(auth.router)
app.include_router(admin.router)

# New routers
app.include_router(amenity_router.router)
app.include_router(room_image_router.router)
app.include_router(room_search.router)
app.include_router(room_type_router.router)


@app.get("/", tags=["Health"])
def health_check():
    return {"message": "Booking & Payment API is running"}
