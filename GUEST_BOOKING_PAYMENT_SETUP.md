# Guest, Booking & Payment Module – Integration Guide

## What is included

This module is integrated into the supplied Resort Management System project and reuses its existing:
- `app.database.connection.Base`, `engine`, `SessionLocal`, and `get_db`
- `users`, `rooms`, `room_types`, `roles`, `permissions`, `user_roles`, and staff models
- JWT access-token authentication from `app.core.dependencies`
- Existing Alembic migration chain (no separate migration history)

It adds the nine Developer 2 tables:
`guests`, `bookings`, `booking_guests`, `booking_status_history`,
`booking_cancellations`, `discounts`, `booking_discounts`, `payments`, `refunds`.

## Important security note

The source archive contained a real `.env` file. It has intentionally **not** been copied into this deliverable.
Create your own `.env` in the project root using the keys below and your own local database credentials. Never commit `.env` to Git.
If the original `.env` contained a real password or JWT secret and was shared outside your trusted team, rotate those values.

Required `.env` keys (use values from your own environment):
```dotenv
APP_NAME=Resort Management System API
DATABASE_HOST=127.0.0.1
DATABASE_PORT=3306
DATABASE_USER=your_mysql_user
DATABASE_PASSWORD=your_mysql_password
DATABASE_NAME=resort_management
SECRET_KEY=replace_with_a_long_random_secret
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_DAYS=7
```

## Setup

Run these commands from the folder containing `alembic.ini`:

```bash
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

pip install -r requirements.txt
```

Create the MySQL database if it does not already exist:

```sql
CREATE DATABASE resort_management CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

Then apply the existing shared migration chain:

```bash
alembic upgrade head
```

Start the API:

```bash
uvicorn app.main:app --reload
```

Open Swagger at `http://127.0.0.1:8000/docs`; health check at `http://127.0.0.1:8000/health`.

**Migration safety:** if your database already contains tables but does not have the matching `alembic_version` state, do not run `alembic upgrade head` blindly. First compare the live schema and migration history with the team lead. The new revision is `b7c2d9e4f610`, based on `9e19f30a55d5`.

## Authentication and authorization

All module endpoints require the existing JWT Bearer access token. The module's staff dependency permits:
- superusers;
- users linked to an existing `staff` record;
- users assigned one of these existing role names: `admin`, `manager`, `receptionist`, `front desk`, `front_desk`, `accountant`, `staff`.

If the team's actual role names differ, update `ALLOWED_ROLE_NAMES` in `app/core/resort_access.py` to match the seeded roles. This deliberately reuses the existing role assignments and does not create new role tables.

## API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/guests/` | Create guest |
| GET | `/guests/` | List guests |
| GET | `/guests/{guest_id}` | Get guest |
| PUT | `/guests/{guest_id}` | Update guest |
| DELETE | `/guests/{guest_id}` | Delete guest when no booking depends on them |
| POST | `/bookings/` | Create booking; optional discount code and additional guest IDs |
| GET | `/bookings/` | List bookings |
| GET | `/bookings/{booking_id}` | Get booking |
| PUT | `/bookings/{booking_id}` | Update booking dates/occupancy/requests |
| PATCH | `/bookings/{booking_id}/status` | Change status and write history |
| POST | `/bookings/availability` | Check room availability |
| GET | `/bookings/{booking_id}/history` | Booking status history |
| POST | `/bookings/{booking_id}/cancel` | Cancel booking and calculate charges/refund |
| GET | `/bookings/cancellations` | List cancellations |
| POST | `/booking-guests/` | Add an additional guest |
| GET | `/booking-guests/{booking_id}` | List guests linked to booking |
| DELETE | `/booking-guests/{link_id}` | Remove an additional guest link |
| POST | `/discounts/` | Create discount |
| GET | `/discounts/` | List discounts |
| GET | `/discounts/{discount_id}` | Get discount |
| PUT | `/discounts/{discount_id}` | Update discount |
| DELETE | `/discounts/{discount_id}` | Delete unused discount |
| POST | `/payments/` | Record manual payment |
| GET | `/payments/` | List payments (optional `booking_id`) |
| GET | `/payments/{payment_id}` | Get payment |
| PATCH | `/payments/{payment_id}/status` | Complete or fail a pending payment |
| GET | `/payments/booking/{booking_id}/balance` | Outstanding balance |
| POST | `/refunds/` | Record refund (pending by default) |
| GET | `/refunds/` | List refunds (optional `booking_id`) |
| PATCH | `/refunds/{refund_id}/status` | Complete or fail a pending refund |

## Business rules implemented

- Check-out date must be later than check-in; nights are calculated from the date difference.
- Booking price defaults to the existing `room_types.base_price`, unless `price_per_night` is supplied.
- Guest count cannot exceed the existing room type capacity.
- Overlapping bookings are rejected using:
  `existing.check_in_date < requested.check_out_date AND existing.check_out_date > requested.check_in_date`.
- Cancelled, rejected, expired, and checked-out bookings do not block future availability.
- Room row and discount row are locked with `SELECT ... FOR UPDATE` during booking creation to reduce concurrent double-booking/discount-limit races on MySQL InnoDB.
- Booking totals use `Decimal`: subtotal - discount + tax.
- Discount supports `PERCENTAGE` and `FIXED`, date range, minimum amount, usage limit, and maximum discount cap.
- Payments are manual only: `CASH`, `CARD`, `UPI`, `BANK_TRANSFER`. No payment gateway is integrated.
- Pending payment records reserve their amount so multiple pending records cannot collectively exceed the outstanding balance; pending records can be marked completed or failed.
- Completed payments cannot exceed outstanding balance.
- Refunds must match the payment's booking and cannot exceed the payment's remaining refundable amount. Pending refunds reserve their amount to avoid duplicate over-refunds.
- Guest deletion is blocked if booking records reference that guest.
- Cancellation records the reason, charge, and refundable balance. Actual refund processing is separately recorded through `/refunds/`.

## Assumptions that need team confirmation

1. Tax is supplied as a fixed `tax_amount` in booking creation because the requirement does not define a tax percentage or tax slab.
2. Cancellation charge is supplied by the authorized staff member because no cancellation policy/rate table was specified.
3. Booking statuses treated as room-blocking are `PENDING`, `CONFIRMED`, and `CHECKED_IN`. `CANCELLED`, `REJECTED`, `EXPIRED`, and `CHECKED_OUT` do not block dates.
4. The project ZIP supplied contains the existing 14-table base project. The ER diagram shows 28 tables overall, but the five Resort Operations tables (checkins, checkouts, housekeeping_tasks, invoices, invoice_items) are outside this Developer 2 nine-table module and were not added here.

## Verification performed for this deliverable

- Python source and Alembic migration files compile successfully.
- FastAPI application imports with dependency placeholders in the isolated build environment; OpenAPI schema exposes the module routes.
- SQLAlchemy metadata creates all 23 tables (14 supplied + 9 new) in an in-memory SQLite validation database.
- A smoke flow created a guest and booking, detected an overlapping booking, recorded a payment, calculated outstanding balance, and recorded a partial refund.
- A real MySQL server was not available in the build environment, so MySQL migration execution and live HTTP requests against the team's database still need to be run in your local environment.
