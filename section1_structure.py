"""Section 1: Language background and program structure."""


# ============================================================
# 1.1 Functions as values (functional style)
# ============================================================
double = lambda x: x * 2
print(list(map(double, [1, 2, 3])))
def apply(f, v):
    return f(v)
print(apply(double, 21))

# ============================================================
# 1.2 Hybrid implementation: Python compiles to bytecode
# ============================================================
import dis
def add(a, b):
    return a + b
dis.dis(add)

# ============================================================
# 1.3 Entry point: __name__ is '__main__' only when run directly
# ============================================================
print("module name:", __name__)
if __name__ == "__main__":
    print("running as the main program")
