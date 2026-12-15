
<<<<<<< HEAD
from sqlalchemy import (
    Column,
    Integer,
    String,
    Boolean,
    Date,
    DateTime,
    Numeric
)
from sqlalchemy.sql import func

from app.database import Base


class Staff(Base):

    __tablename__ = "staff"

    # Primary Key
    id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    # Staff Information
    staff_number = Column(
        String(30),
        unique=True,
        nullable=False,
        index=True
    )

    first_name = Column(
        String(100),
        nullable=False
    )

    last_name = Column(
        String(100),
        nullable=False
    )

    email = Column(
        String(150),
        unique=True,
        nullable=True,
        index=True
    )

    phone = Column(
        String(20),
        nullable=False,
        index=True
    )

    # Job Information
    designation = Column(
        String(100),
        nullable=False
    )

    department = Column(
        String(100),
        nullable=True
    )

    hire_date = Column(
        Date,
        nullable=True
    )

    salary = Column(
        Numeric(10, 2),
        nullable=True
    )

    # Staff Status
    is_active = Column(
        Boolean,
        nullable=False,
        default=True
    )

    # Timestamps
    created_at = Column(
        DateTime,
        nullable=False,
        server_default=func.now()
    )

    updated_at = Column(
        DateTime,
        nullable=False,
        server_default=func.now(),
        onupdate=func.now()
    )

    def __repr__(self):

        return (
            f"<Staff("
            f"id={self.id}, "
            f"staff_number='{self.staff_number}', "
            f"first_name='{self.first_name}', "
            f"last_name='{self.last_name}'"
            f")>"
        )
=======
from sqlalchemy import Column, Integer, String, Date, DateTime, Numeric
from sqlalchemy.sql import func

from app.database.connection import Base


class Staff(Base):
    __tablename__ = "staff"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(100), nullable=False)
    email = Column(String(150), unique=True, nullable=True)
    phone = Column(String(20), unique=True, nullable=True)
    designation = Column(String(100), nullable=False)
    department = Column(String(100), nullable=False)
    joining_date = Column(Date, nullable=False)
    salary = Column(Numeric(10, 2), nullable=False)
    status = Column(String(20), default="ACTIVE", nullable=False)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now()
    )
>>>>>>> origin/snehal
