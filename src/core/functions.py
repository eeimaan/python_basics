
# -----------------------------------------
# functions.py
# Learn how functions work in Python
# -----------------------------------------

print("\n=== FUNCTIONS IN PYTHON ===")

# 🔹 1. Basic function definition
def greet():
    """A simple function that prints a message."""
    print("Hello from a function!")

greet()


# 🔹 2. Function with parameters
def greet_user(name):
    """Takes an argument and prints a personalized greeting."""
    print(f"Hello, {name}!")

greet_user("Imaan")


# 🔹 3. Function with return value
def add(a, b):
    """Return the sum of two numbers."""
    return a + b

result = add(10, 5)
print("Sum =", result)


# 🔹 4. Function with multiple return values
def min_max(numbers):
    """Return both minimum and maximum values."""
    return min(numbers), max(numbers)

nums = [3, 7, 2, 9, 5]
low, high = min_max(nums)
print(f"Min: {low}, Max: {high}")


# 🔹 5. Default parameter values
def greet_with_default(name="Guest"):
    print(f"Welcome, {name}!")

greet_with_default()
greet_with_default("Imaan")


# 🔹 6. Positional vs Keyword arguments
def describe_person(name, age, city):
    print(f"{name} is {age} years old and lives in {city}.")

describe_person("Ali", 30, "Lahore")  # positional
describe_person(age=22, city="Karachi", name="Sara")  # keyword


# 🔹 7. *args (variable-length positional arguments)
def total_sum(*numbers):
    """Accepts any number of numeric arguments and returns their sum."""
    return sum(numbers)

print("Sum of many numbers:", total_sum(1, 2, 3, 4, 5))


# 🔹 8. **kwargs (variable-length keyword arguments)
def user_info(**details):
    """Accepts any keyword arguments."""
    for key, value in details.items():
        print(f"{key}: {value}")

user_info(name="Imaan", role="Developer", active=True)


# 🔹 9. Combining positional, *args, default, and **kwargs
def full_function(a, b=10, *args, **kwargs):
    print("a:", a)
    print("b:", b)
    print("args:", args)
    print("kwargs:", kwargs)

full_function(1, 2, 3, 4, x=5, y=6)


# 🔹 10. Scope: local, global, nonlocal
print("\n-- Scope demonstration --")

x = "global"

def outer():
    x = "outer variable"

    def inner():
        nonlocal x
        x = "inner modified"
        print("Inner x:", x)

    inner()
    print("Outer x:", x)

outer()
print("Global x:", x)

# Modifying global variable
count = 0

def increment():
    global count
    count += 1
    print("Count inside function:", count)

increment()
print("Count outside function:", count)


# 🔹 11. Lambda functions (anonymous functions)
print("\n-- Lambda functions --")

square = lambda x: x ** 2
print("Square of 5 =", square(5))

add_numbers = lambda a, b: a + b
print("Lambda sum =", add_numbers(3, 7))

# Using lambda in sorting
pairs = [(2, 'b'), (3, 'a'), (1, 'c')]
pairs.sort(key=lambda x: x[1])
print("Sorted by second item:", pairs)


# 🔹 12. Recursion (function calling itself)
print("\n-- Recursion example: factorial --")

def factorial(n):
    """Calculate factorial using recursion."""
    if n == 1:
        return 1
    return n * factorial(n - 1)

print("Factorial of 5 =", factorial(5))


# 🔹 13. Decorators (basic intro)
print("\n-- Decorators --")

def logger(func):
    """A simple decorator that logs before calling the function."""
    def wrapper(*args, **kwargs):
        print(f"[LOG] Calling {func.__name__} with {args} {kwargs}")
        result = func(*args, **kwargs)
        print(f"[LOG] {func.__name__} returned {result}")
        return result
    return wrapper

@logger
def multiply(a, b):
    return a * b

multiply(3, 4)


# 🔹 14. Docstrings and help()
print("\n-- Docstrings and help() --")
def example(a, b):
    """This function adds two numbers and returns the result."""
    return a + b

help(example)

print("\n✅ End of functions demonstration.")

