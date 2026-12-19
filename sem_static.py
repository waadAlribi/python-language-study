# Static semantic error: return outside a function.
# Detected before any code runs: SyntaxError: 'return' outside function
def f():
    pass
return 5
