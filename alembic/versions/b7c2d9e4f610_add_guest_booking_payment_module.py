"""Add Guest, Booking, Discount, Payment and Refund module.

Revision ID: b7c2d9e4f610
Revises: 9e19f30a55d5
"""
from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa

revision: str = "b7c2d9e4f610"
down_revision: Union[str, Sequence[str], None] = "9e19f30a55d5"
branch_labels = None
depends_on = None

def upgrade() -> None:
    op.create_table(
        "guests",
        sa.Column("id", sa.Integer(), primary_key=True, autoincrement=True),
        sa.Column("first_name", sa.String(100), nullable=False),
        sa.Column("last_name", sa.String(100), nullable=False),
        sa.Column("email", sa.String(150), nullable=True),
        sa.Column("phone", sa.String(20), nullable=False),
        sa.Column("gender", sa.String(20)),
        sa.Column("date_of_birth", sa.Date()),
        sa.Column("address", sa.Text()),
        sa.Column("city", sa.String(100)),
        sa.Column("state", sa.String(100)),
        sa.Column("country", sa.String(100)),
        sa.Column("id_proof_type", sa.String(50)),
        sa.Column("id_proof_number", sa.String(100)),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.Column("updated_at", sa.DateTime(), nullable=False),
        sa.UniqueConstraint("email", name="uq_guests_email"),
        sa.UniqueConstraint("phone", name="uq_guests_phone"),
    )
    op.create_index("ix_guests_phone", "guests", ["phone"])
    op.create_table(
        "bookings",
        sa.Column("id", sa.Integer(), primary_key=True, autoincrement=True),
        sa.Column("booking_number", sa.String(50), nullable=False),
        sa.Column("guest_id", sa.Integer(), sa.ForeignKey("guests.id", ondelete="RESTRICT"), nullable=False),
        sa.Column("room_id", sa.Integer(), sa.ForeignKey("rooms.id", ondelete="RESTRICT"), nullable=False),
        sa.Column("booking_date", sa.DateTime(), nullable=False),
        sa.Column("check_in_date", sa.Date(), nullable=False),
        sa.Column("check_out_date", sa.Date(), nullable=False),
        sa.Column("adults", sa.Integer(), nullable=False, server_default="1"),
        sa.Column("children", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("number_of_nights", sa.Integer(), nullable=False),
        sa.Column("price_per_night", sa.Numeric(12,2), nullable=False),
        sa.Column("subtotal", sa.Numeric(12,2), nullable=False),
        sa.Column("discount_amount", sa.Numeric(12,2), nullable=False, server_default="0"),
        sa.Column("tax_amount", sa.Numeric(12,2), nullable=False, server_default="0"),
        sa.Column("total_amount", sa.Numeric(12,2), nullable=False),
        sa.Column("booking_status", sa.String(30), nullable=False, server_default="PENDING"),
        sa.Column("special_requests", sa.Text()),
        sa.Column("created_by", sa.Integer(), sa.ForeignKey("users.id", ondelete="SET NULL")),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.Column("updated_at", sa.DateTime(), nullable=False),
        sa.UniqueConstraint("booking_number", name="uq_bookings_booking_number"),
    )
    op.create_index("ix_bookings_guest_id", "bookings", ["guest_id"])
    op.create_index("ix_bookings_room_id", "bookings", ["room_id"])
    op.create_index("ix_bookings_booking_status", "bookings", ["booking_status"])
    op.create_table(
        "booking_guests",
        sa.Column("id", sa.Integer(), primary_key=True, autoincrement=True),
        sa.Column("booking_id", sa.Integer(), sa.ForeignKey("bookings.id", ondelete="CASCADE"), nullable=False),
        sa.Column("guest_id", sa.Integer(), sa.ForeignKey("guests.id", ondelete="RESTRICT"), nullable=False),
        sa.Column("guest_type", sa.String(30), nullable=False, server_default="ADULT"),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.UniqueConstraint("booking_id", "guest_id", name="uq_booking_guest"),
    )
    op.create_table(
        "booking_status_history",
        sa.Column("id", sa.Integer(), primary_key=True, autoincrement=True),
        sa.Column("booking_id", sa.Integer(), sa.ForeignKey("bookings.id", ondelete="CASCADE"), nullable=False),
        sa.Column("old_status", sa.String(30)),
        sa.Column("new_status", sa.String(30), nullable=False),
        sa.Column("changed_by", sa.Integer(), sa.ForeignKey("users.id", ondelete="SET NULL")),
        sa.Column("remarks", sa.Text()),
        sa.Column("changed_at", sa.DateTime(), nullable=False),
    )
    op.create_table(
        "booking_cancellations",
        sa.Column("id", sa.Integer(), primary_key=True, autoincrement=True),
        sa.Column("booking_id", sa.Integer(), sa.ForeignKey("bookings.id", ondelete="CASCADE"), nullable=False),
        sa.Column("cancellation_reason", sa.Text(), nullable=False),
        sa.Column("cancelled_by", sa.Integer(), sa.ForeignKey("users.id", ondelete="SET NULL")),
        sa.Column("cancellation_date", sa.DateTime(), nullable=False),
        sa.Column("cancellation_charge", sa.Numeric(12,2), nullable=False, server_default="0"),
        sa.Column("refund_amount", sa.Numeric(12,2), nullable=False, server_default="0"),
        sa.Column("cancellation_status", sa.String(30), nullable=False, server_default="REQUESTED"),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.UniqueConstraint("booking_id", name="uq_booking_cancellation_booking"),
    )
    op.create_table(
        "discounts",
        sa.Column("id", sa.Integer(), primary_key=True, autoincrement=True),
        sa.Column("discount_name", sa.String(100), nullable=False),
        sa.Column("discount_code", sa.String(50), nullable=False),
        sa.Column("description", sa.Text()),
        sa.Column("discount_type", sa.String(20), nullable=False),
        sa.Column("discount_value", sa.Numeric(12,2), nullable=False),
        sa.Column("max_discount_amount", sa.Numeric(12,2)),
        sa.Column("min_booking_amount", sa.Numeric(12,2), nullable=False, server_default="0"),
        sa.Column("start_date", sa.Date(), nullable=False),
        sa.Column("end_date", sa.Date(), nullable=False),
        sa.Column("usage_limit", sa.Integer()),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.Column("updated_at", sa.DateTime(), nullable=False),
        sa.UniqueConstraint("discount_code", name="uq_discounts_discount_code"),
    )
    op.create_table(
        "booking_discounts",
        sa.Column("id", sa.Integer(), primary_key=True, autoincrement=True),
        sa.Column("booking_id", sa.Integer(), sa.ForeignKey("bookings.id", ondelete="CASCADE"), nullable=False),
        sa.Column("discount_id", sa.Integer(), sa.ForeignKey("discounts.id", ondelete="RESTRICT"), nullable=False),
        sa.Column("discount_amount", sa.Numeric(12,2), nullable=False),
        sa.Column("applied_at", sa.DateTime(), nullable=False),
        sa.UniqueConstraint("booking_id", "discount_id", name="uq_booking_discount"),
    )
    op.create_table(
        "payments",
        sa.Column("id", sa.Integer(), primary_key=True, autoincrement=True),
        sa.Column("payment_number", sa.String(50), nullable=False),
        sa.Column("booking_id", sa.Integer(), sa.ForeignKey("bookings.id", ondelete="RESTRICT"), nullable=False),
        sa.Column("amount", sa.Numeric(12,2), nullable=False),
        sa.Column("payment_method", sa.String(30), nullable=False),
        sa.Column("transaction_reference", sa.String(150)),
        sa.Column("payment_status", sa.String(30), nullable=False, server_default="PENDING"),
        sa.Column("payment_date", sa.DateTime()),
        sa.Column("received_by", sa.Integer(), sa.ForeignKey("users.id", ondelete="SET NULL")),
        sa.Column("notes", sa.Text()),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.Column("updated_at", sa.DateTime(), nullable=False),
        sa.UniqueConstraint("payment_number", name="uq_payments_payment_number"),
    )
    op.create_table(
        "refunds",
        sa.Column("id", sa.Integer(), primary_key=True, autoincrement=True),
        sa.Column("refund_number", sa.String(50), nullable=False),
        sa.Column("payment_id", sa.Integer(), sa.ForeignKey("payments.id", ondelete="RESTRICT"), nullable=False),
        sa.Column("booking_id", sa.Integer(), sa.ForeignKey("bookings.id", ondelete="RESTRICT"), nullable=False),
        sa.Column("amount", sa.Numeric(12,2), nullable=False),
        sa.Column("refund_reason", sa.Text(), nullable=False),
        sa.Column("refund_method", sa.String(30), nullable=False),
        sa.Column("refund_status", sa.String(30), nullable=False, server_default="PENDING"),
        sa.Column("processed_by", sa.Integer(), sa.ForeignKey("users.id", ondelete="SET NULL")),
        sa.Column("processed_at", sa.DateTime()),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.UniqueConstraint("refund_number", name="uq_refunds_refund_number"),
    )

    op.create_index("ix_booking_guests_booking_id", "booking_guests", ["booking_id"])
    op.create_index("ix_booking_guests_guest_id", "booking_guests", ["guest_id"])
    op.create_index("ix_booking_status_history_booking_id", "booking_status_history", ["booking_id"])
    op.create_index("ix_booking_discounts_booking_id", "booking_discounts", ["booking_id"])
    op.create_index("ix_booking_discounts_discount_id", "booking_discounts", ["discount_id"])
    op.create_index("ix_payments_booking_id", "payments", ["booking_id"])
    op.create_index("ix_refunds_payment_id", "refunds", ["payment_id"])
    op.create_index("ix_refunds_booking_id", "refunds", ["booking_id"])

def downgrade() -> None:
    op.drop_index("ix_refunds_booking_id", table_name="refunds")
    op.drop_index("ix_refunds_payment_id", table_name="refunds")
    op.drop_index("ix_payments_booking_id", table_name="payments")
    op.drop_index("ix_booking_discounts_discount_id", table_name="booking_discounts")
    op.drop_index("ix_booking_discounts_booking_id", table_name="booking_discounts")
    op.drop_index("ix_booking_status_history_booking_id", table_name="booking_status_history")
    op.drop_index("ix_booking_guests_guest_id", table_name="booking_guests")
    op.drop_index("ix_booking_guests_booking_id", table_name="booking_guests")
    op.drop_table("refunds")
    op.drop_table("payments")
    op.drop_table("booking_discounts")
    op.drop_table("discounts")
    op.drop_table("booking_cancellations")
    op.drop_table("booking_status_history")
    op.drop_table("booking_guests")
    op.drop_table("bookings")
    op.drop_index("ix_guests_phone", table_name="guests")
    op.drop_table("guests")
