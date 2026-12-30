
from decimal import Decimal

from sqlalchemy import func
from sqlalchemy.orm import Session

from app.crud.invoice import calculate_invoice
from app.models.invoice import Invoice
from app.models.invoice_item import InvoiceItem
from app.schemas.invoice_item import (
    InvoiceItemCreate,
    InvoiceItemUpdate
)


ZERO = Decimal("0.00")


def calculate_total_price(quantity: int, unit_price: Decimal):
    return Decimal(quantity) * unit_price


def sync_invoice_totals(db: Session, invoice: Invoice):
    subtotal = (
        db.query(
            func.coalesce(
                func.sum(InvoiceItem.total_price),
                ZERO
            )
        )
        .filter(InvoiceItem.invoice_id == invoice.id)
        .scalar()
    )

    invoice.subtotal = Decimal(subtotal)
    calculate_invoice(invoice)


def create_invoice_item(
    db: Session,
    item_data: InvoiceItemCreate
):
    invoice = (
        db.query(Invoice)
        .filter(Invoice.id == item_data.invoice_id)
        .first()
    )

    if not invoice:
        return None

    data = item_data.model_dump()

    total_price = calculate_total_price(
        data["quantity"],
        data["unit_price"]
    )

    item = InvoiceItem(
        **data,
        total_price=total_price
    )

    try:
        db.add(item)
        db.flush()

        sync_invoice_totals(db, invoice)

        db.commit()
        db.refresh(item)

        return item

    except Exception:
        db.rollback()
        raise


def get_all_invoice_items(db: Session):
    return (
        db.query(InvoiceItem)
        .order_by(InvoiceItem.id.desc())
        .all()
    )


def get_invoice_items_by_invoice(
    db: Session,
    invoice_id: int
):
    return (
        db.query(InvoiceItem)
        .filter(InvoiceItem.invoice_id == invoice_id)
        .all()
    )


def get_invoice_item_by_id(
    db: Session,
    item_id: int
):
    return (
        db.query(InvoiceItem)
        .filter(InvoiceItem.id == item_id)
        .first()
    )


def update_invoice_item(
    db: Session,
    item_id: int,
    item_data: InvoiceItemUpdate
):
    item = get_invoice_item_by_id(db, item_id)

    if not item:
        return None

    invoice = (
        db.query(Invoice)
        .filter(Invoice.id == item.invoice_id)
        .first()
    )

    if not invoice:
        return None

    update_data = item_data.model_dump(exclude_unset=True)

    try:
        for field, value in update_data.items():
            if value is not None:
                setattr(item, field, value)

        item.total_price = calculate_total_price(
            item.quantity,
            item.unit_price
        )

        # Flush updated item before calculating invoice subtotal
        db.flush()

        sync_invoice_totals(db, invoice)

        db.commit()
        db.refresh(item)

        return item

    except Exception:
        db.rollback()
        raise


def delete_invoice_item(
    db: Session,
    item_id: int
):
    item = get_invoice_item_by_id(db, item_id)

    if not item:
        return None

    invoice = (
        db.query(Invoice)
        .filter(Invoice.id == item.invoice_id)
        .first()
    )

    if not invoice:
        return None

    try:
        db.delete(item)
        db.flush()

        sync_invoice_totals(db, invoice)

        db.commit()

        return item

    except Exception:
        db.rollback()
        raise
