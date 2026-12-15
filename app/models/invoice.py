
from sqlalchemy import (
    Column,
    Integer,
    String,
    Date,
    DateTime,
    Numeric,
    ForeignKey,
    Text,
    Enum
)
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database import Base


class Invoice(Base):

    __tablename__ = "invoices"

    # Primary Key
    id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    # Invoice Number
    invoice_number = Column(
        String(30),
        unique=True,
        nullable=False,
        index=True
    )

    # Foreign Keys
    checkout_id = Column(
        Integer,
        ForeignKey("checkouts.id"),
        nullable=False,
        unique=True,
        index=True
    )

    booking_id = Column(
        Integer,
        ForeignKey("bookings.id"),
        nullable=False,
        index=True
    )

    guest_id = Column(
        Integer,
        ForeignKey("guests.id"),
        nullable=False,
        index=True
    )

    # Invoice Dates
    issue_date = Column(
        Date,
        nullable=False
    )

    due_date = Column(
        Date,
        nullable=True
    )

    # Billing Details
    subtotal = Column(
        Numeric(10, 2),
        nullable=False
    )

    discount = Column(
        Numeric(10, 2),
        nullable=False,
        default=0
    )

    tax_amount = Column(
        Numeric(10, 2),
        nullable=False,
        default=0
    )

    total_amount = Column(
        Numeric(10, 2),
        nullable=False
    )

    # Payment Details
    payment_status = Column(
        Enum(
            "PENDING",
            "PAID",
            "PARTIAL",
            "OVERDUE",
            "CANCELLED",
            name="invoice_payment_status"
        ),
        nullable=False,
        default="PENDING",
        index=True
    )

    payment_method = Column(
        String(50),
        nullable=True
    )

    # Additional Information
    notes = Column(
        Text,
        nullable=True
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

    # Relationships
    checkout = relationship("CheckOut")
    booking = relationship("Booking")
    guest = relationship("Guest")

    def __repr__(self):

        return (
            f"<Invoice("
            f"id={self.id}, "
            f"invoice_number='{self.invoice_number}', "
            f"total_amount={self.total_amount}, "
            f"payment_status='{self.payment_status}'"
            f")>"
        )
