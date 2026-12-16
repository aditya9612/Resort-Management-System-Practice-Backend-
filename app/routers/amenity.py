
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.crud.amenity import (
    create_amenity,
    get_all_amenities,
    get_amenity,
    update_amenity,
    delete_amenity,
)

router = APIRouter(prefix="/amenities", tags=["Amenities"])


@router.post("/")
def add_amenity(data: dict, db: Session = Depends(get_db)):
    return create_amenity(db, data)


@router.get("/")
def list_amenities(db: Session = Depends(get_db)):
    return get_all_amenities(db)


@router.get("/{amenity_id}")
def get_amenity_details(
    amenity_id: int,
    db: Session = Depends(get_db)
):
    amenity = get_amenity(db, amenity_id)

    if amenity is None:
        raise HTTPException(status_code=404, detail="Amenity not found")

    return amenity


@router.put("/{amenity_id}")
def edit_amenity(
    amenity_id: int,
    data: dict,
    db: Session = Depends(get_db)
):
    amenity = update_amenity(db, amenity_id, data)

    if amenity is None:
        raise HTTPException(status_code=404, detail="Amenity not found")

    return amenity


@router.delete("/{amenity_id}")
def remove_amenity(
    amenity_id: int,
    db: Session = Depends(get_db)
):
    deleted = delete_amenity(db, amenity_id)

    if not deleted:
        raise HTTPException(status_code=404, detail="Amenity not found")

    return {"message": "Amenity deleted successfully"}
