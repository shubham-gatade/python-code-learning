# ============================================================
# Topic: Variable-Length Arguments (*args)
# Concept: Accepting Multiple Positional Arguments
# ============================================================


def sum(*n):
    total = 0

    for n1 in n:
        total = total + n1

    print("The Sum = ", total)


sum()
# Output: The Sum =  0

sum(10)
# Output: The Sum =  10

sum(10, 20)
# Output: The Sum =  30

sum(10, 20, 30, 40)
# Output: The Sum =  100


# ============================================================
# IMPORTANT NOTES
# ============================================================

# 1. *n accepts zero or more positional arguments.
# 2. All positional arguments are packed into a tuple.
# 3. The tuple can be accessed using the variable n.
# 4. The * symbol is required for variable-length arguments.
# 5. The name 'args' is a convention, not a requirement.
# 6. Avoid naming your function 'sum' because Python
#    already provides a built-in sum() function.
# ============================================================
