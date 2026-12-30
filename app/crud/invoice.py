
from datetime import datetime
from decimal import Decimal

from sqlalchemy.orm import Session

from app.models.invoice import Invoice
from app.schemas.invoice import InvoiceCreate, InvoiceUpdate


ZERO = Decimal("0.00")


def calculate_invoice(invoice):
    invoice.grand_total = (
        invoice.subtotal
        - invoice.discount_amount
        + invoice.tax_amount
        + invoice.additional_charges
    )

    if invoice.grand_total < ZERO:
        raise ValueError("Invoice total cannot be negative")

    if invoice.paid_amount > invoice.grand_total:
        raise ValueError("Paid amount cannot exceed grand total")

    invoice.balance_amount = (
        invoice.grand_total - invoice.paid_amount
    )

    if invoice.balance_amount == ZERO:
        invoice.invoice_status = "PAID"
    elif invoice.paid_amount > ZERO:
        invoice.invoice_status = "PARTIALLY_PAID"
    else:
        invoice.invoice_status = "UNPAID"


def generate_invoice_number(db: Session) -> str:
    last_invoice = (
        db.query(Invoice)
        .order_by(Invoice.id.desc())
        .first()
    )

    next_id = last_invoice.id + 1 if last_invoice else 1

    return f"INV-{datetime.now().year}-{next_id:05d}"


def create_invoice(
    db: Session,
    invoice_data: InvoiceCreate,
    generated_by: int
):
    invoice = Invoice(
        **invoice_data.model_dump(),
        generated_by=generated_by,
        invoice_number=generate_invoice_number(db),
        grand_total=ZERO,
        balance_amount=ZERO,
        invoice_status="UNPAID"
    )

    calculate_invoice(invoice)

    db.add(invoice)
    db.commit()
    db.refresh(invoice)

    return invoice


def get_all_invoices(db: Session):
    return (
        db.query(Invoice)
        .order_by(Invoice.id.desc())
        .all()
    )


def get_invoice_by_id(db: Session, invoice_id: int):
    return (
        db.query(Invoice)
        .filter(Invoice.id == invoice_id)
        .first()
    )


def update_invoice(
    db: Session,
    invoice_id: int,
    invoice_data: InvoiceUpdate
):
    invoice = get_invoice_by_id(db, invoice_id)

    if not invoice:
        return None

    update_data = invoice_data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(invoice, field, value)

    try:
        calculate_invoice(invoice)
        db.commit()
        db.refresh(invoice)
    except ValueError:
        db.rollback()
        raise

    return invoice


def delete_invoice(db: Session, invoice_id: int):
    invoice = get_invoice_by_id(db, invoice_id)

    if not invoice:
        return None

    db.delete(invoice)
    db.commit()

    return invoice
