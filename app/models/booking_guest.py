from datetime import datetime
from sqlalchemy import DateTime, ForeignKey, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.connection import Base

class BookingGuest(Base):
    __tablename__ = "booking_guests"
    __table_args__ = (UniqueConstraint("booking_id", "guest_id", name="uq_booking_guest"),)
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    booking_id: Mapped[int] = mapped_column(ForeignKey("bookings.id", ondelete="CASCADE"), nullable=False, index=True)
    guest_id: Mapped[int] = mapped_column(ForeignKey("guests.id", ondelete="RESTRICT"), nullable=False, index=True)
    guest_type: Mapped[str] = mapped_column(String(30), default="ADULT", nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    booking: Mapped["Booking"] = relationship(back_populates="guests")
    guest: Mapped["Guest"] = relationship(back_populates="booking_links")
