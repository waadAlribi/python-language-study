"""Section 3: Semantics."""


# ============================================================
# 3.4 Trace of a short program
# ============================================================
total = 0
for s in [80, 90]:
    total = total + s
avg = total / 2
print("total =", total, "avg =", avg)

# ============================================================
# 3.5 Scope, parameter passing and evaluation order
# ============================================================
count = 10
def bad():
    count = count + 1
    return count
def add_item(items, extra):
    items.append(extra)      # mutates the caller's list
    extra = "changed"        # rebinding only changes the local name
lst = [1, 2]
add_item(lst, 3)
print(lst)
def show(n):
    print("arg", n)
    return n
r = show(1) + show(2) * show(3)
print(r)
try:
    bad()
except UnboundLocalError as e:
    print("UnboundLocalError:", e)

# ============================================================
# 3.4 Axiomatic view with assert (the last assert fails on purpose)
# ============================================================
x = 1
y = 2
z = x + y
assert z == 3            # {x = 1}  y = 2; z = x + y  {z = 3}
print("postcondition holds: z =", z)
assert z == 4, "postcondition violated"
