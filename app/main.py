
from fastapi import FastAPI

from app.core.config import settings

from app.routers import (
    # Authentication
    auth,

    # Snehal - Shared Modules
    users,
    roles,
    permissions,
    departments,
    staff,
    staff_attendance,
    room_types,
    rooms,
    amenities,
    room_images,
    room_amenities,
    user_roles,
    role_permissions,

    # Yukta - Guest, Booking and Payment Modules
    guests,
    bookings,
    discounts,
    payments,
    refunds,
    booking_cancellations,
    booking_guests,
    booking_history,
    booking_availability,
)


# Create FastAPI application
app = FastAPI(
    title=settings.APP_NAME,
    description="Resort Management System API",
    version="1.0.0",
)


# Authentication
app.include_router(auth.router)

# Snehal - Shared Modules
app.include_router(users.router)
app.include_router(roles.router)
app.include_router(permissions.router)
app.include_router(departments.router)
app.include_router(staff.router)
app.include_router(staff_attendance.router)
app.include_router(room_types.router)
app.include_router(rooms.router)
app.include_router(amenities.router)
app.include_router(room_images.router)
app.include_router(room_amenities.router)
app.include_router(user_roles.router)
app.include_router(role_permissions.router)

# Yukta - Guest Module
app.include_router(guests.router)

# Yukta - Booking Module
app.include_router(bookings.router)
app.include_router(booking_guests.router)
app.include_router(booking_history.router)
app.include_router(booking_cancellations.router)
app.include_router(booking_availability.router)

# Yukta - Payment Module
app.include_router(discounts.router)
app.include_router(payments.router)
app.include_router(refunds.router)


# Root endpoint
@app.get("/")
def root():
    return {
        "message": "Welcome to Resort Management System API",
        "status": "running",
    }


# Health check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": settings.APP_NAME,
    }
