# Variables and basic data types in Python
# -----------------------------------------

# In Python, variables are simply names that reference values (objects).
# You do not need to declare a type — the runtime tracks the type of the object.
# -----------------------------------------


# Summary print
print("\nSummary of variable types in Python.")
print("int, float, complex, bool, NoneType, str")

# -----------------------------------------

# 1. Numeric Types
print("\n-- Numeric Types --")
x_int = 42
y_int = -100
x_float = 3.14159
y_float = -0.5
z_complex = 2 + 3j
w_complex = complex(5, -1)

print("x_int:", x_int, type(x_int))
print("y_int:", y_int, type(y_int))
print("x_float:", x_float, type(x_float))
print("y_float:", y_float, type(y_float))
print("z_complex:", z_complex, type(z_complex))
print("w_complex:", w_complex, type(w_complex))

# 2. Boolean Type
print("\n-- Boolean Type --")
flag_true = True
flag_false = False
print("flag_true:", flag_true, "type:", type(flag_true))
print("flag_false:", flag_false, "type:", type(flag_false))
print("True == 1:", True == 1)
print("False == 0:", False == 0)
print("True + 1 =", True + 1)
print("False * 10 =", False * 10)

# 3. NoneType
print("\n-- NoneType --")
nothing = None
print("nothing:", nothing, "type:", type(nothing))

# 4. Strings (str)
print("\n-- Strings (str) --")
s1 = "Hello, Python!"
s2 = 'Single quotes are fine'
s3 = """Triple quotes
allow multiline strings."""
print(s1)
print(s2)
print(s3)
print("s1[0] =", s1[0], "| s1[1:5] =", s1[1:5])

# 5. Dynamic Typing
print("\n-- Dynamic Typing --")
var = 10
print("var =", var, "type:", type(var))
var = "Now a string"
print("var =", var, "type:", type(var))
var = [1, 2, 3]
print("var =", var, "type:", type(var))

# 6. Type Conversion (Casting)
print("\n-- Type Conversion / Casting --")
i = 5
f = float(i)
s = str(i)
b = bool(i)
print("Converted values:", f, type(f), s, type(s), b, type(b))

# 7. Type Checking
print("\n-- Type Checking --")
print("Is 3 an int?", isinstance(3, int))
print("Is 'hello' a str?", isinstance("hello", str))

# 8. Error and Special Cases
print("\n-- Edge Cases --")
try:
    x = 1 / 0
except ZeroDivisionError as e:
    print("Error dividing by zero:", e)

big = 10 ** 50
print("Big int:", big)
print("0.1 + 0.2 =", 0.1 + 0.2, "<-- floating rounding issue")

print("\n✅ End of variables demonstration.")
