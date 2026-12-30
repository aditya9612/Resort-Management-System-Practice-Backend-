from datetime import date, datetime
from decimal import Decimal
from sqlalchemy import Date, DateTime, ForeignKey, Integer, Numeric, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.connection import Base

class Booking(Base):
    __tablename__ = "bookings"
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    booking_number: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    guest_id: Mapped[int] = mapped_column(ForeignKey("guests.id", ondelete="RESTRICT"), nullable=False, index=True)
    room_id: Mapped[int] = mapped_column(ForeignKey("rooms.id", ondelete="RESTRICT"), nullable=False, index=True)
    booking_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    check_in_date: Mapped[date] = mapped_column(Date, nullable=False)
    check_out_date: Mapped[date] = mapped_column(Date, nullable=False)
    adults: Mapped[int] = mapped_column(Integer, default=1, nullable=False)
    children: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    number_of_nights: Mapped[int] = mapped_column(Integer, nullable=False)
    price_per_night: Mapped[Decimal] = mapped_column(Numeric(12,2), nullable=False)
    subtotal: Mapped[Decimal] = mapped_column(Numeric(12,2), nullable=False)
    discount_amount: Mapped[Decimal] = mapped_column(Numeric(12,2), default=0, nullable=False)
    tax_amount: Mapped[Decimal] = mapped_column(Numeric(12,2), default=0, nullable=False)
    total_amount: Mapped[Decimal] = mapped_column(Numeric(12,2), nullable=False)
    booking_status: Mapped[str] = mapped_column(String(30), default="PENDING", nullable=False, index=True)
    special_requests: Mapped[str | None] = mapped_column(Text)
    created_by: Mapped[int | None] = mapped_column(ForeignKey("users.id", ondelete="SET NULL"))
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    primary_guest: Mapped["Guest"] = relationship(back_populates="bookings")
    room: Mapped["Room"] = relationship()
    creator: Mapped["User | None"] = relationship()
    guests: Mapped[list["BookingGuest"]] = relationship(back_populates="booking", cascade="all, delete-orphan")
    status_history: Mapped[list["BookingStatusHistory"]] = relationship(back_populates="booking", cascade="all, delete-orphan")
    cancellation: Mapped["BookingCancellation | None"] = relationship(back_populates="booking", uselist=False, cascade="all, delete-orphan")
    discounts: Mapped[list["BookingDiscount"]] = relationship(back_populates="booking", cascade="all, delete-orphan")
    payments: Mapped[list["Payment"]] = relationship(back_populates="booking")
    refunds: Mapped[list["Refund"]] = relationship(back_populates="booking")
