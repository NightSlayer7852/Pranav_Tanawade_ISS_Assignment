# variables
employee_name = "Pranav"
employee_id = 101
department = "Development"
monthly_salary = 60000
is_active = True

# constants
COMPANY_NAME = "Nova Technologies"
MONTHS_IN_YEAR = 12

annual_salary = monthly_salary * MONTHS_IN_YEAR

print(f"Company: {COMPANY_NAME}")
print(f"Employee Name: {employee_name}")
print(f"Employee ID: {employee_id}")
print(f"Department: {department}")
print(f"Monthly Salary: {monthly_salary}")
print(f"Annual Salary: {annual_salary}")
print(f"Active: {is_active}")

# reassigning a variable
monthly_salary = 55000

print(f"Updated Monthly Salary: {monthly_salary}")

# dynamic typing
value = 100
print(type(value))

value = "Python"
print(type(value))

# multiple assignment
x, y, z = 10, 20, 30

print(f"x = {x}, y = {y}, z = {z}")