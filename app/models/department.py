
from datetime import datetime

from sqlalchemy import DateTime, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.connection import Base


class Department(Base):
    __tablename__ = "departments"

    # Primary key
    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True,
        autoincrement=True,
    )

    # Department name
    name: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        index=True,
        nullable=False,
    )

    # Department description
    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    # Department status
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

    # ORM relationship
    staff_members: Mapped[list["Staff"]] = relationship(
        back_populates="department",
    )
