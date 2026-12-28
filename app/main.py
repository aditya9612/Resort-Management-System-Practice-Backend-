
from fastapi import FastAPI

from app.routers import (
    auth,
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

app = FastAPI(
    title="Resort Management System",
    description="Guest, Booking, Discount and Payment Management APIs",
    version="1.0.0",
)

app.include_router(auth.router)
app.include_router(guests.router)
app.include_router(bookings.router)
app.include_router(discounts.router)
app.include_router(payments.router)
app.include_router(refunds.router)
app.include_router(booking_cancellations.router)
app.include_router(booking_guests.router)
app.include_router(booking_history.router)
app.include_router(booking_availability.router)


@app.get("/")
def root():
    return {
        "message": "Resort Management System API is running successfully"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}
