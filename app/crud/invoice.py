
from decimal import Decimal

from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.models.invoice import Invoice
from app.models.checkout import CheckOut
from app.schemas.invoice import InvoiceCreate, InvoiceUpdate


# Create Invoice
def create_invoice(db: Session, invoice_data: InvoiceCreate):

    existing_invoice = db.query(Invoice).filter(
        Invoice.invoice_number == invoice_data.invoice_number
    ).first()

    if existing_invoice:
        raise HTTPException(
            status_code=400,
            detail="Invoice number already exists"
        )

    checkout = db.query(CheckOut).filter(
        CheckOut.id == invoice_data.checkout_id
    ).first()

    if not checkout:
        raise HTTPException(
            status_code=404,
            detail="Checkout not found"
        )

    existing_checkout_invoice = db.query(Invoice).filter(
        Invoice.checkout_id == checkout.id
    ).first()

    if existing_checkout_invoice:
        raise HTTPException(
            status_code=400,
            detail="Invoice already exists for this checkout"
        )

    subtotal = Decimal(str(checkout.final_amount))
    discount = invoice_data.discount
    tax_amount = invoice_data.tax_amount

    if discount > subtotal:
        raise HTTPException(
            status_code=400,
            detail="Discount cannot exceed subtotal"
        )

    total_amount = subtotal - discount + tax_amount

    new_invoice = Invoice(
        invoice_number=invoice_data.invoice_number,
        checkout_id=checkout.id,
        booking_id=checkout.booking_id,
        guest_id=checkout.guest_id,
        issue_date=invoice_data.issue_date,
        due_date=invoice_data.due_date,
        subtotal=subtotal,
        discount=discount,
        tax_amount=tax_amount,
        total_amount=total_amount,
        payment_status=invoice_data.payment_status,
        payment_method=invoice_data.payment_method,
        notes=invoice_data.notes
    )

    db.add(new_invoice)
    db.commit()
    db.refresh(new_invoice)

    return new_invoice


# Get All Invoices
def get_invoices(db: Session, skip: int = 0, limit: int = 100):

    return db.query(Invoice).offset(skip).limit(limit).all()


# Get Invoice By ID
def get_invoice(db: Session, invoice_id: int):

    invoice = db.query(Invoice).filter(
        Invoice.id == invoice_id
    ).first()

    if not invoice:
        raise HTTPException(
            status_code=404,
            detail="Invoice not found"
        )

    return invoice


# Update Invoice
def update_invoice(
    db: Session,
    invoice_id: int,
    invoice_data: InvoiceUpdate
):

    invoice = get_invoice(db, invoice_id)

    update_data = invoice_data.model_dump(exclude_unset=True)

    discount = update_data.get(
        "discount",
        invoice.discount
    )

    tax_amount = update_data.get(
        "tax_amount",
        invoice.tax_amount
    )

    if discount > invoice.subtotal:
        raise HTTPException(
            status_code=400,
            detail="Discount cannot exceed subtotal"
        )

    invoice.discount = discount
    invoice.tax_amount = tax_amount

    invoice.total_amount = (
        invoice.subtotal - discount + tax_amount
    )

    for key, value in update_data.items():

        if key not in ["discount", "tax_amount"]:
            setattr(invoice, key, value)

    db.commit()
    db.refresh(invoice)

    return invoice


# Delete Invoice
def delete_invoice(db: Session, invoice_id: int):

    invoice = get_invoice(db, invoice_id)

    db.delete(invoice)
    db.commit()

    return {
        "message": "Invoice deleted successfully"
    }
