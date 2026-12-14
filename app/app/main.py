from fastapi import FastAPI
from app.routers import auth, room_type, staff, room,amenity,admin,room_image,room_search


app = FastAPI(
    title="Hotel Management System"
)

app.include_router(admin.router)
app.include_router(auth.router)
app.include_router(staff.router)
app.include_router(room_type.router)
app.include_router(amenity.router)
app.include_router(room.router)
app.include_router(room_image.router)
app.include_router(room_search.router)

@app.get("/")
def home():
    return {"message": "Hotel Management API is running"}