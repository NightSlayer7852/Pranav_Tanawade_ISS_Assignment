# basic exception handling
try:
    result = 10 / 0
    print(result)
except ZeroDivisionError:
    print("Cannot divide by zero")


# handling multiple exceptions
try:
    number = int("Python")
    result = 100 / number

except ValueError:
    print("Invalid integer value")

except ZeroDivisionError:
    print("Division by zero is not allowed")


# accessing exception message
try:
    numbers = [10, 20, 30]
    print(numbers[5])

except IndexError as error:
    print(f"Error: {error}")


# try-except-else
try:
    number = int("25")

except ValueError:
    print("Invalid input")

else:
    print(f"Conversion successful: {number}")


# try-except-finally
try:
    result = 100 / 5
    print(f"Result: {result}")

except ZeroDivisionError:
    print("Cannot divide by zero")

finally:
    print("Calculation completed")


# raising an exception
def validate_age(age):
    if age < 18:
        raise ValueError("Age must be at least 18")

    print("Age validation successful")


try:
    validate_age(16)

except ValueError as error:
    print(f"Validation Error: {error}")


# custom exception
class InsufficientStockError(Exception):
    pass


def purchase_product(quantity, available_stock):
    if quantity > available_stock:
        raise InsufficientStockError("Insufficient stock available")

    return available_stock - quantity


try:
    remaining_stock = purchase_product(15, 10)
    print(f"Remaining Stock: {remaining_stock}")

except InsufficientStockError as error:
    print(f"Purchase Failed: {error}")

finally:
    print("Transaction completed")