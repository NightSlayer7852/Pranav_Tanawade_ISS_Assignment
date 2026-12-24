-- create database
create database if not exists employee_management;

-- select database
use employee_management;

-- create departments table
create table departments (
    department_id int auto_increment primary key,
    department_name varchar(100) not null unique,
    location varchar(100) not null
);

-- create employees table
create table employees (
    employee_id int auto_increment primary key,
    employee_name varchar(100) not null,
    email varchar(150) not null unique,
    salary decimal(10, 2) not null check (salary > 0),
    hire_date date not null,
    status varchar(20) default 'Active',
    department_id int,
    foreign key (department_id) references departments(department_id)
);

-- create projects table
create table projects (
    project_id int auto_increment primary key,
    project_name varchar(100) not null,
    budget decimal(12, 2) check (budget >= 0),
    department_id int not null,
    foreign key (department_id) references departments(department_id)
);

-- display databases
show databases;

-- display tables
show tables;