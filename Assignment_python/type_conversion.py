# implicit type conversion
quantity = 10
price = 25.5

total = quantity * price

print("Implicit Type Conversion:")
print(f"Result: {total}")
print(f"Data Type: {type(total)}")

# explicit type conversion
print("\nExplicit Type Conversion:")

# string to integer
number = "150"
converted_number = int(number)

print(f"String to Integer: {converted_number}")

# snteger to float
marks = 85

print(f"Integer to Float: {float(marks)}")

# float to integer
decimal = 45.89

print(f"Float to Integer: {int(decimal)}")

# integer to string
employee_id = 101

print(f"Integer to String: {str(employee_id)}")

# string to float
price = "99.50"

print(f"String to Float: {float(price)}")

# boolean conversion
print(f"Boolean of 1: {bool(1)}")
print(f"Boolean of 0: {bool(0)}")
print(f"Boolean of empty string: {bool('')}")
print(f"Boolean of non-empty string: {bool('Python')}")

# list to tuple
numbers = [10, 20, 30]
print(f"List to Tuple: {tuple(numbers)}")

# tuple to list
coordinates = (19, 72)
print(f"Tuple to List: {list(coordinates)}")

# list to set
duplicates = [1, 2, 2, 3, 3, 4]
print(f"List to Set: {set(duplicates)}")

# list of key-value pairs to dictionary
pairs = [("name", "Pranav"), ("department", "Engineering")]
print(f"List to Dictionary: {dict(pairs)}")

# string to list
language = "Python"
print(f"String to List: {list(language)}")