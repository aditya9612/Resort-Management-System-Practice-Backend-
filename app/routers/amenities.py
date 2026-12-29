
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.crud import amenity as amenity_crud
from app.schemas.amenity import (
    AmenityCreate,
    AmenityUpdate,
    AmenityResponse,
)
from app.core.dependencies import get_current_admin_user


router = APIRouter(
    prefix="/amenities",
    tags=["Amenities"],
)


# Create a new amenity (Admin only)
@router.post(
    "/",
    response_model=AmenityResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_amenity(
    amenity_data: AmenityCreate,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    existing_amenity = amenity_crud.get_amenity_by_name(
        db,
        amenity_data.name,
    )

    if existing_amenity:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Amenity name already exists",
        )

    return amenity_crud.create_amenity(db, amenity_data)


# Get all amenities (Admin only)
@router.get("/", response_model=list[AmenityResponse])
def get_amenities(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    return amenity_crud.get_amenities(db, skip, limit)


# Get amenity by name (Admin only)
# Static route must be declared before dynamic ID route
@router.get("/by-name/{name}", response_model=AmenityResponse)
def get_amenity_by_name(
    name: str,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    amenity = amenity_crud.get_amenity_by_name(db, name)

    if not amenity:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Amenity not found",
        )

    return amenity


# Get amenity by ID (Admin only)
@router.get("/{amenity_id}", response_model=AmenityResponse)
def get_amenity_by_id(
    amenity_id: int,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    amenity = amenity_crud.get_amenity_by_id(db, amenity_id)

    if not amenity:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Amenity not found",
        )

    return amenity


# Update amenity (Admin only)
@router.put("/{amenity_id}", response_model=AmenityResponse)
def update_amenity(
    amenity_id: int,
    amenity_data: AmenityUpdate,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    amenity = amenity_crud.get_amenity_by_id(db, amenity_id)

    if not amenity:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Amenity not found",
        )

    # Check duplicate name during update
    if amenity_data.name is not None:
        existing_amenity = amenity_crud.get_amenity_by_name(
            db,
            amenity_data.name,
        )

        if existing_amenity and existing_amenity.id != amenity_id:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Amenity name already exists",
            )

    return amenity_crud.update_amenity(
        db,
        amenity,
        amenity_data,
    )


# Delete amenity (Admin only)
@router.delete(
    "/{amenity_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_amenity(
    amenity_id: int,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin_user),
):
    amenity = amenity_crud.get_amenity_by_id(db, amenity_id)

    if not amenity:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Amenity not found",
        )

    amenity_crud.delete_amenity(db, amenity)

    return None
