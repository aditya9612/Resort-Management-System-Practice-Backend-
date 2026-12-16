from fastapi import FastAPI

from app.database import Base, engine

# All application routers
from app.routers import (
    admin,
    amenity,
    auth,
    bookings,
    guests,
    payments,
    pricing,
    room,
    room_image,
    room_search,
    room_type,
    rooms,
    staff,
)

# Starter convenience: creates tables on startup.
# For production, use Alembic migrations instead.
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Hotel Management System",
    description="Backend API using FastAPI, MySQL, SQLAlchemy and Pydantic.",
    version="1.0.0",
)


@app.get("/", tags=["Health"])
def health_check():
    return {"message": "Hotel Management System API is running"}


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
