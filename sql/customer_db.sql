CREATE DATABASE customer_db;
USE customer_db;
USE customer_db;

CREATE TABLE customers (
    customer_id VARCHAR(10),
    customer_name VARCHAR(100),
    email VARCHAR(100),
    phone VARCHAR(20),
    age INT,
    country VARCHAR(50),
    signup_date DATE,
    purchase_amount DECIMAL(10,2),
    status VARCHAR(20)
);