
from datetime import date, datetime
from decimal import Decimal

from sqlalchemy import Date, DateTime, ForeignKey, Numeric, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.connection import Base


class Staff(Base):
    __tablename__ = "staff"

    # Primary key
    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True,
        autoincrement=True,
    )

    # Staff full name
    full_name: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
    )

    # Staff email address
    email: Mapped[str | None] = mapped_column(
        String(150),
        unique=True,
        nullable=True,
    )

    # Staff contact number
    phone: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
    )

    # Staff job designation
    designation: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    # Department foreign key
    department_id: Mapped[int] = mapped_column(
        ForeignKey("departments.id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )

    # Optional system user foreign key
    user_id: Mapped[int | None] = mapped_column(
        ForeignKey("users.id", ondelete="SET NULL"),
        unique=True,
        nullable=True,
        index=True,
    )

    # Staff joining date
    joining_date: Mapped[date] = mapped_column(
        Date,
        nullable=False,
    )

    # Staff salary
    salary: Mapped[Decimal] = mapped_column(
        Numeric(10, 2),
        nullable=False,
    )

    # Staff address
    address: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    # Staff employment status
    is_active: Mapped[bool] = mapped_column(
        default=True,
        nullable=False,
    )

    # Record creation time
    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
    )

    # ORM relationships
    department: Mapped["Department"] = relationship(
        back_populates="staff_members",
    )

    user: Mapped["User | None"] = relationship(
        back_populates="staff",
    )

    attendances: Mapped[list["StaffAttendance"]] = relationship(
        back_populates="staff",
        cascade="all, delete-orphan",
    )
