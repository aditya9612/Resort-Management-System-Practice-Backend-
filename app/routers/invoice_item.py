
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.connection import get_db

from app.schemas.invoice_item import (
    InvoiceItemCreate,
    InvoiceItemUpdate,
    InvoiceItemResponse
)

from app.crud.invoice_item import (
    create_invoice_item,
    get_all_invoice_items,
    get_invoice_items_by_invoice,
    get_invoice_item_by_id,
    update_invoice_item,
    delete_invoice_item
)


router = APIRouter(
    prefix="/invoice-items",
    tags=["Invoice Items"]
)


@router.post(
    "/",
    response_model=InvoiceItemResponse,
    status_code=status.HTTP_201_CREATED
)
def create_invoice_item_api(
    item_data: InvoiceItemCreate,
    db: Session = Depends(get_db)
):
    return create_invoice_item(db, item_data)


@router.get(
    "/",
    response_model=list[InvoiceItemResponse]
)
def get_invoice_items_api(
    db: Session = Depends(get_db)
):
    return get_all_invoice_items(db)


@router.get(
    "/invoice/{invoice_id}",
    response_model=list[InvoiceItemResponse]
)
def get_items_by_invoice_api(
    invoice_id: int,
    db: Session = Depends(get_db)
):
    return get_invoice_items_by_invoice(db, invoice_id)


@router.get(
    "/{item_id}",
    response_model=InvoiceItemResponse
)
def get_invoice_item_api(
    item_id: int,
    db: Session = Depends(get_db)
):
    item = get_invoice_item_by_id(db, item_id)

    if not item:
        raise HTTPException(
            status_code=404,
            detail="Invoice item not found"
        )

    return item


@router.put(
    "/{item_id}",
    response_model=InvoiceItemResponse
)
def update_invoice_item_api(
    item_id: int,
    item_data: InvoiceItemUpdate,
    db: Session = Depends(get_db)
):
    item = update_invoice_item(
        db,
        item_id,
        item_data
    )

    if not item:
        raise HTTPException(
            status_code=404,
            detail="Invoice item not found"
        )

    return item


@router.delete("/{item_id}")
def delete_invoice_item_api(
    item_id: int,
    db: Session = Depends(get_db)
):
    item = delete_invoice_item(db, item_id)

    if not item:
        raise HTTPException(
            status_code=404,
            detail="Invoice item not found"
        )

    return {
        "message": "Invoice item deleted successfully"
    }
