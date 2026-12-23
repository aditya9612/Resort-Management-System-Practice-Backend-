
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.depends import get_db, get_current_admin
from app.schemas.amenity import (
    AmenityCreate,
    AmenityUpdate,
    AmenityResponse
)
from app.crud import amenity


router = APIRouter(
    prefix="/amenities",
    tags=["Amenities"],
    dependencies=[Depends(get_current_admin)]
)


@router.post("/", response_model=AmenityResponse)
def create_amenity_api(
    amenity_data: AmenityCreate,
    db: Session = Depends(get_db)
):
    return amenity.create_amenity(db, amenity_data)


@router.get("/", response_model=list[AmenityResponse])
def get_all_amenities_api(
    db: Session = Depends(get_db)
):
    return amenity.get_all_amenities(db)


@router.get("/{amenity_id}", response_model=AmenityResponse)
def get_amenity_by_id_api(
    amenity_id: int,
    db: Session = Depends(get_db)
):
    db_amenity = amenity.get_amenity_by_id(db, amenity_id)

    if db_amenity is None:
        raise HTTPException(
            status_code=404,
            detail="Amenity not found"
        )

    return db_amenity


@router.put("/{amenity_id}", response_model=AmenityResponse)
def update_amenity_api(
    amenity_id: int,
    amenity_data: AmenityUpdate,
    db: Session = Depends(get_db)
):
    db_amenity = amenity.get_amenity_by_id(db, amenity_id)

    if db_amenity is None:
        raise HTTPException(
            status_code=404,
            detail="Amenity not found"
        )

    return amenity.update_amenity(
        db,
        db_amenity,
        amenity_data
    )
