
from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    Query,
    status
)
from sqlalchemy.orm import Session

from app.database.connection import get_db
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


@router.post(
    "/",
    response_model=GuestResponse,
    status_code=status.HTTP_201_CREATED
)
def create_guest(
    guest: GuestCreate,
    db: Session = Depends(get_db)
):
    try:
        return guest_crud.create_guest(db, guest)

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(error)
        )


@router.get("/", response_model=list[GuestResponse])
def get_all_guests(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=100),
    db: Session = Depends(get_db)
):
    return guest_crud.get_all_guests(db, skip, limit)


@router.get("/{guest_id}", response_model=GuestResponse)
def get_guest(
    guest_id: int,
    db: Session = Depends(get_db)
):
    if guest_id <= 0:
        raise HTTPException(
            status_code=400,
            detail="Guest ID must be greater than zero."
        )

    guest = guest_crud.get_guest(db, guest_id)

    if guest is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Guest not found."
        )

    return guest


@router.put("/{guest_id}", response_model=GuestResponse)
def update_guest(
    guest_id: int,
    guest: GuestUpdate,
    db: Session = Depends(get_db)
):
    if guest_id <= 0:
        raise HTTPException(
            status_code=400,
            detail="Guest ID must be greater than zero."
        )

    try:
        updated_guest = guest_crud.update_guest(
            db, guest_id, guest
        )

        if updated_guest is None:
            raise HTTPException(
                status_code=404,
                detail="Guest not found."
            )

        return updated_guest

    except ValueError as error:
        raise HTTPException(
            status_code=409,
            detail=str(error)
        )


@router.delete(
    "/{guest_id}",
    status_code=status.HTTP_200_OK
)
def delete_guest(
    guest_id: int,
    db: Session = Depends(get_db)
):
    if guest_id <= 0:
        raise HTTPException(
            status_code=400,
            detail="Guest ID must be greater than zero."
        )

    try:
        deleted_guest = guest_crud.delete_guest(db, guest_id)

        if deleted_guest is None:
            raise HTTPException(
                status_code=404,
                detail="Guest not found."
            )

        return {
            "message": "Guest deleted successfully."
        }

    except ValueError as error:
        raise HTTPException(
            status_code=409,
            detail=str(error)
        )
