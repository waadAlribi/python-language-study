"""Section 4: Data types and the type system."""


# ============================================================
# 4.1 Enumeration and subrange alternatives
# ============================================================
from enum import Enum
class Light(Enum):
    RED = 1
    AMBER = 2
    GREEN = 3
print(Light.RED, Light(2).name, [l.name for l in Light])
try:
    Light(99)
except ValueError as e:
    print("ValueError:", e)

def make_score(v):            # subrange 0..100 emulated by a check
    if not 0 <= v <= 100:
        raise ValueError(f"{v} is outside 0..100")
    return v
print(make_score(100))
try:
    make_score(101)
except ValueError as e:
    print("ValueError:", e)

# ============================================================
# 4.3 Strings and lists: mutability
# ============================================================
s = "grade"
try:
    s[0] = "G"
except TypeError as e:
    print("TypeError:", e)
t = s + "s"
print(s, t)
lst = [1, 2, 3]
lst.append(4)
lst.pop()
lst.pop()
print(lst, len(lst))
big = 2 ** 100
print(big, type(big).__name__)

# ============================================================
# 4.4 Conversion, collections, references
# ============================================================
print(int("42") + 1)             # explicit conversion
print(3 + 2.5, type(3 + 2.5))    # implicit conversion int -> float
print(True + 1)                  # bool is a subclass of int
try:
    int("4.5")
except ValueError as e:
    print("ValueError:", e)
x = 5
print(type(x).__name__)
x = "five"                       # dynamic typing: same name, new type
print(type(x).__name__)
nums = [10, 20, 30]
nums.append(40)
print(nums, len(nums), nums[-1])
try:
    nums[10]
except IndexError as e:
    print("IndexError:", e)
t = (1, 2)
try:
    t[0] = 9
except TypeError as e:
    print("TypeError:", e)
a = [1, 2]
b = a                            # reference, not a copy
b.append(3)
print(a, a is b)
d = {"Ali": [80, 90]}
d["Sara"] = [70]
print(d, d.get("Omar", "missing"))
from dataclasses import dataclass
@dataclass
class P:
    name: str
    gpa: float
print(P("Ali", 3.5))
print("5" * 3, 7 // 2, 7 / 2)
