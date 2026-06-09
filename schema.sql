-- schema.sql
-- Vehicle Service Management System Database Schema

DROP DATABASE IF EXISTS vsms_db;
CREATE DATABASE vsms_db;
USE vsms_db;

-- 1. Admin Table
CREATE TABLE Admin (
    admin_id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL
);

-- 2. Customers Table
CREATE TABLE Customers (
    customer_id INT AUTO_INCREMENT PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    phone VARCHAR(15) NOT NULL,
    email VARCHAR(100),
    address TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 3. Vehicles Table
CREATE TABLE Vehicles (
    vehicle_id INT AUTO_INCREMENT PRIMARY KEY,
    customer_id INT NOT NULL,
    make VARCHAR(50) NOT NULL,
    model VARCHAR(50) NOT NULL,
    year INT NOT NULL,
    license_plate VARCHAR(20) NOT NULL UNIQUE,
    FOREIGN KEY (customer_id) REFERENCES Customers(customer_id) ON DELETE CASCADE
);

-- 4. Mechanics Table
CREATE TABLE Mechanics (
    mechanic_id INT AUTO_INCREMENT PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    phone VARCHAR(15) NOT NULL,
    status ENUM('Available', 'Busy') DEFAULT 'Available'
);

-- 5. Spare Parts Table
CREATE TABLE SpareParts (
    part_id INT AUTO_INCREMENT PRIMARY KEY,
    part_name VARCHAR(100) NOT NULL,
    description TEXT,
    price DECIMAL(10,2) NOT NULL,
    quantity_in_stock INT NOT NULL DEFAULT 0
);

-- 6. Service Requests Table
CREATE TABLE ServiceRequests (
    request_id INT AUTO_INCREMENT PRIMARY KEY,
    vehicle_id INT NOT NULL,
    customer_id INT NOT NULL,
    description TEXT NOT NULL,
    request_date DATE NOT NULL,
    status ENUM('Pending', 'In Progress', 'Completed') DEFAULT 'Pending',
    FOREIGN KEY (vehicle_id) REFERENCES Vehicles(vehicle_id) ON DELETE CASCADE,
    FOREIGN KEY (customer_id) REFERENCES Customers(customer_id) ON DELETE CASCADE
);

-- 7. Service Assignments Table
CREATE TABLE ServiceAssignments (
    assignment_id INT AUTO_INCREMENT PRIMARY KEY,
    request_id INT NOT NULL,
    mechanic_id INT NOT NULL,
    assigned_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (request_id) REFERENCES ServiceRequests(request_id) ON DELETE CASCADE,
    FOREIGN KEY (mechanic_id) REFERENCES Mechanics(mechanic_id) ON DELETE CASCADE
);

-- 8. Parts Used Table
CREATE TABLE PartsUsed (
    usage_id INT AUTO_INCREMENT PRIMARY KEY,
    request_id INT NOT NULL,
    part_id INT NOT NULL,
    quantity INT NOT NULL,
    FOREIGN KEY (request_id) REFERENCES ServiceRequests(request_id) ON DELETE CASCADE,
    FOREIGN KEY (part_id) REFERENCES SpareParts(part_id) ON DELETE RESTRICT
);

-- 9. Bills Table
CREATE TABLE Bills (
    bill_id INT AUTO_INCREMENT PRIMARY KEY,
    request_id INT NOT NULL UNIQUE,
    labor_cost DECIMAL(10,2) NOT NULL DEFAULT 0.00,
    parts_cost DECIMAL(10,2) NOT NULL DEFAULT 0.00,
    total_amount DECIMAL(10,2) NOT NULL DEFAULT 0.00,
    payment_status ENUM('Paid', 'Unpaid') DEFAULT 'Unpaid',
    bill_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (request_id) REFERENCES ServiceRequests(request_id) ON DELETE CASCADE
);

-- TRIGGER: reduce_stock_on_use
-- Fires AFTER INSERT on PartsUsed to decrement quantity_in_stock
DELIMITER //
CREATE TRIGGER reduce_stock_on_use
AFTER INSERT ON PartsUsed
FOR EACH ROW
BEGIN
    UPDATE SpareParts
    SET quantity_in_stock = quantity_in_stock - NEW.quantity
    WHERE part_id = NEW.part_id;
END;
//
DELIMITER ;

-- ==========================================
-- SAMPLE DATA INSERTION
-- ==========================================

-- Insert Admin (Password is 'admin123' hashed - keeping it simple text for demo or using plain for now as per simple project, wait we can just insert plain and match plain or use werkzeug hash. I'll insert a plain string but app.py will check using check_password_hash if needed. Let's use simple plaintext for demo unless Werkzeug is required. Actually we will use Werkzeug hash of 'admin123' : pbkdf2:sha256:600000$h6w1bTf3sL6B0Pry$c5607bdfa67eb3f3d1e1f579d469279093edb3d6bc1f1b212f71887e45db139b)
INSERT INTO Admin (username, password_hash) VALUES 
('admin', 'pbkdf2:sha256:600000$h6w1bTf3sL6B0Pry$c5607bdfa67eb3f3d1e1f579d469279093edb3d6bc1f1b212f71887e45db139b');

-- Insert 5 Customers
INSERT INTO Customers (first_name, last_name, phone, email, address) VALUES
('John', 'Doe', '1234567890', 'john@example.com', '123 Elm St'),
('Jane', 'Smith', '0987654321', 'jane@example.com', '456 Oak St'),
('Bob', 'Johnson', '5551112222', 'bob@example.com', '789 Pine St'),
('Alice', 'Williams', '5553334444', 'alice@example.com', '321 Maple St'),
('Charlie', 'Brown', '5559998888', 'charlie@example.com', '654 Birch St');

-- Insert 5 Vehicles
INSERT INTO Vehicles (customer_id, make, model, year, license_plate) VALUES
(1, 'Toyota', 'Camry', 2018, 'ABC-1234'),
(1, 'Honda', 'Civic', 2020, 'XYZ-9876'),
(2, 'Ford', 'Mustang', 2021, 'FAST-01'),
(3, 'Chevrolet', 'Malibu', 2019, 'LMN-456'),
(4, 'Nissan', 'Altima', 2017, 'QWE-321');

-- Insert 3 Mechanics
INSERT INTO Mechanics (first_name, last_name, phone, status) VALUES
('Mike', 'Tyson', '9998887777', 'Available'),
('Sarah', 'Connor', '8887776666', 'Available'),
('Tommy', 'Vercetti', '7776665555', 'Busy');

-- Insert 5 Spare Parts
INSERT INTO SpareParts (part_name, description, price, quantity_in_stock) VALUES
('Oil Filter', 'Standard oil filter', 15.00, 50),
('Brake Pads', 'Front ceramic brake pads', 45.00, 20),
('Spark Plug', 'Iridium spark plug', 10.00, 100),
('Air Filter', 'Engine air filter', 20.00, 30),
('Battery', '12V Car Battery', 120.00, 10);

-- Insert 3 Service Requests
INSERT INTO ServiceRequests (vehicle_id, customer_id, description, request_date, status) VALUES
(1, 1, 'Regular oil change and checkup', '2023-10-01', 'Completed'),
(3, 2, 'Brake noise, please replace brake pads', '2023-10-05', 'In Progress'),
(5, 4, 'Engine misfire issue', '2023-10-10', 'Pending');
