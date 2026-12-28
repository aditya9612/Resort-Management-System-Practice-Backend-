
from sqlalchemy.orm import Session

from app.models.discount import Discount
from app.models.booking_discount import BookingDiscount
from app.schemas.discount import DiscountCreate, DiscountUpdate


def validate_discount_data(data):
    start_date = data.get("start_date")
    end_date = data.get("end_date")
    discount_type = data.get("discount_type")
    discount_value = data.get("discount_value")
    max_discount_amount = data.get("max_discount_amount")
    min_booking_amount = data.get("min_booking_amount")
    usage_limit = data.get("usage_limit")

    if start_date is not None and end_date is not None:
        if start_date > end_date:
            raise ValueError("End date cannot be before start date.")

    if discount_type not in ["PERCENTAGE", "FIXED"]:
        raise ValueError("Discount type must be PERCENTAGE or FIXED.")

    if discount_value is not None and discount_value <= 0:
        raise ValueError("Discount value must be greater than zero.")

    if discount_type == "PERCENTAGE" and discount_value is not None:
        if discount_value > 100:
            raise ValueError("Percentage discount cannot exceed 100.")

    if max_discount_amount is not None:
        if max_discount_amount <= 0:
            raise ValueError("Maximum discount amount must be positive.")

    if min_booking_amount is not None and min_booking_amount < 0:
        raise ValueError("Minimum booking amount cannot be negative.")

    if usage_limit is not None and usage_limit <= 0:
        raise ValueError("Usage limit must be greater than zero.")


def create_discount(db: Session, discount: DiscountCreate):
    data = discount.model_dump()

    data["discount_code"] = data["discount_code"].strip().upper()

    existing = get_discount_by_code(db, data["discount_code"])

    if existing:
        raise ValueError("Discount code already exists.")

    validate_discount_data(data)

    db_discount = Discount(**data)

    try:
        db.add(db_discount)
        db.commit()
        db.refresh(db_discount)
        return db_discount

    except Exception:
        db.rollback()
        raise


def get_discount(db: Session, discount_id: int):
    return (
        db.query(Discount)
        .filter(Discount.id == discount_id)
        .first()
    )


def get_discount_by_code(db: Session, discount_code: str):
    return (
        db.query(Discount)
        .filter(
            Discount.discount_code == discount_code.strip().upper()
        )
        .first()
    )


def get_all_discounts(db: Session, skip: int = 0, limit: int = 100):
    return (
        db.query(Discount)
        .order_by(Discount.id.desc())
        .offset(skip)
        .limit(limit)
        .all()
    )


def update_discount(
    db: Session,
    discount_id: int,
    discount: DiscountUpdate,
):
    try:
        db_discount = (
            db.query(Discount)
            .filter(Discount.id == discount_id)
            .with_for_update()
            .first()
        )

        if db_discount is None:
            return None

        update_data = discount.model_dump(exclude_unset=True)

        if "discount_code" in update_data:
            if update_data["discount_code"] is not None:
                update_data["discount_code"] = (
                    update_data["discount_code"].strip().upper()
                )

                existing = get_discount_by_code(
                    db, update_data["discount_code"]
                )

                if existing and existing.id != discount_id:
                    raise ValueError("Discount code already exists.")

        effective_data = {
            "start_date": update_data.get(
                "start_date", db_discount.start_date
            ),
            "end_date": update_data.get(
                "end_date", db_discount.end_date
            ),
            "discount_type": update_data.get(
                "discount_type", db_discount.discount_type
            ),
            "discount_value": update_data.get(
                "discount_value", db_discount.discount_value
            ),
            "max_discount_amount": update_data.get(
                "max_discount_amount", db_discount.max_discount_amount
            ),
            "min_booking_amount": update_data.get(
                "min_booking_amount", db_discount.min_booking_amount
            ),
            "usage_limit": update_data.get(
                "usage_limit", db_discount.usage_limit
            ),
        }

        validate_discount_data(effective_data)

        for key, value in update_data.items():
            setattr(db_discount, key, value)

        db.commit()
        db.refresh(db_discount)

        return db_discount

    except Exception:
        db.rollback()
        raise


def delete_discount(db: Session, discount_id: int):
    try:
        db_discount = (
            db.query(Discount)
            .filter(Discount.id == discount_id)
            .with_for_update()
            .first()
        )

        if db_discount is None:
            return None

        existing_usage = db.query(BookingDiscount).filter(
            BookingDiscount.discount_id == discount_id
        ).first()

        if existing_usage:
            raise ValueError(
                "Cannot delete discount because it is already used in bookings."
            )

        db.delete(db_discount)
        db.commit()

        return db_discount

    except Exception:
        db.rollback()
        raise
