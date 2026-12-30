from datetime import date

from app.database import connection
from app.models.role import Role
from app.models.user import User
from app.core.security import get_password_hash


def seed_admin(db):
    admin = User(
        full_name="Audit Admin",
        email="admin@audit.example",
        username="auditadmin",
        hashed_password=get_password_hash("AuditPass123"),
        is_active=True,
        is_superuser=True,
    )
    db.add(admin)
    db.commit()
    db.refresh(admin)
    return admin


def login(client, email="admin@audit.example", password="AuditPass123"):
    response = client.post(
        "/auth/login",
        json={"email": email, "password": password},
    )
    assert response.status_code == 200, response.text
    return response.json()["access_token"]


def auth_headers(token):
    return {"Authorization": f"Bearer {token}"}


def test_root_health_and_openapi(client):
    assert client.get("/").status_code == 200
    assert client.get("/health").status_code == 200
    assert client.get("/openapi.json").status_code == 200


def test_every_registered_operation_never_returns_500_without_auth(client):
    schema = client.get("/openapi.json").json()
    for path, operations in schema["paths"].items():
        for method in ("get", "post", "put", "patch", "delete"):
            if method not in operations:
                continue
            operation = operations[method]
            if path in {"/openapi.json", "/docs", "/docs/oauth2-redirect", "/redoc"}:
                continue
            kwargs = {}
            if method in {"post", "put", "patch"}:
                kwargs["json"] = {}
            rendered_path = path
            for name in __import__("re").findall(r"\{([^{}]+)\}", path):
                rendered_path = rendered_path.replace("{" + name + "}", "999999")
            response = getattr(client, method)(rendered_path, **kwargs)
            assert response.status_code != 500, (
                f"{method.upper()} {rendered_path} returned 500: {response.text}"
            )


def test_auth_registration_login_refresh_logout_and_profile(client):
    register = client.post(
        "/auth/register",
        json={
            "full_name": "Test Staff",
            "email": "staff@audit.example",
            "username": "auditstaff",
            "password": "AuditPass123",
            "phone": "1234567890",
        },
    )
    assert register.status_code == 201, register.text

    duplicate = client.post(
        "/auth/register",
        json={
            "full_name": "Test Staff",
            "email": "staff@audit.example",
            "username": "auditstaff",
            "password": "AuditPass123",
        },
    )
    assert duplicate.status_code == 409

    login_response = client.post(
        "/auth/login",
        json={"email": "staff@audit.example", "password": "wrongpassword"},
    )
    assert login_response.status_code == 401

    login_response = client.post(
        "/auth/login",
        json={"email": "staff@audit.example", "password": "AuditPass123"},
    )
    assert login_response.status_code == 200, login_response.text
    tokens = login_response.json()

    me = client.get("/auth/me", headers=auth_headers(tokens["access_token"]))
    assert me.status_code == 200, me.text

    refresh = client.post("/auth/refresh", json={"refresh_token": tokens["refresh_token"]})
    assert refresh.status_code == 200, refresh.text
    new_tokens = refresh.json()

    logout = client.post(
        "/auth/logout",
        json={"refresh_token": new_tokens["refresh_token"]},
        headers=auth_headers(new_tokens["access_token"]),
    )
    assert logout.status_code == 204

    reused = client.post("/auth/refresh", json={"refresh_token": new_tokens["refresh_token"]})
    assert reused.status_code == 401


def test_admin_crud_and_relation_endpoints(client):
    with connection.SessionLocal() as db:
        seed_admin(db)

    token = login(client)
    headers = auth_headers(token)

    assert client.get("/").json()["status"] == "running"
    assert client.get("/health").status_code == 200

    role = client.post("/roles/", json={"name": "Manager", "description": "Audit role"}, headers=headers)
    assert role.status_code == 201, role.text
    role_id = role.json()["id"]
    assert client.get(f"/roles/{role_id}", headers=headers).status_code == 200
    assert client.put(f"/roles/{role_id}", json={"description": "Updated"}, headers=headers).status_code == 200

    permission = client.post("/permissions/", json={"name": "AUDIT", "description": "Audit permission"}, headers=headers)
    assert permission.status_code == 201, permission.text
    permission_id = permission.json()["id"]

    role_permission = client.post(
        "/role-permissions/",
        json={"role_id": role_id, "permission_id": permission_id},
        headers=headers,
    )
    assert role_permission.status_code == 201, role_permission.text
    assert client.get(f"/role-permissions/by-role/{role_id}", headers=headers).status_code == 200

    department = client.post("/departments/", json={"name": "Front Desk", "description": "Desk"}, headers=headers)
    assert department.status_code == 201, department.text
    department_id = department.json()["id"]

    staff = client.post(
        "/staff/",
        json={
            "full_name": "Audit Staff",
            "email": "auditstaff@audit.example",
            "phone": "1111111111",
            "designation": "Receptionist",
            "department_id": department_id,
            "joining_date": "2026-01-01",
            "salary": "25000.00",
            "address": "Audit",
            "is_active": True,
        },
        headers=headers,
    )
    assert staff.status_code == 201, staff.text
    staff_id = staff.json()["id"]

    attendance = client.post(
        "/staff-attendance/",
        json={
            "staff_id": staff_id,
            "attendance_date": "2026-12-29",
            "check_in": "09:00:00",
            "check_out": "17:00:00",
            "status": "PRESENT",
            "remarks": "Audit",
        },
        headers=headers,
    )
    assert attendance.status_code == 201, attendance.text
    attendance_id = attendance.json()["id"]
    assert client.put(
        f"/staff-attendance/{attendance_id}",
        json={"status": "HALF_DAY"},
        headers=headers,
    ).status_code == 200

    room_type = client.post(
        "/room-types/",
        json={"name": "Deluxe", "description": "Deluxe room", "capacity": 4, "base_price": "5000.00", "is_active": True},
        headers=headers,
    )
    assert room_type.status_code == 201, room_type.text
    room_type_id = room_type.json()["id"]

    room = client.post(
        "/rooms/",
        json={"room_number": "101", "room_type_id": room_type_id, "floor": 1, "description": "Audit room", "status": "AVAILABLE"},
        headers=headers,
    )
    assert room.status_code == 201, room.text
    room_id = room.json()["id"]

    amenity = client.post("/amenities/", json={"name": "WiFi", "description": "Internet", "is_active": True}, headers=headers)
    assert amenity.status_code == 201, amenity.text
    amenity_id = amenity.json()["id"]

    room_amenity = client.post(
        "/room-amenities/",
        json={"room_id": room_id, "amenity_id": amenity_id},
        headers=headers,
    )
    assert room_amenity.status_code == 201, room_amenity.text

    room_image = client.post(
        "/room-images/",
        json={"room_id": room_id, "image_url": "https://audit.test/room.jpg", "caption": "Room", "is_primary": True},
        headers=headers,
    )
    assert room_image.status_code == 201, room_image.text

    guest = client.post(
        "/guests/",
        json={
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@audit.example",
            "phone": "9999999999",
            "gender": "MALE",
            "date_of_birth": "1990-01-01",
            "address": "Audit",
            "city": "Audit City",
            "state": "Audit State",
            "country": "Audit Country",
            "id_proof_type": "PASSPORT",
            "id_proof_number": "A123456",
        },
        headers=headers,
    )
    assert guest.status_code == 201, guest.text
    guest_id = guest.json()["id"]

    duplicate_guest = client.post(
        "/guests/",
        json={
            "first_name": "John",
            "last_name": "Duplicate",
            "email": "john@audit.example",
            "phone": "9999999999",
        },
        headers=headers,
    )
    assert duplicate_guest.status_code == 409, duplicate_guest.text

    assert client.get("/guests/999999", headers=headers).status_code == 404
    assert client.put(
        "/guests/999999",
        json={"first_name": "Missing"},
        headers=headers,
    ).status_code == 404

    discount = client.post(
        "/discounts/",
        json={
            "discount_name": "Audit Discount",
            "discount_code": "AUDIT10",
            "discount_type": "PERCENTAGE",
            "discount_value": "10",
            "min_booking_amount": "0",
            "start_date": "2026-01-01",
            "end_date": "2027-12-31",
            "is_active": True,
        },
        headers=headers,
    )
    assert discount.status_code == 201, discount.text
    discount_id = discount.json()["id"]
    assert client.get(f"/discounts/{discount_id}", headers=headers).status_code == 200

    availability = client.post(
        "/bookings/availability",
        json={"room_id": room_id, "check_in_date": "2027-01-10", "check_out_date": "2027-01-12"},
        headers=headers,
    )
    assert availability.status_code == 200, availability.text

    booking = client.post(
        "/bookings/",
        json={
            "guest_id": guest_id,
            "room_id": room_id,
            "check_in_date": "2027-01-10",
            "check_out_date": "2027-01-12",
            "adults": 2,
            "children": 0,
            "special_requests": "Late check-in",
            "tax_amount": "100.00",
        },
        headers=headers,
    )
    assert booking.status_code == 201, booking.text
    booking_id = booking.json()["id"]

    assert client.get(f"/bookings/{booking_id}/history", headers=headers).status_code == 200
    assert client.put(
        f"/bookings/{booking_id}",
        json={"special_requests": "Updated", "adults": 1},
        headers=headers,
    ).status_code == 200
    assert client.patch(
        f"/bookings/{booking_id}/status",
        json={"new_status": "CONFIRMED", "remarks": "Confirmed"},
        headers=headers,
    ).status_code == 200

    payment = client.post(
        "/payments/",
        json={"booking_id": booking_id, "amount": "1000.00", "payment_method": "CARD", "payment_status": "PENDING", "notes": "Audit"},
        headers=headers,
    )
    assert payment.status_code == 201, payment.text
    payment_id = payment.json()["id"]
    assert client.get(f"/payments/booking/{booking_id}/balance", headers=headers).status_code == 200
    assert client.patch(
        f"/payments/{payment_id}/status",
        json={"payment_status": "COMPLETED"},
        headers=headers,
    ).status_code == 200

    refund = client.post(
        "/refunds/",
        json={
            "payment_id": payment_id,
            "booking_id": booking_id,
            "amount": "100.00",
            "refund_reason": "Audit refund",
            "refund_method": "CARD",
            "refund_status": "PENDING",
        },
        headers=headers,
    )
    assert refund.status_code == 201, refund.text
    refund_id = refund.json()["id"]
    assert client.patch(
        f"/refunds/{refund_id}/status",
        json={"refund_status": "COMPLETED"},
        headers=headers,
    ).status_code == 200

    cancellation = client.post(
        f"/bookings/{booking_id}/cancel",
        json={"cancellation_reason": "Audit cancellation", "cancellation_charge": "100.00"},
        headers=headers,
    )
    assert cancellation.status_code == 201, cancellation.text
    assert client.get("/bookings/cancellations", headers=headers).status_code == 200
