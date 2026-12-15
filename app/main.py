
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.config import settings
from app.database import get_db

# Import Routers
from app.routers.guest import router as guest_router
from app.routers.room import router as room_router
from app.routers.booking import router as booking_router
from app.routers.checkin import router as checkin_router
from app.routers.checkout import router as checkout_router
from app.routers.housekeeping import router as housekeeping_router
from app.routers.staff import router as staff_router
from app.routers.invoice import router as invoice_router
from app.routers.dashboard import router as dashboard_router

# Create FastAPI Application
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="Resort Operations Management Backend API",
    debug=settings.DEBUG
)


# Register Routers
app.include_router(guest_router)
app.include_router(room_router)
app.include_router(booking_router)
app.include_router(checkin_router)
app.include_router(checkout_router)
app.include_router(housekeeping_router)
app.include_router(staff_router)
app.include_router(invoice_router)
app.include_router(dashboard_router)


# Root API
@app.get("/")
def root():
    return {
        "message": "Resort Operations Backend Running Successfully",
        "application": settings.APP_NAME,
        "version": settings.APP_VERSION
    }


# Health Check API
@app.get("/api/health")
def health_check():
    return {
        "status": "healthy",
        "application": settings.APP_NAME,
        "message": "Backend is running successfully"
    }


# Database Connection Check API
@app.get("/api/database-check")
def database_check(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))

        return {
            "status": "connected",
            "database": settings.DB_NAME,
            "message": "MySQL Database Connected Successfully"
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail={
                "status": "error",
                "message": "Database Connection Failed",
                "details": str(error)
            }
        )
