from fastapi import FastAPI
from app.core.database import Base, engine
from app.routers import guests, rooms, bookings, payments, pricing

# Starter convenience: creates tables on startup.
# For production, use Alembic migrations instead.
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Booking & Payment API",
    description="Starter backend using FastAPI, MySQL, SQLAlchemy and Pydantic.",
    version="1.0.0",
)

app.include_router(guests.router)
app.include_router(rooms.router)
app.include_router(bookings.router)
app.include_router(pricing.router)
app.include_router(payments.router)

@app.get("/", tags=["Health"])
def health_check():
    return {"message": "Booking & Payment API is running"}
