
from sqlalchemy.orm import Session

from app.models.amenity import Amenity


def create_amenity(db: Session, data: dict):
    amenity = Amenity(**data)
    db.add(amenity)
    db.commit()
    db.refresh(amenity)
    return amenity


def get_all_amenities(db: Session):
    return db.query(Amenity).all()


def get_amenity(db: Session, amenity_id: int):
    return db.query(Amenity).filter(
        Amenity.id == amenity_id
    ).first()


def update_amenity(db: Session, amenity_id: int, data: dict):
    amenity = get_amenity(db, amenity_id)

    if amenity is None:
        return None

    for key, value in data.items():
        setattr(amenity, key, value)

    db.commit()
    db.refresh(amenity)
    return amenity


def delete_amenity(db: Session, amenity_id: int):
    amenity = get_amenity(db, amenity_id)

    if amenity is None:
        return False

    db.delete(amenity)
    db.commit()
    return True
