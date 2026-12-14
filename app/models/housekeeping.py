
from sqlalchemy import (
    Column,
    Integer,
    String,
    Date,
    DateTime,
    ForeignKey,
    Enum,
    Text,
    Index
)
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database import Base


class HousekeepingTask(Base):

    __tablename__ = "housekeeping_tasks"

    id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    task_number = Column(
        String(30),
        unique=True,
        nullable=False,
        index=True
    )

    room_id = Column(
        Integer,
        ForeignKey("rooms.id"),
        nullable=False,
        index=True
    )

    assigned_to = Column(
        Integer,
        ForeignKey("staff.id"),
        nullable=True,
        index=True
    )

    task_type = Column(
        Enum(
            "REGULAR_CLEANING",
            "DEEP_CLEANING",
            "CHECKOUT_CLEANING",
            "MAINTENANCE_CLEANING",
            "ROOM_INSPECTION",
            name="housekeeping_task_type"
        ),
        nullable=False,
        default="REGULAR_CLEANING"
    )

    priority = Column(
        Enum(
            "LOW",
            "MEDIUM",
            "HIGH",
            "URGENT",
            name="housekeeping_priority"
        ),
        nullable=False,
        default="MEDIUM"
    )

    status = Column(
        Enum(
            "PENDING",
            "ASSIGNED",
            "IN_PROGRESS",
            "COMPLETED",
            "CANCELLED",
            name="housekeeping_status"
        ),
        nullable=False,
        default="PENDING",
        index=True
    )

    scheduled_date = Column(
        Date,
        nullable=False
    )

    started_at = Column(
        DateTime,
        nullable=True
    )

    completed_at = Column(
        DateTime,
        nullable=True
    )

    instructions = Column(
        Text,
        nullable=True
    )

    remarks = Column(
        Text,
        nullable=True
    )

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

    room = relationship("Room")

    staff = relationship("Staff")

    __table_args__ = (
        Index(
            "ix_housekeeping_date_status",
            "scheduled_date",
            "status"
        ),
    )

    def __repr__(self):

        return (
            f"<HousekeepingTask("
            f"id={self.id}, "
            f"task_number='{self.task_number}', "
            f"status='{self.status}'"
            f")>"
        )
