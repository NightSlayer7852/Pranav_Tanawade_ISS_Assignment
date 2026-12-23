# if-elif-else statement
marks = 85

if marks >= 90:
    print("Grade: A+")
elif marks >= 75:
    print("Grade: A")
elif marks >= 60:
    print("Grade: B")
else:
    print("Grade: C")

# for loop
print("\nFor Loop:")

for i in range(1, 6):
    print(i)

# iterating through a list
languages = ["Python", "Java", "JavaScript"]

for language in languages:
    print(language)

# while loop
print("\nWhile Loop:")

count = 5

while count > 0:
    print(count)
    count -= 1

# break statement
print("\nBreak Statement:")

for i in range(1, 10):
    if i == 5:
        break
    print(i)

# continue statement
print("\nContinue Statement:")

for i in range(1, 6):
    if i == 3:
        continue
    print(i)

# pass statement
print("\nPass Statement:")

for i in range(1, 6):
    if i == 3:
        pass
    print(i)

# for-else statement
print("\nFor-Else Statement:")

numbers = [10, 20, 30, 40]
target = 50

for num in numbers:
    if num == target:
        print("Element found")
        break
else:
    print("Element not found")

# while-else statement
print("\nWhile-Else Statement:")

cnt = 3

while cnt > 0:
    print(cnt)
    cnt -= 1
else:
    print("Countdown completed")

# nested loops
print("\nNested Loops:")

for i in range(1, 4):
    for j in range(1, 4):
        print(f"{i} x {j} = {i * j}")