
# -----------------------------------------
# control_flow.py
# Learn Python control flow and looping constructs
# -----------------------------------------

print("\n=== CONTROL FLOW IN PYTHON ===")

# 🔹 1. Conditional statements (if / elif / else)
print("\n-- 1. if / elif / else --")
x = 10

if x > 0:
    print("x is positive")
elif x == 0:
    print("x is zero")
else:
    print("x is negative")

# Nested if
if x > 0:
    if x % 2 == 0:
        print("x is positive and even")
    else:
        print("x is positive and odd")

# Ternary operator (conditional expression)
status = "Even" if x % 2 == 0 else "Odd"
print("Ternary result:", status)


# 🔹 2. for loop
print("\n-- 2. for loop --")

# Iterating over a list
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print("Fruit:", fruit)

# Using range()
for i in range(3):
    print("Iteration:", i)

# range(start, stop, step)
for i in range(1, 10, 3):
    print("Step iteration:", i)

# Using enumerate() for index + value
for index, fruit in enumerate(fruits):
    print(f"Index {index} => {fruit}")

# Using zip() to iterate over multiple sequences
colors = ["red", "yellow", "pink"]
for fruit, color in zip(fruits, colors):
    print(f"{fruit} is {color}")


# 🔹 3. while loop
print("\n-- 3. while loop --")

count = 0
while count < 3:
    print("Count =", count)
    count += 1
else:
    print("Loop finished naturally (no break).")

# while True (infinite loop example with break)
n = 0
while True:
    n += 1
    if n == 3:
        print("Breaking loop at n =", n)
        break


# 🔹 4. break, continue, pass
print("\n-- 4. break / continue / pass --")

for i in range(1, 6):
    if i == 2:
        print("Skipping 2 using continue")
        continue
    if i == 4:
        print("Breaking at 4")
        break
    print("Current i:", i)

# pass is a placeholder (does nothing)
for i in range(3):
    pass  # useful when code is yet to be written
print("Loop with pass executed, but no action taken.")


# 🔹 5. match-case (Python 3.10+)
print("\n-- 5. match-case (switch alternative) --")

command = "start"

match command:
    case "start":
        print("Starting process...")
    case "stop":
        print("Stopping process...")
    case "pause":
        print("Pausing process...")
    case _:
        print("Unknown command")

# match with pattern matching
user = ("admin", True)
match user:
    case ("admin", True):
        print("Admin logged in.")
    case ("guest", _):
        print("Guest user.")
    case _:
        print("Unknown user.")


# 🔹 6. Comprehensions
print("\n-- 6. Comprehensions --")

# List comprehension
squares = [x ** 2 for x in range(5)]
print("Squares:", squares)

# Conditional list comprehension
even_squares = [x ** 2 for x in range(10) if x % 2 == 0]
print("Even squares:", even_squares)

# Set comprehension
unique_lengths = {len(fruit) for fruit in fruits}
print("Unique fruit name lengths:", unique_lengths)

# Dict comprehension
fruit_map = {fruit: len(fruit) for fruit in fruits}
print("Fruit length map:", fruit_map)

# Nested comprehension
matrix = [[1, 2], [3, 4], [5, 6]]
flat = [x for row in matrix for x in row]
print("Flattened matrix:", flat)


# 🔹 7. Combining concepts
print("\n-- 7. Combined example --")

numbers = [5, -2, 0, 9, 3, -1, 10]

positive_even = []
for n in numbers:
    if n > 0 and n % 2 == 0:
        positive_even.append(n)

print("Positive even numbers:", positive_even)

# Same using comprehension:
positive_even_comp = [n for n in numbers if n > 0 and n % 2 == 0]
print("Comprehension result:", positive_even_comp)


print("\n✅ End of control flow demonstration.")

