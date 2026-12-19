"""Section 2: Syntax."""


# ============================================================
# 2.1 Tokens, identifiers and keywords
# ============================================================
import io, tokenize
src = "x = y + 5\n"
for t in tokenize.generate_tokens(io.StringIO(src).readline):
    if t.type in (tokenize.NEWLINE, tokenize.ENDMARKER):
        continue
    print(tokenize.tok_name[t.type], repr(t.string))

import keyword
for name in ("score", "_total", "total2", "2total", "my-var", "if"):
    print(f"{name!r:10} identifier syntax: {name.isidentifier()}  reserved word: {keyword.iskeyword(name)}")

import keyword
print(keyword.kwlist)

# ============================================================
# 2.2 Precedence and associativity
# ============================================================
print(3 + 4 * 5)        # precedence
print(10 - 5 - 2)       # left associative
a = b = 5               # chained assignment
print(a, b)
print(2 ** 3 ** 2)      # right associative

# ============================================================
# 2.3 Dangling else: indentation decides
# ============================================================
def f(a, b):
    if a:
        if b:
            return "inner if true"
        else:
            return "else belongs to the inner if"
    return "outer if false"

def g(a, b):
    if a:
        if b:
            return "inner if true"
    else:
        return "else belongs to the outer if"
    return "outer true, inner false"

print(f(True, False))
print(g(False, True))
print(g(True, False))
