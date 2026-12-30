
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.schemas.invoice import (
    InvoiceCreate,
    InvoiceUpdate,
    InvoiceResponse
)
from app.crud.invoice import (
    create_invoice,
    get_all_invoices,
    get_invoice_by_id,
    update_invoice,
    delete_invoice
)


router = APIRouter(
    prefix="/invoices",
    tags=["Invoices"]
)


@router.post("/", response_model=InvoiceResponse,
             status_code=status.HTTP_201_CREATED)
def create_invoice_api(
    invoice_data: InvoiceCreate,
    generated_by: int,
    db: Session = Depends(get_db)
):
    try:
        return create_invoice(db, invoice_data, generated_by)
    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )


@router.get("/", response_model=list[InvoiceResponse])
def get_invoices_api(
    db: Session = Depends(get_db)
):
    return get_all_invoices(db)


@router.get("/{invoice_id}", response_model=InvoiceResponse)
def get_invoice_api(
    invoice_id: int,
    db: Session = Depends(get_db)
):
    invoice = get_invoice_by_id(db, invoice_id)

    if not invoice:
        raise HTTPException(
            status_code=404,
            detail="Invoice not found"
        )

    return invoice


@router.put("/{invoice_id}", response_model=InvoiceResponse)
def update_invoice_api(
    invoice_id: int,
    invoice_data: InvoiceUpdate,
    db: Session = Depends(get_db)
):
    try:
        invoice = update_invoice(db, invoice_id, invoice_data)
    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    if not invoice:
        raise HTTPException(
            status_code=404,
            detail="Invoice not found"
        )

    return invoice


@router.delete("/{invoice_id}")
def delete_invoice_api(
    invoice_id: int,
    db: Session = Depends(get_db)
):
    invoice = delete_invoice(db, invoice_id)

    if not invoice:
        raise HTTPException(
            status_code=404,
            detail="Invoice not found"
        )

    return {
        "message": "Invoice deleted successfully"
    }
