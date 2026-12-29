
from datetime import date, datetime, time

from sqlalchemy import Date, DateTime, ForeignKey, String, Text, Time, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.connection import Base


class StaffAttendance(Base):
    __tablename__ = "staff_attendance"

    __table_args__ = (
        UniqueConstraint(
            "staff_id",
            "attendance_date",
            name="uq_staff_attendance_date",
        ),
    )

    # Primary key
    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True,
        autoincrement=True,
    )

    # Staff foreign key
    staff_id: Mapped[int] = mapped_column(
        ForeignKey("staff.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    # Attendance date
    attendance_date: Mapped[date] = mapped_column(
        Date,
        nullable=False,
    )

    # Employee check-in time
    check_in: Mapped[time | None] = mapped_column(
        Time,
        nullable=True,
    )

    # Employee check-out time
    check_out: Mapped[time | None] = mapped_column(
        Time,
        nullable=True,
    )

    # Attendance status
    status: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
    )

    # Optional remarks
    remarks: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    # Record creation time
    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
    )

    # ORM relationship
    staff: Mapped["Staff"] = relationship(
        back_populates="attendances",
    )
