
from datetime import date, datetime, time, timedelta
from decimal import Decimal

from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models.booking import Booking
from app.models.guest import Guest
from app.models.room import Room
from app.models.checkin import Checkin
from app.models.checkout import Checkout
from app.models.housekeeping import HousekeepingTask
from app.models.invoice import Invoice
from app.models.payment import Payment
from app.models.refund import Refund


def get_dashboard_summary(db: Session):

    today = date.today()
    start_of_day = datetime.combine(today, time.min)
    start_of_next_day = start_of_day + timedelta(days=1)

    zero = Decimal("0.00")

    # Booking, Guest and Room statistics
    total_bookings = db.query(Booking).count()
    total_guests = db.query(Guest).count()
    total_rooms = db.query(Room).count()

    available_rooms = (
        db.query(Room)
        .filter(func.lower(Room.status) == "available")
        .count()
    )

    # Currently occupied rooms:
    # Check-in exists but corresponding check-out does not exist.
    occupied_rooms = (
        db.query(Checkin)
        .outerjoin(
            Checkout,
            Checkout.checkin_id == Checkin.id
        )
        .filter(Checkout.id.is_(None))
        .count()
    )

    occupancy_percentage = (
        round((occupied_rooms / total_rooms) * 100, 2)
        if total_rooms > 0 else 0
    )

    # Check-in statistics
    total_checkins = db.query(Checkin).count()

    today_checkins = (
        db.query(Checkin)
        .filter(
            Checkin.actual_checkin_datetime >= start_of_day,
            Checkin.actual_checkin_datetime < start_of_next_day
        )
        .count()
    )

    # Check-out statistics
    total_checkouts = db.query(Checkout).count()

    today_checkouts = (
        db.query(Checkout)
        .filter(
            Checkout.actual_checkout_datetime >= start_of_day,
            Checkout.actual_checkout_datetime < start_of_next_day
        )
        .count()
    )

    # Housekeeping statistics
    total_housekeeping_tasks = db.query(HousekeepingTask).count()

    pending_tasks = (
        db.query(HousekeepingTask)
        .filter(HousekeepingTask.task_status == "PENDING")
        .count()
    )

    completed_tasks = (
        db.query(HousekeepingTask)
        .filter(HousekeepingTask.task_status == "COMPLETED")
        .count()
    )

    # Invoice statistics
    total_invoices = db.query(Invoice).count()

    total_invoice_amount = (
        db.query(func.sum(Invoice.grand_total)).scalar() or zero
    )

    paid_amount = (
        db.query(func.sum(Invoice.paid_amount)).scalar() or zero
    )

    balance_amount = (
        db.query(func.sum(Invoice.balance_amount)).scalar() or zero
    )

    # Actual received payments
    total_received = (
        db.query(func.sum(Payment.amount))
        .filter(Payment.payment_status == "COMPLETED")
        .scalar() or zero
    )

    # Completed refunds
    total_refunded = (
        db.query(func.sum(Refund.amount))
        .filter(Refund.refund_status == "COMPLETED")
        .scalar() or zero
    )

    # Actual net revenue
    net_revenue = total_received - total_refunded

    return {
        "booking_statistics": {
            "total_bookings": total_bookings,
            "total_guests": total_guests,
        },
        "room_statistics": {
            "total_rooms": total_rooms,
            "available_rooms": available_rooms,
            "occupied_rooms": occupied_rooms,
            "occupancy_percentage": occupancy_percentage,
        },
        "checkin_statistics": {
            "total_checkins": total_checkins,
            "today_checkins": today_checkins,
        },
        "checkout_statistics": {
            "total_checkouts": total_checkouts,
            "today_checkouts": today_checkouts,
        },
        "housekeeping_statistics": {
            "total_tasks": total_housekeeping_tasks,
            "pending_tasks": pending_tasks,
            "completed_tasks": completed_tasks,
        },
        "invoice_statistics": {
            "total_invoices": total_invoices,
            "total_invoice_amount": total_invoice_amount,
            "paid_amount": paid_amount,
            "outstanding_balance": balance_amount,
        },
        "revenue_statistics": {
            "total_received": total_received,
            "total_refunded": total_refunded,
            "net_revenue": net_revenue,
        },
    }
