
from sqlalchemy.orm import Session

from app.models.user import User
from app.schemas.admin import AdminCreateSchema
from app.core.security import hash_password


def create_admin(db: Session, admin_data: AdminCreateSchema):

    # Check whether email already exists
    existing_admin = db.query(User).filter(
        User.email == admin_data.email
    ).first()

    if existing_admin:
        return None

    # Create new Admin
    db_admin = User(
        full_name=admin_data.full_name,
        email=admin_data.email,
        password=hash_password(admin_data.password),
        role="ADMIN",
        is_active=True
    )

    db.add(db_admin)
    db.commit()
    db.refresh(db_admin)

    return db_admin
