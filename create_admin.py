from getpass import getpass

from app.database.connection import SessionLocal
from app.models.user import User
from app.core.security import hash_password


db = SessionLocal()

try:
    full_name = input("Enter Admin Name: ")
    email = input("Enter Admin Email: ")
    password = getpass("Enter Admin Password: ")

    existing_user = db.query(User).filter(
        User.email == email
    ).first()

    if existing_user:
        print("User with this email already exists!")

    else:
        admin = User(
            full_name=full_name,
            email=email,
            password=hash_password(password),
            role="ADMIN",
            is_active=True
        )

        db.add(admin)
        db.commit()

        print("Admin created successfully!")

except Exception as e:
    db.rollback()
    print("Error:", e)

finally:
    db.close()