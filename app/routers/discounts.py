
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session

from app.database.connection import get_db

from app.schemas.discount import (
    DiscountCreate,
    DiscountUpdate,
    DiscountResponse,
)
from app.crud import discount as discount_crud

from app.schemas.booking_discount import (
    BookingDiscountCreate,
    BookingDiscountResponse,
)
from app.crud import booking_discount as booking_discount_crud


router = APIRouter(
    prefix="/discounts",
    tags=["Discounts"],
)


# ---------------- DISCOUNT APIs ----------------

@router.post(
    "/",
    response_model=DiscountResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_discount(
    discount: DiscountCreate,
    db: Session = Depends(get_db),
):
    try:
        return discount_crud.create_discount(db, discount)
    except ValueError as e:
        raise HTTPException(status_code=409, detail=str(e))


@router.get("/", response_model=list[DiscountResponse])
def get_all_discounts(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=100),
    db: Session = Depends(get_db),
):
    return discount_crud.get_all_discounts(db, skip, limit)


@router.get("/{discount_id}", response_model=DiscountResponse)
def get_discount(
    discount_id: int,
    db: Session = Depends(get_db),
):
    discount = discount_crud.get_discount(db, discount_id)

    if discount is None:
        raise HTTPException(status_code=404, detail="Discount not found")

    return discount


@router.put("/{discount_id}", response_model=DiscountResponse)
def update_discount(
    discount_id: int,
    discount: DiscountUpdate,
    db: Session = Depends(get_db),
):
    try:
        updated_discount = discount_crud.update_discount(
            db, discount_id, discount
        )
    except ValueError as e:
        raise HTTPException(status_code=409, detail=str(e))

    if updated_discount is None:
        raise HTTPException(status_code=404, detail="Discount not found")

    return updated_discount


@router.delete("/{discount_id}")
def delete_discount(
    discount_id: int,
    db: Session = Depends(get_db),
):
    try:
        deleted_discount = discount_crud.delete_discount(db, discount_id)
    except ValueError as e:
        raise HTTPException(status_code=409, detail=str(e))

    if deleted_discount is None:
        raise HTTPException(status_code=404, detail="Discount not found")

    return {"message": "Discount deleted successfully"}


# ---------------- BOOKING DISCOUNT APIs ----------------

@router.post(
    "/booking-discounts/",
    response_model=BookingDiscountResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_booking_discount(
    booking_discount: BookingDiscountCreate,
    db: Session = Depends(get_db),
):
    try:
        return booking_discount_crud.create_booking_discount(
            db, booking_discount
        )
    except ValueError as e:
        raise HTTPException(status_code=409, detail=str(e))


@router.get(
    "/booking-discounts/",
    response_model=list[BookingDiscountResponse],
)
def get_all_booking_discounts(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=100),
    db: Session = Depends(get_db),
):
    return booking_discount_crud.get_all_booking_discounts(
        db, skip, limit
    )


@router.get(
    "/booking-discounts/booking/{booking_id}",
    response_model=list[BookingDiscountResponse],
)
def get_discounts_by_booking(
    booking_id: int,
    db: Session = Depends(get_db),
):
    return booking_discount_crud.get_discounts_by_booking(db, booking_id)


@router.get(
    "/booking-discounts/{booking_discount_id}",
    response_model=BookingDiscountResponse,
)
def get_booking_discount(
    booking_discount_id: int,
    db: Session = Depends(get_db),
):
    booking_discount = booking_discount_crud.get_booking_discount(
        db, booking_discount_id
    )

    if booking_discount is None:
        raise HTTPException(
            status_code=404,
            detail="Booking discount not found",
        )

    return booking_discount


@router.delete("/booking-discounts/{booking_discount_id}")
def delete_booking_discount(
    booking_discount_id: int,
    db: Session = Depends(get_db),
):
    deleted_booking_discount = (
        booking_discount_crud.delete_booking_discount(
            db, booking_discount_id
        )
    )

    if deleted_booking_discount is None:
        raise HTTPException(
            status_code=404,
            detail="Booking discount not found",
        )

    return {"message": "Booking discount deleted successfully"}
