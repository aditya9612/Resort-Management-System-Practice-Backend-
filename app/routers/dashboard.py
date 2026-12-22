
from datetime import date

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.database import get_db
from app.models.guest import Guest
from app.models.room import Room
from app.models.booking import Booking
from app.models.checkin import CheckIn
from app.models.checkout import CheckOut
from app.models.invoice import Invoice


router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"]
)


# Dashboard Summary
@router.get("/summary")
def dashboard_summary(db: Session = Depends(get_db)):

    today = date.today()

    return {
        "total_guests": db.query(Guest).count(),
        "total_rooms": db.query(Room).count(),

        "available_rooms": db.query(Room).filter(
            Room.status == "AVAILABLE"
        ).count(),

        "occupied_rooms": db.query(Room).filter(
            Room.status == "OCCUPIED"
        ).count(),

        "total_bookings": db.query(Booking).count(),

        "total_checkins": db.query(CheckIn).filter(
            func.date(CheckIn.actual_checkin_time) == today
        ).count(),

        "total_checkouts": db.query(CheckOut).filter(
            func.date(CheckOut.actual_checkout_time) == today
        ).count(),

        "total_revenue": db.query(
            func.coalesce(func.sum(Invoice.total_amount), 0)
        ).filter(
            Invoice.payment_status == "PAID"
        ).scalar(),

        "pending_payments": db.query(
            func.coalesce(func.sum(Invoice.total_amount), 0)
        ).filter(
            Invoice.payment_status.in_(
                ["PENDING", "PARTIAL", "OVERDUE"]
            )
        ).scalar()
    }


# Monthly Revenue Report
@router.get("/monthly-revenue")
def monthly_revenue(
    year: int = date.today().year,
    db: Session = Depends(get_db)
):

    results = db.query(
        func.month(Invoice.issue_date).label("month"),
        func.sum(Invoice.total_amount).label("revenue")
    ).filter(
        func.year(Invoice.issue_date) == year,
        Invoice.payment_status == "PAID"
    ).group_by(
        func.month(Invoice.issue_date)
    ).order_by(
        func.month(Invoice.issue_date)
    ).all()

    return {
        "year": year,
        "monthly_revenue": [
            {
                "month": row.month,
                "revenue": row.revenue
            }
            for row in results
        ]
    }


# Room Occupancy Report
@router.get("/room-occupancy")
def room_occupancy(db: Session = Depends(get_db)):

    results = db.query(
        Room.status,
        func.count(Room.id).label("total")
    ).group_by(
        Room.status
    ).all()

    total_rooms = db.query(Room).count()

    return {
        "total_rooms": total_rooms,
        "occupancy": [
            {
                "status": row.status,
                "count": row.total,
                "percentage": round(
                    (row.total / total_rooms) * 100, 2
                ) if total_rooms else 0
            }
            for row in results
        ]
    }
