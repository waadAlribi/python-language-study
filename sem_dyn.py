# Dynamic semantic error: detected only when the line runs.
# TypeError: can only concatenate str (not "int") to str
score = "85" + 5
print(score)

# Fix (sem_fix.py):
# score = int("85") + 5
