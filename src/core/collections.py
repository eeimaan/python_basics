
# -----------------------------------------
# collections.py
# Python Collection and Container Data Types
# -----------------------------------------
# Covers: list, tuple, range, set, frozenset, dict,
#         bytes, bytearray, memoryview, object, + special containers
# -----------------------------------------

print("\n=== Python Collections & Containers ===")

# 🔹 1. LIST
print("\n-- 1. list (Mutable Ordered Sequence) --")
lst = [1, "two", 3.0, True]
print("List:", lst)
lst.append("new item")
lst[0] = 99
print("Modified list:", lst)
print("Slice [1:3]:", lst[1:3])
print("List length:", len(lst))
print("List comprehension:", [x * 2 for x in [1, 2, 3]])

# Lists are mutable — changes reflect in-place
alias = lst
alias.append("alias test")
print("Alias reflects change:", alias)


# 🔹 2. TUPLE
print("\n-- 2. tuple (Immutable Ordered Sequence) --")
tup = (1, 2, "three", False)
print("Tuple:", tup)
print("tup[2] =", tup[2])
print("Length:", len(tup))
# tup[0] = 99  # ❌ TypeError


# 🔹 3. RANGE
print("\n-- 3. range (Immutable Sequence of Integers) --")
r = range(0, 10, 2)
print("range object:", r)
print("As list:", list(r))
print("Start:", r.start, "Stop:", r.stop, "Step:", r.step)


# 🔹 4. SET
print("\n-- 4. set (Mutable Unordered Collection, Unique Elements) --")
st = {1, 2, 3, 2, 1}
print("Set (duplicates removed):", st)
st.add(4)
st.discard(2)
print("After add/discard:", st)
print("Union:", st | {5, 6})
print("Intersection:", st & {3, 4, 5})
print("Difference:", st - {4})
print("Is subset?", {3, 4}.issubset(st))

# 🔹 5. FROZENSET
print("\n-- 5. frozenset (Immutable Set) --")
fs = frozenset([1, 2, 3, 2])
print("frozenset:", fs)
print("Can check membership:", 2 in fs)
# fs.add(4)  # ❌ AttributeError


# 🔹 6. DICTIONARY
print("\n-- 6. dict (Mutable Mapping Key:Value) --")
d = {"name": "Imaan", "age": 25, "skills": ["python", "java"]}
print("Dictionary:", d)
print("d['name']:", d["name"])
d["new_key"] = "value"
print("After adding:", d)
print("Keys:", list(d.keys()))
print("Values:", list(d.values()))
print("Items:", list(d.items()))
print("Iterate:")
for key, val in d.items():
    print(" ", key, "→", val)


# 🔹 7. BYTES
print("\n-- 7. bytes (Immutable Sequence of Bytes) --")
b = b"hello"
print("Bytes literal:", b)
print("Index 0 (as int):", b[0])
print("Sliced:", b[1:4])
# b[0] = 72  # ❌ TypeError


# 🔹 8. BYTEARRAY
print("\n-- 8. bytearray (Mutable Sequence of Bytes) --")
ba = bytearray(b)
print("Before modification:", ba)
ba[0] = ord('H')
print("After modification:", ba, "as bytes:", bytes(ba))
ba.extend(b" WORLD")
print("Extended bytearray:", ba)


# 🔹 9. MEMORYVIEW
print("\n-- 9. memoryview (View of bytes without copying) --")
mv = memoryview(b"Python")
print("Memoryview:", mv)
print("mv[0]:", mv[0])
print("Slice (mv[0:3]):", mv[0:3].tobytes())
# Efficient for working with large binary data without copying


# 🔹 10. OBJECT (Base Class)
print("\n-- 10. object (Base of All Classes) --")
class MyClass:
    pass

obj = MyClass()
print("Object instance:", obj)
print("Type:", type(obj))
print("Is instance of object?", isinstance(obj, object))
print("All classes inherit from 'object' implicitly.")


# 🔹 11. SPECIAL COLLECTIONS from 'collections' module
print("\n-- 11. Special Containers (collections module) --")
from collections import namedtuple, deque, Counter, defaultdict, OrderedDict, ChainMap

# namedtuple — immutable, lightweight class-like tuples
Point = namedtuple("Point", ["x", "y"])
p1 = Point(10, 20)
print("namedtuple Point:", p1, "| x:", p1.x, "| y:", p1.y)

# deque — double-ended queue
dq = deque(["a", "b", "c"])
dq.append("d")
dq.appendleft("z")
dq.pop()
dq.popleft()
print("Deque:", dq)

# Counter — frequency counter
cnt = Counter(["apple", "banana", "apple", "orange"])
print("Counter:", cnt)
print("Most common:", cnt.most_common(2))

# defaultdict — auto-initialized dict
dd = defaultdict(int)
dd["a"] += 1
dd["b"] += 5
print("Defaultdict:", dict(dd))

# OrderedDict — preserves insertion order (same as dict in 3.7+)
od = OrderedDict()
od["one"] = 1
od["two"] = 2
print("OrderedDict:", od)

# ChainMap — combines multiple dictionaries logically
dict1 = {"a": 1, "b": 2}
dict2 = {"b": 3, "c": 4}
cm = ChainMap(dict1, dict2)
print("ChainMap:", cm)
print("Access key 'b':", cm["b"])  # from first dict
print("Merged dict view:", dict(cm))

print("\n✅ End of collections demonstration.")

