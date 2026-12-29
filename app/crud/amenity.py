
from sqlalchemy.orm import Session

from app.models.amenity import Amenity
from app.schemas.amenity import AmenityCreate, AmenityUpdate


# Create a new amenity
def create_amenity(db: Session, amenity_data: AmenityCreate) -> Amenity:
    new_amenity = Amenity(
        name=amenity_data.name,
        description=amenity_data.description,
    )

    db.add(new_amenity)
    db.commit()
    db.refresh(new_amenity)

    return new_amenity


# Get amenity by ID
def get_amenity_by_id(db: Session, amenity_id: int) -> Amenity | None:
    return db.query(Amenity).filter(Amenity.id == amenity_id).first()


# Get amenity by name
def get_amenity_by_name(db: Session, name: str) -> Amenity | None:
    return db.query(Amenity).filter(Amenity.name == name).first()


# Get all amenities
def get_amenities(db: Session, skip: int = 0, limit: int = 100) -> list[Amenity]:
    return db.query(Amenity).offset(skip).limit(limit).all()


# Update amenity
def update_amenity(
    db: Session,
    amenity: Amenity,
    amenity_data: AmenityUpdate,
) -> Amenity:
    update_data = amenity_data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(amenity, field, value)

    db.commit()
    db.refresh(amenity)

    return amenity


# Delete amenity
def delete_amenity(db: Session, amenity: Amenity) -> None:
    db.delete(amenity)
    db.commit()
