
from datetime import datetime

from sqlalchemy import (
    DateTime,
    ForeignKey,
    Integer,
    String,
    Text,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.connection import Base


class HousekeepingTask(Base):
    __tablename__ = "housekeeping_tasks"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    task_number: Mapped[str] = mapped_column(
        String(50),
        unique=True,
        nullable=False
    )

    room_id: Mapped[int] = mapped_column(
        ForeignKey("rooms.id"),
        nullable=False
    )

    assigned_staff_id: Mapped[int | None] = mapped_column(
        ForeignKey("staff.id"),
        nullable=True
    )

    task_type: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    priority: Mapped[str] = mapped_column(
        String(30),
        default="NORMAL",
        nullable=False
    )

    task_status: Mapped[str] = mapped_column(
        String(30),
        default="PENDING",
        nullable=False
    )

    assigned_at: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True
    )

    start_at: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True
    )

    completed_at: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True
    )

    remarks: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    created_by: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        server_default=func.now(),
        nullable=False
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )

    # ORM Relationships

    room = relationship("Room")

    assigned_staff = relationship(
        "Staff",
        foreign_keys=[assigned_staff_id]
    )

    created_by_user = relationship(
        "User",
        foreign_keys=[created_by]
    )
