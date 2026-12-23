-- create database
CREATE DATABASE IF NOT EXISTS employee_management;

-- select database
USE employee_management;

-- create departments table
CREATE TABLE departments (
    department_id INT AUTO_INCREMENT PRIMARY KEY,
    department_name VARCHAR(100) NOT NULL UNIQUE,
    location VARCHAR(100) NOT NULL
);

-- create employees table
CREATE TABLE employees (
    employee_id INT AUTO_INCREMENT PRIMARY KEY,
    employee_name VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    salary DECIMAL(10, 2) NOT NULL CHECK (salary > 0),
    hire_date DATE NOT NULL,
    status VARCHAR(20) DEFAULT 'Active',
    department_id INT,
    FOREIGN KEY (department_id)
    REFERENCES departments(department_id)
);

-- create projects table
CREATE TABLE projects (
    project_id INT AUTO_INCREMENT PRIMARY KEY,
    project_name VARCHAR(100) NOT NULL,
    budget DECIMAL(12, 2) CHECK (budget >= 0),
    department_id INT NOT NULL,
    FOREIGN KEY (department_id)
    REFERENCES departments(department_id)
);

-- display databases
SHOW DATABASES;

-- display tables
SHOW TABLES;

-- display table structure
DESCRIBE departments;
DESCRIBE employees;
DESCRIBE projects;