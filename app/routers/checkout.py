
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.checkout import CheckOutCreate, CheckOutResponse
from app.crud.checkout import create_checkout, get_checkouts, get_checkout


router = APIRouter(
    prefix="/checkouts",
    tags=["Check-outs"]
)


@router.post("/", response_model=CheckOutResponse, status_code=201)
def create_checkout_api(
    data: CheckOutCreate,
    db: Session = Depends(get_db)
):
    return create_checkout(db, data)


@router.get("/", response_model=list[CheckOutResponse])
def get_checkouts_api(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    return get_checkouts(db, skip, limit)


@router.get("/{checkout_id}", response_model=CheckOutResponse)
def get_checkout_api(
    checkout_id: int,
    db: Session = Depends(get_db)
):
    checkout = get_checkout(db, checkout_id)

    if checkout is None:
        raise HTTPException(404, "Check-out not found")

    return checkout
