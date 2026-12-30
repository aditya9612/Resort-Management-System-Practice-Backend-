
from datetime import date, datetime, time, timedelta

from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models.payment import Payment
from app.models.refund import Refund
from app.models.checkin import Checkin
from app.models.checkout import Checkout
from app.models.room import Room


# =========================================================
# REVENUE REPORTS
# =========================================================

def get_revenue_summary(db: Session):
    total_received = (
        db.query(func.coalesce(func.sum(Payment.amount), 0))
        .filter(Payment.payment_status == "COMPLETED")
        .scalar()
    )

    total_refunded = (
        db.query(func.coalesce(func.sum(Refund.amount), 0))
        .filter(Refund.refund_status == "COMPLETED")
        .scalar()
    )

    return {
        "total_received": total_received,
        "total_refunded": total_refunded,
        "net_revenue": total_received - total_refunded,
    }


def get_daily_revenue(db: Session, report_date: date):
    start_datetime = datetime.combine(report_date, time.min)
    end_datetime = start_datetime + timedelta(days=1)

    received = (
        db.query(func.coalesce(func.sum(Payment.amount), 0))
        .filter(
            Payment.payment_status == "COMPLETED",
            Payment.payment_date >= start_datetime,
            Payment.payment_date < end_datetime,
        )
        .scalar()
    )

    refunded = (
        db.query(func.coalesce(func.sum(Refund.amount), 0))
        .filter(
            Refund.refund_status == "COMPLETED",
            Refund.processed_at >= start_datetime,
            Refund.processed_at < end_datetime,
        )
        .scalar()
    )

    return {
        "date": report_date,
        "total_received": received,
        "total_refunded": refunded,
        "net_revenue": received - refunded,
    }


def get_monthly_revenue(db: Session, year: int, month: int):
    if month < 1 or month > 12:
        raise ValueError("Month must be between 1 and 12")

    start_date = date(year, month, 1)

    if month == 12:
        next_month = date(year + 1, 1, 1)
    else:
        next_month = date(year, month + 1, 1)

    start_datetime = datetime.combine(start_date, time.min)
    end_datetime = datetime.combine(next_month, time.min)

    received = (
        db.query(func.coalesce(func.sum(Payment.amount), 0))
        .filter(
            Payment.payment_status == "COMPLETED",
            Payment.payment_date >= start_datetime,
            Payment.payment_date < end_datetime,
        )
        .scalar()
    )

    refunded = (
        db.query(func.coalesce(func.sum(Refund.amount), 0))
        .filter(
            Refund.refund_status == "COMPLETED",
            Refund.processed_at >= start_datetime,
            Refund.processed_at < end_datetime,
        )
        .scalar()
    )

    return {
        "year": year,
        "month": month,
        "total_received": received,
        "total_refunded": refunded,
        "net_revenue": received - refunded,
    }


# =========================================================
# OCCUPANCY REPORTS
# =========================================================

def get_occupancy_for_date(db: Session, report_date: date):
    start_datetime = datetime.combine(report_date, time.min)
    end_datetime = start_datetime + timedelta(days=1)

    total_rooms = db.query(Room).count()

    occupied_rooms = (
        db.query(func.count(func.distinct(Checkin.room_id)))
        .outerjoin(
            Checkout,
            Checkout.checkin_id == Checkin.id
        )
        .filter(
            Checkin.actual_checkin_datetime < end_datetime,
            (
                Checkout.actual_checkout_datetime.is_(None)
                | (
                    Checkout.actual_checkout_datetime
                    > start_datetime
                )
            )
        )
        .scalar()
        or 0
    )

    occupancy_percentage = (
        round((occupied_rooms / total_rooms) * 100, 2)
        if total_rooms > 0 else 0
    )

    return {
        "date": report_date,
        "total_rooms": total_rooms,
        "occupied_rooms": occupied_rooms,
        "vacant_rooms": max(total_rooms - occupied_rooms, 0),
        "occupancy_percentage": occupancy_percentage,
    }


def get_occupancy_summary(db: Session):
    return get_occupancy_for_date(db, date.today())


def get_daily_occupancy(db: Session, report_date: date):
    return get_occupancy_for_date(db, report_date)


def get_monthly_occupancy(db: Session, year: int, month: int):
    if month < 1 or month > 12:
        raise ValueError("Month must be between 1 and 12")

    start_date = date(year, month, 1)

    if month == 12:
        next_month = date(year + 1, 1, 1)
    else:
        next_month = date(year, month + 1, 1)

    start_datetime = datetime.combine(start_date, time.min)
    end_datetime = datetime.combine(next_month, time.min)

    # Query 1: Total rooms
    total_rooms = db.query(Room).count()

    # Query 2: Fetch all stays overlapping this month
    stays = (
        db.query(
            Checkin.room_id,
            Checkin.actual_checkin_datetime,
            Checkout.actual_checkout_datetime,
        )
        .outerjoin(
            Checkout,
            Checkout.checkin_id == Checkin.id,
        )
        .filter(
            Checkin.actual_checkin_datetime < end_datetime,
            (
                Checkout.actual_checkout_datetime.is_(None)
                | (
                    Checkout.actual_checkout_datetime
                    > start_datetime
                )
            ),
        )
        .all()
    )

    daily_percentages = []
    current_date = start_date

    while current_date < next_month:
        day_start = datetime.combine(current_date, time.min)
        day_end = day_start + timedelta(days=1)

        occupied_room_ids = {
            room_id
            for room_id, checkin_time, checkout_time in stays
            if checkin_time < day_end
            and (
                checkout_time is None
                or checkout_time > day_start
            )
        }

        occupied_rooms = len(occupied_room_ids)

        occupancy_percentage = (
            (occupied_rooms / total_rooms) * 100
            if total_rooms > 0 else 0
        )

        daily_percentages.append(occupancy_percentage)

        current_date += timedelta(days=1)

    average_occupancy = (
        round(
            sum(daily_percentages) / len(daily_percentages),
            2
        )
        if daily_percentages else 0
    )

    return {
        "year": year,
        "month": month,
        "total_rooms": total_rooms,
        "average_occupancy_percentage": average_occupancy,
    }
