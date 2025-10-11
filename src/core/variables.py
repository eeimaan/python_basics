# Variables and basic data types in Python
# -----------------------------------------

# In Python, variables are simply names that reference values (objects).
# You do not need to declare a type — the runtime tracks the type of the object.
# -----------------------------------------


# Summary print
print("\nSummary of variable types in Python.")
print("int, float, complex, bool, NoneType, str, list, tuple, range, set, frozenset, dict, bytes, bytearray, memoryview, object")


# 1. Numeric types
## int — integer numbers 
x_int: int = 42
y_int = -100
print("x_int =", x_int, "type:", type(x_int))
print("y_int =", y_int, "type:", type(y_int))


## float — floating-point (double precision)
x_float = 3.14159
y_float = -0.5
print("x_float =", x_float, "type:", type(x_float))



## complex — complex numbers with real and imaginary parts
z = 2 + 3j
w = complex(5, -1)
print("z =", z, "type:", type(z))
print("w =", w, "type:", type(w))

# 2. Boolean type
flag_true: bool = True
flag_false = False
print("flag_true:", flag_true, "type:", type(flag_true))
print("flag_false:", flag_false, "type:", type(flag_false))
# Note: bool is a subclass of int (True == 1, False == 0)
print("True + 1 =", True + 1)   # output 2
print("False * 10 =", False * 10)  # output 0


# 3. None (NoneType)
nothing = None
print("nothing:", nothing, "type:", type(nothing))


# 4. Strings (str) — immutable sequences of Unicode characters
s1 = "Hello, Python!"
s2 = 'Single quotes are ok too'
s3 = """Triple quotes
allow multiline strings"""
print(s1, type(s1))
print(s3)
# indexing and slicing
print("s1[0] =", s1[0], "s1[1:5] =", s1[1:5])

# 5. Sequences: list, tuple, range
## list — mutable ordered collection
lst = [1, "two", 3.0, True]
print("lst:", lst, "type:", type(lst))
lst.append("new item")
print("After append:", lst)

## tuple — immutable ordered collection
tup = (1, 2, "three", False)
print("tup:", tup, "type:", type(tup), "tup[2]:", tup[2])
# Error: tuple has no attribute 'append'

## range — immutable sequence of integers (often for loops)
r = range(0, 10, 2)  # start=0, stop=10 (exclusive), step=2
print("range r:", r, "list(r):", list(r))

# 6. Sets: set and frozenset
## set — unordered collection of unique elements, mutable
st = {1, 2, 3, 2, 1}
print("st (duplicates removed):", st, "type:", type(st))
st.add(4)
st.discard(2)
print("st after add/discard:", st)

## frozenset — immutable set
fs = frozenset([1, 2, 3, 2])
print("fs:", fs, "type:", type(fs))
# fs.add(4)  # AttributeError — can't change frozenset



# 7. Mappings: dict
d = {
    "name": "Imaan",
    "age": 25,
    "skills": ["python", "java"]
}
print("d:", d, "type:", type(d))
print("d['name']:", d["name"])
d["new_key"] = "new_value"
print("After adding new_key:", d)

# 8. Binary / bytes types: bytes, bytearray, memoryview
b = b"hello"  # immutable sequence of bytes
print("b:", b, "type:", type(b))
ba = bytearray(b)  # mutable version
print("ba before:", ba)
ba[0] = ord('H')
print("ba after modification:", ba)
mv = memoryview(b)  # view over bytes without copying
print("memoryview:", mv, type(mv), "mv[1] =", mv[1])

# 9. The base class ’object’ and other types
class MyClass:
    pass

obj = MyClass()
print("obj is instance of:", obj, "type:", type(obj))

# 10. Dynamic typing and reassignment
var = 10
print("var =", var, "type:", type(var))
var = "now a string"
print("var =", var, "type:", type(var))
var = [1, 2, 3]
print("var =", var, "type:", type(var))

# 11. Type conversion / casting (explicit)
i = 5
f = float(i)
s = str(i)
b_true = bool(i)
print("Converted:", f, type(f), s, type(s), b_true, type(b_true))

# 12. Checking type / isinstance
print("Is 3 an int?", isinstance(3, int))
print("Is 'hello' a str?", isinstance("hello", str))
print("Is lst a list or tuple?", isinstance(lst, (list, tuple)))

# 13. Some caveats / corner cases
# - Division / zero:
try:
    x = 1 / 0
except ZeroDivisionError as e:
    print("Error dividing by zero:", e)

# - Very large ints (Python supports arbitrarily large integers)
big = 10 ** 100
print("big int:", big)

# - Floating rounding issues
print("0.1 + 0.2 =", 0.1 + 0.2)  # you may get 0.30000000000000004



