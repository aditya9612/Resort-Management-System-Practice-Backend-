
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.invoice import (
    InvoiceCreate,
    InvoiceUpdate,
    InvoiceResponse
)
from app.crud.invoice import (
    create_invoice,
    get_invoices,
    get_invoice,
    update_invoice,
    delete_invoice
)


router = APIRouter(
    prefix="/invoices",
    tags=["Invoices"]
)


@router.post(
    "/",
    response_model=InvoiceResponse,
    status_code=status.HTTP_201_CREATED
)
def create_invoice_api(
    invoice_data: InvoiceCreate,
    db: Session = Depends(get_db)
):
    return create_invoice(db, invoice_data)


@router.get(
    "/",
    response_model=list[InvoiceResponse]
)
def get_invoices_api(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    return get_invoices(db, skip, limit)


@router.get(
    "/{invoice_id}",
    response_model=InvoiceResponse
)
def get_invoice_api(
    invoice_id: int,
    db: Session = Depends(get_db)
):
    return get_invoice(db, invoice_id)


@router.put(
    "/{invoice_id}",
    response_model=InvoiceResponse
)
def update_invoice_api(
    invoice_id: int,
    invoice_data: InvoiceUpdate,
    db: Session = Depends(get_db)
):
    return update_invoice(db, invoice_id, invoice_data)


@router.delete("/{invoice_id}")
def delete_invoice_api(
    invoice_id: int,
    db: Session = Depends(get_db)
):
    return delete_invoice(db, invoice_id)

