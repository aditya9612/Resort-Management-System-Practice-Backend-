from app.database import connection
from app.models.user import User
from app.core.security import get_password_hash


def create_staff_login(client):
    with connection.SessionLocal() as db:
        staff = User(
            full_name="Guest API Staff",
            email="guest.staff@audit.example",
            username="guest_staff",
            hashed_password=get_password_hash("AuditPass123"),
            is_active=True,
            is_superuser=True,
        )
        db.add(staff)
        db.commit()

    response = client.post(
        "/auth/login",
        json={"email": "guest.staff@audit.example", "password": "AuditPass123"},
    )
    assert response.status_code == 200, response.text
    return {"Authorization": f"Bearer {response.json()['access_token']}"}


def guest_payload(email="guest.one@audit.example", phone="9876543210"):
    return {
        "first_name": "Yukta",
        "last_name": "Patil",
        "email": email,
        "phone": phone,
        "gender": "MALE",
        "date_of_birth": "2000-01-01",
        "address": "123 Main Road",
        "city": "Mumbai",
        "state": "Maharashtra",
        "country": "India",
        "id_proof_type": "AADHAAR",
        "id_proof_number": "123456789012",
    }


def test_guest_create_list_get_update_delete(client):
    headers = create_staff_login(client)

    created = client.post("/guests/", json=guest_payload(), headers=headers)
    assert created.status_code == 201, created.text
    guest = created.json()
    guest_id = guest["id"]
    assert guest["email"] == "guest.one@audit.example"
    assert guest["phone"] == "9876543210"

    listed = client.get("/guests/?skip=0&limit=100", headers=headers)
    assert listed.status_code == 200, listed.text
    assert any(item["id"] == guest_id for item in listed.json())

    fetched = client.get(f"/guests/{guest_id}", headers=headers)
    assert fetched.status_code == 200, fetched.text

    updated = client.put(
        f"/guests/{guest_id}",
        json={
            "first_name": "Updated",
            "city": "Pune",
            "email": "guest.updated@audit.example",
        },
        headers=headers,
    )
    assert updated.status_code == 200, updated.text
    assert updated.json()["first_name"] == "Updated"
    assert updated.json()["city"] == "Pune"
    assert updated.json()["email"] == "guest.updated@audit.example"

    deleted = client.delete(f"/guests/{guest_id}", headers=headers)
    assert deleted.status_code == 204, deleted.text

    missing = client.get(f"/guests/{guest_id}", headers=headers)
    assert missing.status_code == 404


def test_guest_duplicate_missing_and_invalid_inputs(client):
    headers = create_staff_login(client)

    created = client.post("/guests/", json=guest_payload(), headers=headers)
    assert created.status_code == 201, created.text

    duplicate_email = client.post(
        "/guests/",
        json=guest_payload(email="GUEST.ONE@AUDIT.EXAMPLE", phone="9876543211"),
        headers=headers,
    )
    assert duplicate_email.status_code == 409, duplicate_email.text
    assert "Email" in duplicate_email.json()["detail"]

    duplicate_phone = client.post(
        "/guests/",
        json=guest_payload(email="guest.two@audit.example", phone="9876543210"),
        headers=headers,
    )
    assert duplicate_phone.status_code == 409, duplicate_phone.text
    assert "Phone" in duplicate_phone.json()["detail"]

    missing = client.get("/guests/999999", headers=headers)
    assert missing.status_code == 404

    invalid = client.post(
        "/guests/",
        json={
            "first_name": "",
            "last_name": "",
            "email": "not-an-email",
            "phone": "1",
        },
        headers=headers,
    )
    assert invalid.status_code == 422

    missing_auth = client.post("/guests/", json=guest_payload(email="guest.three@audit.example", phone="9876543212"))
    assert missing_auth.status_code == 401
