# Shared authentication and authorization models
from app.models.user import User
from app.models.role import Role
from app.models.permission import Permission
from app.models.user_role import UserRole
from app.models.role_permission import RolePermission
from app.models.refresh_token import RefreshToken

# Shared room management models
from app.models.room_type import RoomType
from app.models.room import Room
from app.models.room_amenity import RoomAmenity
from app.models.room_image import RoomImage

# Shared staff management models
from app.models.department import Department
from app.models.staff import Staff
from app.models.staff_attendance import StaffAttendance

# Guest management
from app.models.guest import Guest

# Booking management
from app.models.booking import Booking
from app.models.booking_guest import BookingGuest
from app.models.booking_status_history import BookingStatusHistory
from app.models.booking_cancellation import BookingCancellation

# Discount management
from app.models.discount import Discount
from app.models.booking_discount import BookingDiscount

# Payment and refund management
from app.models.payment import Payment
from app.models.refund import Refund


__all__ = [
    "User",
    "Role",
    "Permission",
    "UserRole",
    "RolePermission",
    "RefreshToken",
    "RoomType",
    "Room",
    "RoomAmenity",
    "RoomImage",
    "Department",
    "Staff",
    "StaffAttendance",
    "Guest",
    "Booking",
    "BookingGuest",
    "BookingStatusHistory",
    "BookingCancellation",
    "Discount",
    "BookingDiscount",
    "Payment",
    "Refund",
]