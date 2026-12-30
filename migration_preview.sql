CREATE TABLE alembic_version (
    version_num VARCHAR(32) NOT NULL, 
    CONSTRAINT alembic_version_pkc PRIMARY KEY (version_num)
);

-- Running upgrade  -> 9e19f30a55d5

CREATE TABLE amenities (
    id INTEGER NOT NULL AUTO_INCREMENT, 
    name VARCHAR(100) NOT NULL, 
    description TEXT, 
    is_active BOOL NOT NULL, 
    created_at DATETIME NOT NULL, 
    PRIMARY KEY (id)
);

CREATE INDEX ix_amenities_id ON amenities (id);

CREATE UNIQUE INDEX ix_amenities_name ON amenities (name);

CREATE TABLE departments (
    id INTEGER NOT NULL AUTO_INCREMENT, 
    name VARCHAR(100) NOT NULL, 
    description TEXT, 
    is_active BOOL NOT NULL, 
    created_at DATETIME NOT NULL, 
    PRIMARY KEY (id)
);

CREATE INDEX ix_departments_id ON departments (id);

CREATE UNIQUE INDEX ix_departments_name ON departments (name);

CREATE TABLE permissions (
    id INTEGER NOT NULL AUTO_INCREMENT, 
    name VARCHAR(100) NOT NULL, 
    description TEXT, 
    created_at DATETIME NOT NULL, 
    PRIMARY KEY (id)
);

CREATE INDEX ix_permissions_id ON permissions (id);

CREATE UNIQUE INDEX ix_permissions_name ON permissions (name);

CREATE TABLE roles (
    id INTEGER NOT NULL AUTO_INCREMENT, 
    name VARCHAR(100) NOT NULL, 
    description TEXT, 
    created_at DATETIME NOT NULL, 
    PRIMARY KEY (id)
);

CREATE INDEX ix_roles_id ON roles (id);

CREATE UNIQUE INDEX ix_roles_name ON roles (name);

CREATE TABLE room_types (
    id INTEGER NOT NULL AUTO_INCREMENT, 
    name VARCHAR(100) NOT NULL, 
    description TEXT, 
    capacity INTEGER NOT NULL, 
    base_price NUMERIC(10, 2) NOT NULL, 
    is_active BOOL NOT NULL, 
    created_at DATETIME NOT NULL, 
    PRIMARY KEY (id)
);

CREATE INDEX ix_room_types_id ON room_types (id);

CREATE UNIQUE INDEX ix_room_types_name ON room_types (name);

CREATE TABLE users (
    id INTEGER NOT NULL AUTO_INCREMENT, 
    full_name VARCHAR(150) NOT NULL, 
    email VARCHAR(150) NOT NULL, 
    username VARCHAR(100) NOT NULL, 
    hashed_password VARCHAR(255) NOT NULL, 
    phone VARCHAR(20), 
    is_active BOOL NOT NULL, 
    is_superuser BOOL NOT NULL, 
    created_at DATETIME NOT NULL, 
    updated_at DATETIME NOT NULL, 
    PRIMARY KEY (id)
);

CREATE UNIQUE INDEX ix_users_email ON users (email);

CREATE INDEX ix_users_id ON users (id);

CREATE UNIQUE INDEX ix_users_username ON users (username);

CREATE TABLE refresh_tokens (
    id INTEGER NOT NULL AUTO_INCREMENT, 
    user_id INTEGER NOT NULL, 
    token VARCHAR(500) NOT NULL, 
    expires_at DATETIME NOT NULL, 
    is_revoked BOOL NOT NULL, 
    created_at DATETIME NOT NULL, 
    PRIMARY KEY (id), 
    FOREIGN KEY(user_id) REFERENCES users (id) ON DELETE CASCADE, 
    UNIQUE (token)
);

CREATE INDEX ix_refresh_tokens_id ON refresh_tokens (id);

CREATE INDEX ix_refresh_tokens_user_id ON refresh_tokens (user_id);

CREATE TABLE role_permissions (
    id INTEGER NOT NULL AUTO_INCREMENT, 
    role_id INTEGER NOT NULL, 
    permission_id INTEGER NOT NULL, 
    created_at DATETIME NOT NULL, 
    PRIMARY KEY (id), 
    FOREIGN KEY(permission_id) REFERENCES permissions (id) ON DELETE CASCADE, 
    FOREIGN KEY(role_id) REFERENCES roles (id) ON DELETE CASCADE, 
    CONSTRAINT uq_role_permission UNIQUE (role_id, permission_id)
);

CREATE INDEX ix_role_permissions_id ON role_permissions (id);

CREATE INDEX ix_role_permissions_permission_id ON role_permissions (permission_id);

CREATE INDEX ix_role_permissions_role_id ON role_permissions (role_id);

CREATE TABLE rooms (
    id INTEGER NOT NULL AUTO_INCREMENT, 
    room_number VARCHAR(20) NOT NULL, 
    room_type_id INTEGER NOT NULL, 
    floor INTEGER, 
    description TEXT, 
    status VARCHAR(30) NOT NULL, 
    created_at DATETIME NOT NULL, 
    PRIMARY KEY (id), 
    FOREIGN KEY(room_type_id) REFERENCES room_types (id) ON DELETE RESTRICT
);

CREATE INDEX ix_rooms_id ON rooms (id);

CREATE UNIQUE INDEX ix_rooms_room_number ON rooms (room_number);

CREATE INDEX ix_rooms_room_type_id ON rooms (room_type_id);

CREATE INDEX ix_rooms_status ON rooms (status);

CREATE TABLE staff (
    id INTEGER NOT NULL AUTO_INCREMENT, 
    full_name VARCHAR(150) NOT NULL, 
    email VARCHAR(150), 
    phone VARCHAR(20) NOT NULL, 
    designation VARCHAR(100) NOT NULL, 
    department_id INTEGER NOT NULL, 
    user_id INTEGER, 
    joining_date DATE NOT NULL, 
    salary NUMERIC(10, 2) NOT NULL, 
    address TEXT, 
    is_active BOOL NOT NULL, 
    created_at DATETIME NOT NULL, 
    PRIMARY KEY (id), 
    FOREIGN KEY(department_id) REFERENCES departments (id) ON DELETE RESTRICT, 
    FOREIGN KEY(user_id) REFERENCES users (id) ON DELETE SET NULL, 
    UNIQUE (email)
);

CREATE INDEX ix_staff_department_id ON staff (department_id);

CREATE INDEX ix_staff_id ON staff (id);

CREATE UNIQUE INDEX ix_staff_user_id ON staff (user_id);

CREATE TABLE user_roles (
    id INTEGER NOT NULL AUTO_INCREMENT, 
    user_id INTEGER NOT NULL, 
    role_id INTEGER NOT NULL, 
    created_at DATETIME NOT NULL, 
    PRIMARY KEY (id), 
    FOREIGN KEY(role_id) REFERENCES roles (id) ON DELETE CASCADE, 
    FOREIGN KEY(user_id) REFERENCES users (id) ON DELETE CASCADE, 
    CONSTRAINT uq_user_role UNIQUE (user_id, role_id)
);

CREATE INDEX ix_user_roles_id ON user_roles (id);

CREATE INDEX ix_user_roles_role_id ON user_roles (role_id);

CREATE INDEX ix_user_roles_user_id ON user_roles (user_id);

CREATE TABLE room_amenities (
    id INTEGER NOT NULL AUTO_INCREMENT, 
    room_id INTEGER NOT NULL, 
    amenity_id INTEGER NOT NULL, 
    created_at DATETIME NOT NULL, 
    PRIMARY KEY (id), 
    FOREIGN KEY(amenity_id) REFERENCES amenities (id) ON DELETE CASCADE, 
    FOREIGN KEY(room_id) REFERENCES rooms (id) ON DELETE CASCADE, 
    CONSTRAINT uq_room_amenity UNIQUE (room_id, amenity_id)
);

CREATE INDEX ix_room_amenities_amenity_id ON room_amenities (amenity_id);

CREATE INDEX ix_room_amenities_id ON room_amenities (id);

CREATE INDEX ix_room_amenities_room_id ON room_amenities (room_id);

CREATE TABLE room_images (
    id INTEGER NOT NULL AUTO_INCREMENT, 
    room_id INTEGER NOT NULL, 
    image_url VARCHAR(500) NOT NULL, 
    caption VARCHAR(255), 
    is_primary BOOL NOT NULL, 
    created_at DATETIME NOT NULL, 
    PRIMARY KEY (id), 
    FOREIGN KEY(room_id) REFERENCES rooms (id) ON DELETE CASCADE
);

CREATE INDEX ix_room_images_id ON room_images (id);

CREATE INDEX ix_room_images_room_id ON room_images (room_id);

CREATE TABLE staff_attendance (
    id INTEGER NOT NULL AUTO_INCREMENT, 
    staff_id INTEGER NOT NULL, 
    attendance_date DATE NOT NULL, 
    check_in TIME, 
    check_out TIME, 
    status VARCHAR(20) NOT NULL, 
    remarks TEXT, 
    created_at DATETIME NOT NULL, 
    PRIMARY KEY (id), 
    FOREIGN KEY(staff_id) REFERENCES staff (id) ON DELETE CASCADE, 
    CONSTRAINT uq_staff_attendance_date UNIQUE (staff_id, attendance_date)
);

CREATE INDEX ix_staff_attendance_id ON staff_attendance (id);

CREATE INDEX ix_staff_attendance_staff_id ON staff_attendance (staff_id);

INSERT INTO alembic_version (version_num) VALUES ('9e19f30a55d5');

-- Running upgrade 9e19f30a55d5 -> b7c2d9e4f610

CREATE TABLE guests (
    id INTEGER NOT NULL AUTO_INCREMENT, 
    first_name VARCHAR(100) NOT NULL, 
    last_name VARCHAR(100) NOT NULL, 
    email VARCHAR(150), 
    phone VARCHAR(20) NOT NULL, 
    gender VARCHAR(20), 
    date_of_birth DATE, 
    address TEXT, 
    city VARCHAR(100), 
    state VARCHAR(100), 
    country VARCHAR(100), 
    id_proof_type VARCHAR(50), 
    id_proof_number VARCHAR(100), 
    created_at DATETIME NOT NULL, 
    updated_at DATETIME NOT NULL, 
    PRIMARY KEY (id), 
    CONSTRAINT uq_guests_email UNIQUE (email), 
    CONSTRAINT uq_guests_phone UNIQUE (phone)
);

CREATE INDEX ix_guests_phone ON guests (phone);

CREATE TABLE bookings (
    id INTEGER NOT NULL AUTO_INCREMENT, 
    booking_number VARCHAR(50) NOT NULL, 
    guest_id INTEGER NOT NULL, 
    room_id INTEGER NOT NULL, 
    booking_date DATETIME NOT NULL, 
    check_in_date DATE NOT NULL, 
    check_out_date DATE NOT NULL, 
    adults INTEGER NOT NULL DEFAULT '1', 
    children INTEGER NOT NULL DEFAULT '0', 
    number_of_nights INTEGER NOT NULL, 
    price_per_night NUMERIC(12, 2) NOT NULL, 
    subtotal NUMERIC(12, 2) NOT NULL, 
    discount_amount NUMERIC(12, 2) NOT NULL DEFAULT '0', 
    tax_amount NUMERIC(12, 2) NOT NULL DEFAULT '0', 
    total_amount NUMERIC(12, 2) NOT NULL, 
    booking_status VARCHAR(30) NOT NULL DEFAULT 'PENDING', 
    special_requests TEXT, 
    created_by INTEGER, 
    created_at DATETIME NOT NULL, 
    updated_at DATETIME NOT NULL, 
    PRIMARY KEY (id), 
    CONSTRAINT uq_bookings_booking_number UNIQUE (booking_number), 
    FOREIGN KEY(guest_id) REFERENCES guests (id) ON DELETE RESTRICT, 
    FOREIGN KEY(room_id) REFERENCES rooms (id) ON DELETE RESTRICT, 
    FOREIGN KEY(created_by) REFERENCES users (id) ON DELETE SET NULL
);

CREATE INDEX ix_bookings_guest_id ON bookings (guest_id);

CREATE INDEX ix_bookings_room_id ON bookings (room_id);

CREATE INDEX ix_bookings_booking_status ON bookings (booking_status);

CREATE TABLE booking_guests (
    id INTEGER NOT NULL AUTO_INCREMENT, 
    booking_id INTEGER NOT NULL, 
    guest_id INTEGER NOT NULL, 
    guest_type VARCHAR(30) NOT NULL DEFAULT 'ADULT', 
    created_at DATETIME NOT NULL, 
    PRIMARY KEY (id), 
    CONSTRAINT uq_booking_guest UNIQUE (booking_id, guest_id), 
    FOREIGN KEY(booking_id) REFERENCES bookings (id) ON DELETE CASCADE, 
    FOREIGN KEY(guest_id) REFERENCES guests (id) ON DELETE RESTRICT
);

CREATE TABLE booking_status_history (
    id INTEGER NOT NULL AUTO_INCREMENT, 
    booking_id INTEGER NOT NULL, 
    old_status VARCHAR(30), 
    new_status VARCHAR(30) NOT NULL, 
    changed_by INTEGER, 
    remarks TEXT, 
    changed_at DATETIME NOT NULL, 
    PRIMARY KEY (id), 
    FOREIGN KEY(booking_id) REFERENCES bookings (id) ON DELETE CASCADE, 
    FOREIGN KEY(changed_by) REFERENCES users (id) ON DELETE SET NULL
);

CREATE TABLE booking_cancellations (
    id INTEGER NOT NULL AUTO_INCREMENT, 
    booking_id INTEGER NOT NULL, 
    cancellation_reason TEXT NOT NULL, 
    cancelled_by INTEGER, 
    cancellation_date DATETIME NOT NULL, 
    cancellation_charge NUMERIC(12, 2) NOT NULL DEFAULT '0', 
    refund_amount NUMERIC(12, 2) NOT NULL DEFAULT '0', 
    cancellation_status VARCHAR(30) NOT NULL DEFAULT 'REQUESTED', 
    created_at DATETIME NOT NULL, 
    PRIMARY KEY (id), 
    CONSTRAINT uq_booking_cancellation_booking UNIQUE (booking_id), 
    FOREIGN KEY(booking_id) REFERENCES bookings (id) ON DELETE CASCADE, 
    FOREIGN KEY(cancelled_by) REFERENCES users (id) ON DELETE SET NULL
);

CREATE TABLE discounts (
    id INTEGER NOT NULL AUTO_INCREMENT, 
    discount_name VARCHAR(100) NOT NULL, 
    discount_code VARCHAR(50) NOT NULL, 
    description TEXT, 
    discount_type VARCHAR(20) NOT NULL, 
    discount_value NUMERIC(12, 2) NOT NULL, 
    max_discount_amount NUMERIC(12, 2), 
    min_booking_amount NUMERIC(12, 2) NOT NULL DEFAULT '0', 
    start_date DATE NOT NULL, 
    end_date DATE NOT NULL, 
    usage_limit INTEGER, 
    is_active BOOL NOT NULL DEFAULT true, 
    created_at DATETIME NOT NULL, 
    updated_at DATETIME NOT NULL, 
    PRIMARY KEY (id), 
    CONSTRAINT uq_discounts_discount_code UNIQUE (discount_code)
);

CREATE TABLE booking_discounts (
    id INTEGER NOT NULL AUTO_INCREMENT, 
    booking_id INTEGER NOT NULL, 
    discount_id INTEGER NOT NULL, 
    discount_amount NUMERIC(12, 2) NOT NULL, 
    applied_at DATETIME NOT NULL, 
    PRIMARY KEY (id), 
    CONSTRAINT uq_booking_discount UNIQUE (booking_id, discount_id), 
    FOREIGN KEY(booking_id) REFERENCES bookings (id) ON DELETE CASCADE, 
    FOREIGN KEY(discount_id) REFERENCES discounts (id) ON DELETE RESTRICT
);

CREATE TABLE payments (
    id INTEGER NOT NULL AUTO_INCREMENT, 
    payment_number VARCHAR(50) NOT NULL, 
    booking_id INTEGER NOT NULL, 
    amount NUMERIC(12, 2) NOT NULL, 
    payment_method VARCHAR(30) NOT NULL, 
    transaction_reference VARCHAR(150), 
    payment_status VARCHAR(30) NOT NULL DEFAULT 'PENDING', 
    payment_date DATETIME, 
    received_by INTEGER, 
    notes TEXT, 
    created_at DATETIME NOT NULL, 
    updated_at DATETIME NOT NULL, 
    PRIMARY KEY (id), 
    CONSTRAINT uq_payments_payment_number UNIQUE (payment_number), 
    FOREIGN KEY(booking_id) REFERENCES bookings (id) ON DELETE RESTRICT, 
    FOREIGN KEY(received_by) REFERENCES users (id) ON DELETE SET NULL
);

CREATE TABLE refunds (
    id INTEGER NOT NULL AUTO_INCREMENT, 
    refund_number VARCHAR(50) NOT NULL, 
    payment_id INTEGER NOT NULL, 
    booking_id INTEGER NOT NULL, 
    amount NUMERIC(12, 2) NOT NULL, 
    refund_reason TEXT NOT NULL, 
    refund_method VARCHAR(30) NOT NULL, 
    refund_status VARCHAR(30) NOT NULL DEFAULT 'PENDING', 
    processed_by INTEGER, 
    processed_at DATETIME, 
    created_at DATETIME NOT NULL, 
    PRIMARY KEY (id), 
    CONSTRAINT uq_refunds_refund_number UNIQUE (refund_number), 
    FOREIGN KEY(payment_id) REFERENCES payments (id) ON DELETE RESTRICT, 
    FOREIGN KEY(booking_id) REFERENCES bookings (id) ON DELETE RESTRICT, 
    FOREIGN KEY(processed_by) REFERENCES users (id) ON DELETE SET NULL
);

CREATE INDEX ix_booking_guests_booking_id ON booking_guests (booking_id);

CREATE INDEX ix_booking_guests_guest_id ON booking_guests (guest_id);

CREATE INDEX ix_booking_status_history_booking_id ON booking_status_history (booking_id);

CREATE INDEX ix_booking_discounts_booking_id ON booking_discounts (booking_id);

CREATE INDEX ix_booking_discounts_discount_id ON booking_discounts (discount_id);

CREATE INDEX ix_payments_booking_id ON payments (booking_id);

CREATE INDEX ix_refunds_payment_id ON refunds (payment_id);

CREATE INDEX ix_refunds_booking_id ON refunds (booking_id);

UPDATE alembic_version SET version_num='b7c2d9e4f610' WHERE alembic_version.version_num = '9e19f30a55d5';

-- Running upgrade b7c2d9e4f610 -> 0e6ec65742dd

CREATE TABLE checkins (
    id INTEGER NOT NULL AUTO_INCREMENT, 
    checkin_number VARCHAR(50) NOT NULL, 
    booking_id INTEGER NOT NULL, 
    guest_id INTEGER NOT NULL, 
    room_id INTEGER NOT NULL, 
    checked_in_by INTEGER NOT NULL, 
    actual_checkin_datetime DATETIME NOT NULL, 
    id_proof_verified BOOL NOT NULL, 
    number_of_guests INTEGER NOT NULL, 
    notes TEXT, 
    created_at DATETIME NOT NULL DEFAULT (now()), 
    updated_at DATETIME NOT NULL DEFAULT (now()), 
    PRIMARY KEY (id), 
    UNIQUE (checkin_number), 
    UNIQUE (booking_id), 
    FOREIGN KEY(booking_id) REFERENCES bookings (id), 
    FOREIGN KEY(guest_id) REFERENCES guests (id), 
    FOREIGN KEY(room_id) REFERENCES rooms (id), 
    FOREIGN KEY(checked_in_by) REFERENCES users (id)
);

CREATE INDEX ix_checkins_id ON checkins (id);

CREATE TABLE checkouts (
    id INTEGER NOT NULL AUTO_INCREMENT, 
    checkout_number VARCHAR(50) NOT NULL, 
    booking_id INTEGER NOT NULL, 
    checkin_id INTEGER NOT NULL, 
    checked_out_by INTEGER NOT NULL, 
    actual_checkout_datetime DATETIME NOT NULL, 
    extra_charges NUMERIC(12, 2) NOT NULL, 
    damage_charges NUMERIC(12, 2) NOT NULL, 
    total_additional_charges NUMERIC(12, 2) NOT NULL, 
    notes TEXT, 
    created_at DATETIME NOT NULL DEFAULT (now()), 
    updated_at DATETIME NOT NULL DEFAULT (now()), 
    PRIMARY KEY (id), 
    UNIQUE (checkout_number), 
    UNIQUE (booking_id), 
    UNIQUE (checkin_id), 
    FOREIGN KEY(booking_id) REFERENCES bookings (id), 
    FOREIGN KEY(checkin_id) REFERENCES checkins (id), 
    FOREIGN KEY(checked_out_by) REFERENCES users (id)
);

CREATE INDEX ix_checkouts_id ON checkouts (id);

CREATE TABLE housekeeping_tasks (
    id INTEGER NOT NULL AUTO_INCREMENT, 
    task_number VARCHAR(50) NOT NULL, 
    room_id INTEGER NOT NULL, 
    assigned_staff_id INTEGER, 
    task_type VARCHAR(100) NOT NULL, 
    description TEXT, 
    priority VARCHAR(30) NOT NULL, 
    task_status VARCHAR(30) NOT NULL, 
    assigned_at DATETIME, 
    start_at DATETIME, 
    completed_at DATETIME, 
    remarks TEXT, 
    created_by INTEGER NOT NULL, 
    created_at DATETIME NOT NULL DEFAULT (now()), 
    updated_at DATETIME NOT NULL DEFAULT (now()), 
    PRIMARY KEY (id), 
    UNIQUE (task_number), 
    FOREIGN KEY(room_id) REFERENCES rooms (id), 
    FOREIGN KEY(assigned_staff_id) REFERENCES staff (id), 
    FOREIGN KEY(created_by) REFERENCES users (id)
);

CREATE INDEX ix_housekeeping_tasks_id ON housekeeping_tasks (id);

CREATE TABLE invoices (
    id INTEGER NOT NULL AUTO_INCREMENT, 
    invoice_number VARCHAR(50) NOT NULL, 
    booking_id INTEGER NOT NULL, 
    guest_id INTEGER NOT NULL, 
    subtotal NUMERIC(12, 2) NOT NULL, 
    discount_amount NUMERIC(12, 2) NOT NULL, 
    tax_amount NUMERIC(12, 2) NOT NULL, 
    additional_charges NUMERIC(12, 2) NOT NULL, 
    grand_total NUMERIC(12, 2) NOT NULL, 
    paid_amount NUMERIC(12, 2) NOT NULL, 
    balance_amount NUMERIC(12, 2) NOT NULL, 
    invoice_status VARCHAR(30) NOT NULL, 
    issue_date DATE NOT NULL, 
    due_date DATE, 
    notes TEXT, 
    generated_by INTEGER NOT NULL, 
    created_at DATETIME NOT NULL DEFAULT (now()), 
    updated_at DATETIME NOT NULL DEFAULT (now()), 
    PRIMARY KEY (id), 
    UNIQUE (invoice_number), 
    FOREIGN KEY(booking_id) REFERENCES bookings (id), 
    FOREIGN KEY(guest_id) REFERENCES guests (id), 
    FOREIGN KEY(generated_by) REFERENCES users (id)
);

CREATE INDEX ix_invoices_id ON invoices (id);

CREATE TABLE invoice_items (
    id INTEGER NOT NULL AUTO_INCREMENT, 
    invoice_id INTEGER NOT NULL, 
    item_description VARCHAR(255) NOT NULL, 
    item_type VARCHAR(50) NOT NULL, 
    quantity INTEGER NOT NULL, 
    unit_price NUMERIC(12, 2) NOT NULL, 
    total_price NUMERIC(12, 2) NOT NULL, 
    created_at DATETIME NOT NULL DEFAULT (now()), 
    PRIMARY KEY (id), 
    FOREIGN KEY(invoice_id) REFERENCES invoices (id)
);

CREATE INDEX ix_invoice_items_invoice_id ON invoice_items (invoice_id);

CREATE INDEX ix_invoice_items_id ON invoice_items (id);

UPDATE alembic_version SET version_num='0e6ec65742dd' WHERE alembic_version.version_num = 'b7c2d9e4f610';

