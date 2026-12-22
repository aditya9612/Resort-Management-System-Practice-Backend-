
from sqlalchemy.orm import Session

from app.models.guest import Guest
from app.schemas.guest import GuestCreate, GuestUpdate


# CREATE GUEST
def create_guest(db: Session, guest: GuestCreate):

    db_guest = Guest(**guest.model_dump())

    db.add(db_guest)
    db.commit()
    db.refresh(db_guest)

    return db_guest


# GET ALL GUESTS
def get_guests(db: Session, skip: int = 0, limit: int = 100):

    return (
        db.query(Guest)
        .offset(skip)
        .limit(limit)
        .all()
    )


# GET GUEST BY ID
def get_guest(db: Session, guest_id: int):

    return (
        db.query(Guest)
        .filter(Guest.id == guest_id)
        .first()
    )


# UPDATE GUEST
def update_guest(
    db: Session,
    guest_id: int,
    guest_data: GuestUpdate
):

    db_guest = get_guest(db, guest_id)

    if db_guest is None:
        return None

    update_data = guest_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(db_guest, key, value)

    db.commit()
    db.refresh(db_guest)

    return db_guest


# DELETE GUEST
def delete_guest(db: Session, guest_id: int):

    db_guest = get_guest(db, guest_id)

    if db_guest is None:
        return None

    db.delete(db_guest)
    db.commit()

    return db_guest
