# integers
quantity = 5
price = 200

print("Integer Operations:")
print(f"Addition: {quantity + price}")
print(f"Multiplication: {quantity * price}")
print(f"Floor Division: {price // quantity}")
print(f"Modulo: {price % quantity}")

# strings
name = "Python Programming"

print("\nString Operations:")
print(f"Original: {name}")
print(f"Length: {len(name)}")
print(f"Uppercase: {name.upper()}")
print(f"Lowercase: {name.lower()}")
print(f"Slicing: {name[0:6]}")
print(f"Replace: {name.replace('Python', 'Java')}")
print(f"Split: {name.split()}")

# booleans
is_available = True
is_expired = False

print("\nBoolean Operations:")
print(is_available and is_expired)
print(is_available or is_expired)
print(not is_available)

# lists
languages = ["Python", "Java", "C++"]

languages.append("JavaScript")
languages.insert(1, "Go")
languages.remove("C++")

print("\nList Operations:")
print(f"Languages: {languages}")
print(f"First Element: {languages[0]}")

languages.sort()
print(f"Sorted List: {languages}")

# tuples
coordinates = (19.07, 72.87)

latitude, longitude = coordinates

print("\nTuple Operations:")
print(f"Coordinates: {coordinates}")
print(f"Latitude: {latitude}")
print(f"Longitude: {longitude}")

# sets
backend = {"Python", "Java", "Go"}
frontend = {"JavaScript", "TypeScript", "Python"}

print("\nSet Operations:")
print(f"Union: {sorted(backend | frontend)}")
print(f"Intersection: {sorted(backend & frontend)}")
print(f"Difference: {sorted(backend - frontend)}")
print(f"Symmetric Difference: {sorted(backend ^ frontend)}")

backend.add("Rust")
backend.discard("Java")

print(f"Updated Set: {sorted(backend)}")

# dictionaries
employee = {
    "id": 101,
    "name": "Pranav",
    "department": "Engineering"
}

employee["designation"] = "Software Developer"
employee["department"] = "Backend Engineering"

print("\nDictionary Operations:")
print(f"Employee: {employee}")
print(f"Name: {employee.get('name')}")

for key, value in employee.items():
    print(f"{key}: {value}")

del employee["designation"]

print(f"Updated Dictionary: {employee}")