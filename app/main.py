from fastapi import FastAPI
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from app.core.config import settings
from app.database.connection import engine
from app.routers import reports
import app.models  # noqa: F401
from app.database.connection import Base
from app.routers import (
    auth, users, roles, permissions, departments, staff, staff_attendance,
    room_types, rooms, amenities, room_images, room_amenities, user_roles,
    role_permissions, guests, booking_guests, booking_availability,
    booking_history, booking_cancellations, discounts, payments, refunds, bookings,checkin, checkout, housekeeping, invoice, invoice_item, dashboard,
)

app = FastAPI(title=settings.APP_NAME, description="Resort Management System API", version="1.1.0")


@app.on_event("startup")
def initialize_database():
    if engine.url.get_backend_name() == "sqlite":
        Base.metadata.create_all(bind=engine)


@app.exception_handler(IntegrityError)
async def integrity_error_handler(request, exc):
    return JSONResponse(
        status_code=409,
        content={"detail": "Database constraint violation"},
    )


@app.exception_handler(SQLAlchemyError)
async def database_error_handler(request, exc):
    return JSONResponse(
        status_code=503,
        content={"detail": "Database operation failed"},
    )

app.include_router(auth.router)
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


# Static booking paths must be registered before /bookings/{booking_id}.
app.include_router(guests.router)
app.include_router(booking_availability.router)
app.include_router(booking_history.router)
app.include_router(booking_cancellations.router)
app.include_router(booking_guests.router)
app.include_router(discounts.router)
app.include_router(payments.router)
app.include_router(refunds.router)
app.include_router(bookings.router)

#anands routers
app.include_router(checkin.router)
app.include_router(checkout.router)
app.include_router(housekeeping.router)
app.include_router(invoice.router)
app.include_router(invoice_item.router)
app.include_router(dashboard.router)
app.include_router(reports.router)


@app.get("/")
def root():
    return {"message": "Welcome to Resort Management System API", "status": "running"}

@app.get("/health")
def health_check():
    return {"status": "healthy", "application": settings.APP_NAME}
