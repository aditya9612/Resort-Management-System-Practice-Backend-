
from sqlalchemy import Date, ForeignKey, String, Numeric
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Booking(Base):
    __tablename__ = "bookings"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)

    # User who created the booking
    user_id: Mapped[int | None] = mapped_column(
        ForeignKey("users.id"),
        nullable=True,
        index=True
    )

    guest_id: Mapped[int] = mapped_column(
        ForeignKey("guests.id"),
        nullable=False
    )

    room_id: Mapped[int] = mapped_column(
        ForeignKey("rooms.id"),
        nullable=False
    )

    check_in: Mapped[object] = mapped_column(Date, nullable=False)
    check_out: Mapped[object] = mapped_column(Date, nullable=False)

    number_of_guests: Mapped[int] = mapped_column(
        nullable=False,
        default=1
    )

    total_amount: Mapped[float] = mapped_column(
        Numeric(10, 2),
        nullable=False
    )

    status: Mapped[str] = mapped_column(
        String(30),
        nullable=False,
        default="PENDING_PAYMENT"
    )

    guest = relationship("Guest", back_populates="bookings")
    room = relationship("Room")
    payments = relationship("Payment", back_populates="booking")
