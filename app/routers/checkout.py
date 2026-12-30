
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.core.dependencies import get_current_admin_user
from app.models.user import User
from app.crud import checkout as checkout_crud
from app.schemas.checkout import (
    CheckoutCreate,
    CheckoutUpdate,
    CheckoutResponse,
)

router = APIRouter(
    prefix="/checkouts",
    tags=["Check-outs"]
)


@router.post(
    "/",
    response_model=CheckoutResponse,
    status_code=status.HTTP_201_CREATED
)
def create_checkout(
    checkout_data: CheckoutCreate,
    checked_out_by: int,
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin_user),
):
    try:
        return checkout_crud.create_checkout(
            db,
            checkout_data,
            checked_out_by
        )
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


@router.get("/", response_model=list[CheckoutResponse])
def get_all_checkouts(
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin_user),
):
    return checkout_crud.get_all_checkouts(db)


@router.get("/{checkout_id}", response_model=CheckoutResponse)
def get_checkout(
    checkout_id: int,
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin_user),
):
    checkout = checkout_crud.get_checkout_by_id(db, checkout_id)

    if not checkout:
        raise HTTPException(
            status_code=404,
            detail="Checkout not found"
        )

    return checkout


@router.put("/{checkout_id}", response_model=CheckoutResponse)
def update_checkout(
    checkout_id: int,
    checkout_data: CheckoutUpdate,
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin_user),
):
    checkout = checkout_crud.update_checkout(
        db,
        checkout_id,
        checkout_data
    )

    if not checkout:
        raise HTTPException(
            status_code=404,
            detail="Checkout not found"
        )

    return checkout


@router.delete("/{checkout_id}")
def delete_checkout(
    checkout_id: int,
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin_user),
):
    checkout = checkout_crud.delete_checkout(db, checkout_id)

    if not checkout:
        raise HTTPException(
            status_code=404,
            detail="Checkout not found"
        )

    return {"message": "Checkout deleted successfully"}
