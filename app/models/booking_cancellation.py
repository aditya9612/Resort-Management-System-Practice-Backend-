from datetime import datetime
from decimal import Decimal
from sqlalchemy import DateTime, ForeignKey, Numeric, String, Text, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.connection import Base

class BookingCancellation(Base):
    __tablename__ = "booking_cancellations"
    __table_args__ = (UniqueConstraint("booking_id", name="uq_booking_cancellation_booking"),)
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    booking_id: Mapped[int] = mapped_column(ForeignKey("bookings.id", ondelete="CASCADE"), nullable=False)
    cancellation_reason: Mapped[str] = mapped_column(Text, nullable=False)
    cancelled_by: Mapped[int | None] = mapped_column(ForeignKey("users.id", ondelete="SET NULL"))
    cancellation_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    cancellation_charge: Mapped[Decimal] = mapped_column(Numeric(12,2), default=0, nullable=False)
    refund_amount: Mapped[Decimal] = mapped_column(Numeric(12,2), default=0, nullable=False)
    cancellation_status: Mapped[str] = mapped_column(String(30), default="REQUESTED", nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    booking: Mapped["Booking"] = relationship(back_populates="cancellation")
    user: Mapped["User | None"] = relationship()
