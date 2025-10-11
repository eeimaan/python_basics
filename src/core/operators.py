# ------------------------------------------
# operators.py
# Learn all Python operators with examples
# ------------------------------------------

# In Python, operators are symbols or keywords used to perform operations on values and variables.

# 🔹 1. Arithmetic Operators
print("\n=== 1. Arithmetic Operators ===")
a, b = 10, 3

print("Addition (+):", a + b)
print("Subtraction (-):", a - b)
print("Multiplication (*):", a * b)
print("Division (/):", a / b)        # returns float always
print("Floor Division (//):", a // b) # discards decimal part
print("Modulus (%):", a % b)          # remainder
print("Exponent (**):", a ** b)       # power (a^b)

# Example: precedence order
print("a + b * 2 =", a + b * 2)
print("(a + b) * 2 =", (a + b) * 2)


# 🔹 2. Comparison (Relational) Operators
print("\n=== 2. Comparison Operators ===")
x, y = 5, 10
print("x == y:", x == y)
print("x != y:", x != y)
print("x > y:", x > y)
print("x < y:", x < y)
print("x >= y:", x >= y)
print("x <= y:", x <= y)

# Comparison chaining
print("1 < 2 < 3:", 1 < 2 < 3)
print("1 < 3 < 2:", 1 < 3 < 2)


# 🔹 3. Assignment Operators
print("\n=== 3. Assignment Operators ===")
num = 5
print("Initial num:", num)

num += 3   # num = num + 3
print("After += :", num)

num -= 2
print("After -= :", num)

num *= 4
print("After *= :", num)

num /= 3
print("After /= :", num)

num //= 2
print("After //= :", num)

num %= 3
print("After %= :", num)

num **= 2
print("After **= :", num)


# 🔹 4. Logical Operators
print("\n=== 4. Logical Operators ===")
p, q = True, False
print("p and q:", p and q)
print("p or q:", p or q)
print("not p:", not p)

# Truthy / Falsy evaluation
print("0 or 5:", 0 or 5)   # returns 5 because 0 is falsy
print("5 and 0:", 5 and 0) # returns 0 because 0 is falsy
print("5 and 6:", 5 and 6) # returns 6 (last truthy)


# 🔹 5. Bitwise Operators (operate on bits)
print("\n=== 5. Bitwise Operators ===")
a, b = 5, 3  # 5 = 101, 3 = 011

print("a & b (AND):", a & b)   # 101 & 011 = 001 (1)
print("a | b (OR):", a | b)    # 101 | 011 = 111 (7)
print("a ^ b (XOR):", a ^ b)   # 101 ^ 011 = 110 (6)
print("~a (NOT):", ~a)         # invert bits (two’s complement)
print("a << 1 (Left shift):", a << 1)  # shift bits left (multiply by 2)
print("a >> 1 (Right shift):", a >> 1) # shift bits right (divide by 2)


# 🔹 6. Identity Operators
print("\n=== 6. Identity Operators ===")
x = [1, 2, 3]
y = x
z = [1, 2, 3]

print("x is y:", x is y)       # same object
print("x is z:", x is z)       # different object with same content
print("x == z:", x == z)       # same value
print("x is not z:", x is not z)

# id() shows memory identity
print("id(x):", id(x), "id(y):", id(y), "id(z):", id(z))


# 🔹 7. Membership Operators
print("\n=== 7. Membership Operators ===")
nums = [1, 2, 3, 4, 5]
print("3 in nums:", 3 in nums)
print("6 in nums:", 6 in nums)
print("2 not in nums:", 2 not in nums)


# 🔹 8. Ternary (Conditional Expression)
print("\n=== 8. Ternary Operator ===")
age = 20
status = "Adult" if age >= 18 else "Minor"
print("status:", status)


# 🔹 9. Operator Precedence Example
print("\n=== 9. Operator Precedence Example ===")
expr1 = 2 + 3 * 4      # * has higher precedence
expr2 = (2 + 3) * 4    # parentheses change order
expr3 = 2 ** 3 ** 2    # ** is right-associative (3**2 first)
print("2 + 3 * 4 =", expr1)
print("(2 + 3) * 4 =", expr2)
print("2 ** 3 ** 2 =", expr3)


# 🔹 10. Special Operator: walrus (:=)
print("\n=== 10. Walrus Operator (Python 3.8+) ===")
# Allows assignment inside expressions
if (n := len([1, 2, 3, 4])) > 3:
    print(f"List has {n} items (using walrus operator)")

# Using in while loops
data = [5, 4, 3, 2, 1]
while (item := data.pop()) != 3:
    print("Popped:", item)
print("Stopped at:", item)


# 🔹 11. Custom Operators via Magic Methods (for curiosity)
print("\n=== 11. Custom Operators (Magic Methods) ===")
class Vector:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __repr__(self):
        return f"Vector({self.x}, {self.y})"

v1 = Vector(2, 3)
v2 = Vector(4, 5)
print("v1 + v2 =", v1 + v2)

print("\n✅ End of operators demonstration.")
