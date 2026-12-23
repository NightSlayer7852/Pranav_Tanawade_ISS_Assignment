# basic function
def greet():
    print("Welcome to Python Training")


greet()


# function with parameters
def greet_employee(name, department):
    print(f"Hello {name}, welcome to {department}")


greet_employee("Pranav", "Engineering")


# function with return value
def calculate_area(length, width):
    return length * width


area = calculate_area(10, 5)
print(f"Area: {area}")


# positional arguments
def employee_details(name, age):
    print(f"Name: {name}, Age: {age}")


employee_details("Pranav", 21)


# keyword arguments
employee_details(age=21, name="Pranav")


# default arguments
def calculate_salary(salary, bonus=5000):
    return salary + bonus


print(calculate_salary(50000))
print(calculate_salary(50000, 10000))


# variable-length positional arguments
def calculate_total(*args):
    return sum(args)


print(f"Total: {calculate_total(10, 20, 30, 40)}")


# variable-length keyword arguments
def display_profile(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")


display_profile(
    name="Pranav",
    role="Software Developer",
    department="Engineering"
)


# combining parameters, args and kwargs
def generate_report(title, *scores, **details):
    print(f"\nReport: {title}")
    print(f"Scores: {scores}")

    for key, value in details.items():
        print(f"{key}: {value}")


generate_report(
    "Performance Report",
    85, 90, 95,
    name="Pranav",
    status="Passed"
)


# returning multiple values
def calculate(a, b):
    return a + b, a - b, a * b


addition, subtraction, multiplication = calculate(20, 10)

print(f"Addition: {addition}")
print(f"Subtraction: {subtraction}")
print(f"Multiplication: {multiplication}")