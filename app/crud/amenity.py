
from sqlalchemy.orm import Session

from app.models.amenity import Amenity
from app.schemas.amenity import AmenityCreate, AmenityUpdate


def create_amenity(db: Session, amenity: AmenityCreate):
    db_amenity = Amenity(
        name=amenity.name,
        description=amenity.description
    )

    db.add(db_amenity)
    db.commit()
    db.refresh(db_amenity)

    return db_amenity


def get_all_amenities(db: Session):
    return db.query(Amenity).all()


def get_amenity_by_id(db: Session, amenity_id: int):
    return db.query(Amenity).filter(
        Amenity.id == amenity_id
    ).first()


def update_amenity(
    db: Session,
    db_amenity: Amenity,
    amenity: AmenityUpdate
):
    if amenity.name is not None:
        db_amenity.name = amenity.name

    if amenity.description is not None:
        db_amenity.description = amenity.description

    if amenity.status is not None:
        db_amenity.status = amenity.status

    db.commit()
    db.refresh(db_amenity)

    return db_amenity


def deactivate_amenity(db: Session, db_amenity: Amenity):
    db_amenity.status = False

    db.commit()
    db.refresh(db_amenity)

    return db_amenity
