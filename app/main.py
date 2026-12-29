
from fastapi import FastAPI

from app.core.config import settings

from app.routers import (
    auth,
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
)


# Create FastAPI application
app = FastAPI(
    title=settings.APP_NAME,
    description="Resort Management System API",
    version="1.0.0",
)


# Register Authentication router
app.include_router(auth.router)

# Register User router
app.include_router(users.router)

# Register Role router
app.include_router(roles.router)

# Register Permission router
app.include_router(permissions.router)

# Register Department router
app.include_router(departments.router)

# Register Staff router
app.include_router(staff.router)

# Register Staff Attendance router
app.include_router(staff_attendance.router)

# Register Room Type router
app.include_router(room_types.router)

# Register Room router
app.include_router(rooms.router)

# Register Amenity router
app.include_router(amenities.router)

# Register Room Image router
app.include_router(room_images.router)

# Register Room Amenity router
app.include_router(room_amenities.router)

# Register User Role router
app.include_router(user_roles.router)

# Register Role Permission router
app.include_router(role_permissions.router)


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
