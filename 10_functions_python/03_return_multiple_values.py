# ============================================================
# Topic: Function Returning Multiple Values
# Concept: Tuple Packing and Unpacking
# ============================================================


def sum_sub(a, b):
    sum = a + b
    sub = a - b
    return sum, sub


x, y = sum_sub(100, 50)

print("The Sum is :", x)
# Output: The Sum is : 150

print("The Subtraction is :", y)
# Output: The Subtraction is : 50


# ============================================================
# Important Notes
# ============================================================

# 1. Python functions can return multiple values.
# 2. Multiple returned values are automatically packed into a tuple.
# 3. Tuple unpacking assigns returned values to separate variables.
# 4. x receives the first value (150).
# 5. y receives the second value (50).
# 6. The number of unpacking variables must match the returned values.
