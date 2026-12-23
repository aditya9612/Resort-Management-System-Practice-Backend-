
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.schemas.guest import (
    GuestCreate,
    GuestUpdate,
    GuestResponse
)
from app.crud import guest as guest_crud


router = APIRouter(
    prefix="/guests",
    tags=["Guests"]
)


# CREATE GUEST
@router.post(
    "/",
    response_model=GuestResponse,
    status_code=status.HTTP_201_CREATED
)
def create_guest(
    guest: GuestCreate,
    db: Session = Depends(get_db)
):

    return guest_crud.create_guest(db, guest)


# GET ALL GUESTS
@router.get(
    "/",
    response_model=List[GuestResponse]
)
def get_guests(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):

    return guest_crud.get_guests(db, skip, limit)


# GET GUEST BY ID
@router.get(
    "/{guest_id}",
    response_model=GuestResponse
)
def get_guest(
    guest_id: int,
    db: Session = Depends(get_db)
):

    db_guest = guest_crud.get_guest(db, guest_id)

    if db_guest is None:
        raise HTTPException(
            status_code=404,
            detail="Guest not found"
        )

    return db_guest


# UPDATE GUEST
@router.put(
    "/{guest_id}",
    response_model=GuestResponse
)
def update_guest(
    guest_id: int,
    guest: GuestUpdate,
    db: Session = Depends(get_db)
):

    db_guest = guest_crud.update_guest(
        db,
        guest_id,
        guest
    )

    if db_guest is None:
        raise HTTPException(
            status_code=404,
            detail="Guest not found"
        )

    return db_guest


# DELETE GUEST
@router.delete(
    "/{guest_id}",
    status_code=status.HTTP_200_OK
)
def delete_guest(
    guest_id: int,
    db: Session = Depends(get_db)
):

    db_guest = guest_crud.delete_guest(db, guest_id)

    if db_guest is None:
        raise HTTPException(
            status_code=404,
            detail="Guest not found"
        )

    return {
        "message": "Guest deleted successfully",
        "guest_id": guest_id
    }
