
from datetime import date

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database.connection import get_db

from app.crud.reports import (
    get_revenue_summary,
    get_daily_revenue,
    get_monthly_revenue,
    get_occupancy_summary,
    get_daily_occupancy,
    get_monthly_occupancy,
)

from app.core.dependencies import get_current_admin_user
from app.models.user import User


router = APIRouter(prefix="/reports", tags=["Reports"])


# =========================================================
# REVENUE REPORT APIs
# =========================================================

@router.get("/revenue")
def revenue_summary_api(
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin_user),
):
    return get_revenue_summary(db)


@router.get("/revenue/daily")
def daily_revenue_api(
    report_date: date = Query(default_factory=date.today),
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin_user),
):
    return get_daily_revenue(db, report_date)


@router.get("/revenue/monthly")
def monthly_revenue_api(
    year: int = Query(..., ge=2000, le=2100),
    month: int = Query(..., ge=1, le=12),
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin_user),
):
    return get_monthly_revenue(db, year, month)


# =========================================================
# OCCUPANCY REPORT APIs
# =========================================================

@router.get("/occupancy")
def occupancy_summary_api(
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin_user),
):
    return get_occupancy_summary(db)


@router.get("/occupancy/daily")
def daily_occupancy_api(
    report_date: date = Query(default_factory=date.today),
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin_user),
):
    return get_daily_occupancy(db, report_date)


@router.get("/occupancy/monthly")
def monthly_occupancy_api(
    year: int = Query(..., ge=2000, le=2100),
    month: int = Query(..., ge=1, le=12),
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin_user),
):
    return get_monthly_occupancy(db, year, month)
