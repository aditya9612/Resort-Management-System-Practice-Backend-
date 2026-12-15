-- Run this script in MySQL Workbench or MySQL Command Line Client
-- This fixes the root authentication and creates the booking_db database

-- 1. Change root password (use your preferred password)
ALTER USER 'root'@'localhost' IDENTIFIED BY 'password123';

-- 2. Create the database
CREATE DATABASE IF NOT EXISTS booking_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

-- 3. Grant all privileges on booking_db to root
GRANT ALL PRIVILEGES ON booking_db.* TO 'root'@'localhost';
FLUSH PRIVILEGES;

-- 4. Verify
SELECT 'MySQL setup complete!' AS message;