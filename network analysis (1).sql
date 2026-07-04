-- Create Database (avoid error if already exists)
CREATE DATABASE IF NOT EXISTS qlb_db;

-- Use Database
USE qlb_db;

-- Create Table (safe creation)
CREATE TABLE IF NOT EXISTS query_logs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    timestamp DATETIME,
    user_id INT,
    database_name VARCHAR(50),
    query_type VARCHAR(20),
    query_text TEXT,
    execution_time_ms INT,
    rows_scanned INT,
    status VARCHAR(20)
);

-- Select Data
SELECT
    user_id,
    database_name,
    query_type,
    execution_time_ms
FROM query_logs;

-- Describe Table
DESCRIBE query_logs;