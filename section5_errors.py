"""Section 5: Exception and error handling."""


# ============================================================
# 5.2 Raising, catching and binding exceptions
# ============================================================
class InvalidScoreError(ValueError):
    pass

def risky(kind):
    if kind == "custom":
        raise InvalidScoreError("bad score")      # user-defined exception
    if kind == "predefined":
        raise KeyError("missing")                 # predefined exception raised explicitly
    if kind == "system":
        return 1 / 0                              # detected by the system

try:
    risky("custom")
except ValueError as e:                           # handler names an ancestor class
    print("caught by the ValueError handler:", type(e).__name__, "|", e)
for k in ("predefined", "system"):
    try:
        risky(k)
    except (KeyError, ZeroDivisionError) as e:
        print(k, "->", type(e).__name__, "|", e)
try:
    print("before the failure")
    int("x")
    print("never printed")
except ValueError:
    print("handler finished")
print("execution continues after the try statement")

# ============================================================
# 5.3 / 5.4 Handled failures: invalid input and missing file
# ============================================================
try:
    n = int(input("Age: "))
    print(n)
except ValueError:
    print("Please enter a whole number.")
try:
    with open("missing.txt") as f:
        print(f.read())
except FileNotFoundError:
    print("File missing: using defaults.")

# ============================================================
# 5.5 Cleanup, custom exception and propagation
# ============================================================
with open("log.txt", "w") as f:
    f.write("line 1\n")
    print("inside with, closed =", f.closed)
print("after with, closed =", f.closed)
f2 = open("log.txt")
try:
    data = f2.read()
    raise RuntimeError("simulated failure")
except RuntimeError as e:
    print("caught:", e)
finally:
    f2.close()
    print("finally ran, closed =", f2.closed)
class GradeError(Exception):
    pass
try:
    raise GradeError("custom")
except GradeError as e:
    print("custom exception:", e, isinstance(e, Exception))
def inner(): return 1 / 0
def outer(): return inner()
try:
    outer()
except ZeroDivisionError as e:
    print("propagated from inner() to outer() to caller:", e)
