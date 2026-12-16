import subprocess, time, urllib.request, json, sys

proc = subprocess.Popen(
    [sys.executable, '-m', 'uvicorn', 'app.main:app', '--host', '127.0.0.1', '--port', '8000'],
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    cwd='c:\\Users\\yukta\\OneDrive\\Desktop\\booking_payment_fastapi_mysql\\booking_payment_fastapi_mysql'
)

time.sleep(4)

results = []

# Test health
try:
    resp = urllib.request.urlopen('http://127.0.0.1:8000/', timeout=5)
    results.append(f'HEALTH: {resp.read().decode()}')
except Exception as e:
    results.append(f'HEALTH ERROR: {e}')

# Test create room
try:
    req = urllib.request.Request('http://127.0.0.1:8000/api/v1/rooms', data=json.dumps({'room_number': '101', 'room_type': 'Deluxe', 'capacity': 2, 'price_per_night': 2500}).encode(), headers={'Content-Type': 'application/json'}, method='POST')
    resp = urllib.request.urlopen(req, timeout=5)
    room = json.loads(resp.read().decode())
    results.append(f'ROOM: {room}')
    room_id = room['id']
except Exception as e:
    results.append(f'ROOM ERROR: {e}')
    room_id = 1

# Test create guest
try:
    req = urllib.request.Request('http://127.0.0.1:8000/api/v1/guests', data=json.dumps({'full_name': 'Rahul Patil', 'email': 'rahul@example.com', 'phone': '9876543210'}).encode(), headers={'Content-Type': 'application/json'}, method='POST')
    resp = urllib.request.urlopen(req, timeout=5)
    guest = json.loads(resp.read().decode())
    results.append(f'GUEST: {guest}')
    guest_id = guest['id']
except Exception as e:
    results.append(f'GUEST ERROR: {e}')
    guest_id = 1

# Test create booking
try:
    req = urllib.request.Request('http://127.0.0.1:8000/api/v1/bookings', data=json.dumps({'guest_id': guest_id, 'room_id': room_id, 'check_in': '2027-01-10', 'check_out': '2027-01-12', 'number_of_guests': 2}).encode(), headers={'Content-Type': 'application/json'}, method='POST')
    resp = urllib.request.urlopen(req, timeout=5)
    booking = json.loads(resp.read().decode())
    results.append(f'BOOKING: {booking}')
    booking_id = booking['id']
except Exception as e:
    results.append(f'BOOKING ERROR: {e}')
    booking_id = 1

# Test create payment
try:
    req = urllib.request.Request('http://127.0.0.1:8000/api/v1/payments', data=json.dumps({'booking_id': booking_id, 'method': 'UPI', 'transaction_reference': 'DEMO-REF-001'}).encode(), headers={'Content-Type': 'application/json'}, method='POST')
    resp = urllib.request.urlopen(req, timeout=5)
    payment = json.loads(resp.read().decode())
    results.append(f'PAYMENT: {payment}')
except Exception as e:
    results.append(f'PAYMENT ERROR: {e}')

# Test list all
for endpoint in ['/api/v1/rooms', '/api/v1/guests', '/api/v1/bookings', '/api/v1/payments']:
    try:
        resp = urllib.request.urlopen('http://127.0.0.1:8000' + endpoint, timeout=5)
        data = json.loads(resp.read().decode())
        results.append(f'{endpoint}: OK ({len(data)} items)')
    except Exception as e:
        results.append(f'{endpoint} ERROR: {e}')

# Test pricing
try:
    resp = urllib.request.urlopen('http://127.0.0.1:8000/api/v1/pricing/calculate?room_id=1&check_in=2027-01-10&check_out=2027-01-12&discount_percent=10', timeout=5)
    results.append(f'PRICING: {resp.read().decode()}')
except Exception as e:
    results.append(f'PRICING ERROR: {e}')

# Test cancel booking
try:
    req = urllib.request.Request('http://127.0.0.1:8000/api/v1/bookings/' + str(booking_id) + '/cancel', data=b'', headers={'Content-Type': 'application/json'}, method='PATCH')
    resp = urllib.request.urlopen(req, timeout=5)
    results.append(f'CANCEL: {resp.read().decode()}')
except Exception as e:
    results.append(f'CANCEL ERROR: {e}')

proc.terminate()
proc.wait()

for r in results:
    print(r)

print('\nAll API tests completed!')