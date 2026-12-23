# Booking & Payment API Starter (FastAPI + MySQL)

A beginner-friendly starter project for guest, room, availability, booking, pricing and demo payment APIs.

## 1. Requirements
- Python 3.10+
- MySQL Server 8+
- VS Code (optional)

## 2. Create database
Open MySQL and run:

```sql
CREATE DATABASE booking_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

## 3. Create virtual environment

Windows:

```powershell
py -m venv .venv
.venv\Scripts\activate
```

macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

## 4. Install packages

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 5. Configure database

Copy `.env.example` to `.env` and update your MySQL username/password:

```env
DATABASE_URL=mysql+pymysql://root:YOUR_MYSQL_PASSWORD@localhost:3306/booking_db
```

If your MySQL user has no password, use an empty password in the URL:
`mysql+pymysql://root:@localhost:3306/booking_db`

Do not commit `.env` or share database passwords.

## 6. Run server

From the project root:

```bash
uvicorn app.main:app --reload --port 8000
```

Open:
- Swagger: http://127.0.0.1:8000/docs
- Health check: http://127.0.0.1:8000/

Tables are created automatically on application startup for this learning starter. For a real team/production project, replace `create_all` with Alembic migrations and coordinate schema changes.

## 7. Suggested Swagger test order

### A. Create a room
`POST /api/v1/rooms`

```json
{
  "room_number": "101",
  "room_type": "Deluxe",
  "capacity": 2,
  "price_per_night": 2500
}
```

### B. Create a guest
`POST /api/v1/guests`

```json
{
  "full_name": "Rahul Patil",
  "email": "rahul@example.com",
  "phone": "9876543210"
}
```

### C. Check availability
`GET /api/v1/rooms/availability?check_in=2027-01-10&check_out=2027-01-12&guests=2`

### D. Create booking
`POST /api/v1/bookings`

```json
{
  "guest_id": 1,
  "room_id": 1,
  "check_in": "2027-01-10",
  "check_out": "2027-01-12",
  "number_of_guests": 2
}
```

Booking is created with `PENDING_PAYMENT` status.

### E. Calculate price
`GET /api/v1/pricing/calculate?room_id=1&check_in=2027-01-10&check_out=2027-01-12&discount_percent=10`

### F. Create a demo payment record
`POST /api/v1/payments`

```json
{
  "booking_id": 1,
  "method": "UPI",
  "transaction_reference": "DEMO-REF-001"
}
```

This creates a `PENDING` record only. It does not process real money, verify a payment, or confirm the booking.

### G. Cancel booking
`PATCH /api/v1/bookings/1/cancel`

## 8. API summary

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/v1/guests` | Create guest |
| GET | `/api/v1/guests` | List guests |
| GET | `/api/v1/guests/{guest_id}` | Get guest |
| PUT | `/api/v1/guests/{guest_id}` | Update guest |
| DELETE | `/api/v1/guests/{guest_id}` | Delete guest (blocked if bookings exist) |
| POST | `/api/v1/rooms` | Create room |
| GET | `/api/v1/rooms` | List rooms |
| GET | `/api/v1/rooms/availability` | Check availability |
| POST | `/api/v1/bookings` | Create booking |
| GET | `/api/v1/bookings` | List bookings |
| GET | `/api/v1/bookings/{booking_id}` | Get booking |
| PATCH | `/api/v1/bookings/{booking_id}/cancel` | Cancel booking |
| GET | `/api/v1/pricing/calculate` | Calculate basic price/discount |
| POST | `/api/v1/payments` | Create demo payment record |
| GET | `/api/v1/payments` | List payment records |
| GET | `/api/v1/payments/{payment_id}` | Get payment |

## Important limitations before real deployment

This is a learning/starter scaffold, not a production-ready hotel booking/payment system.

- No authentication or role-based authorization is included.
- Payment endpoints are DEMO records only; no Razorpay/Stripe integration.
- No real refund processing or booking confirmation notifications yet.
- Seasonal pricing rules and cancellation/refund policies need business requirements.
- Availability checks need stronger transaction/locking or inventory reservation logic to prevent race-condition double bookings under concurrent traffic.
- Add Alembic migrations, automated tests, logging, secrets management, rate limiting and audit trails before production.
- Validate applicable privacy rules before storing guest identity documents.
