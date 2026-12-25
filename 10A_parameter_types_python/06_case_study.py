# ============================================================
# Topic: Function Arguments - Complete Case Study
# ============================================================


def f(arg1, arg2, arg3=4, arg4=8):
    print(arg1, arg2, arg3, arg4)


# ------------------------------------------------------------
# CASE 1: Only required arguments
# ------------------------------------------------------------

f(3, 2)
# Output: 3 2 4 8


# ------------------------------------------------------------
# CASE 2: Three positional arguments
# ------------------------------------------------------------

f(10, 20, 30)
# Output: 10 20 30 8


# ------------------------------------------------------------
# CASE 3: All positional arguments
# ------------------------------------------------------------

f(10, 20, 30, 40)
# Output: 10 20 30 40


# ------------------------------------------------------------
# CASE 4: Positional + keyword arguments
# ------------------------------------------------------------

f(25, 50, arg4=100)
# Output: 25 50 4 100


# ------------------------------------------------------------
# CASE 5: All keyword arguments
# ------------------------------------------------------------

f(arg1=10, arg2=20, arg3=30, arg4=40)
# Output: 10 20 30 40


# ------------------------------------------------------------
# CASE 6: Keyword arguments in different order
# ------------------------------------------------------------

f(arg4=40, arg2=20, arg1=10, arg3=30)
# Output: 10 20 30 40


# ------------------------------------------------------------
# CASE 7: Override only arg3
# ------------------------------------------------------------

f(10, 20, arg3=100)
# Output: 10 20 100 8


# ------------------------------------------------------------
# CASE 8: Override only arg4
# ------------------------------------------------------------

f(10, 20, arg4=200)
# Output: 10 20 4 200


# ============================================================
# INVALID CASES
# Uncomment one at a time to observe the errors.
# ============================================================


# CASE 9: Missing required arguments

# f()
# TypeError: missing 2 required positional arguments


# CASE 10: Only one argument

# f(10)
# TypeError: missing 1 required positional argument


# CASE 11: Too many positional arguments

# f(10, 20, 30, 40, 50)
# TypeError: takes from 2 to 4 positional arguments
# but 5 were given


# CASE 12: Duplicate argument value

# f(10, 20, arg1=30)
# TypeError: got multiple values for argument 'arg1'


# CASE 13: Unknown keyword argument

# f(10, 20, arg5=50)
# TypeError: got an unexpected keyword argument 'arg5'


# CASE 14: Positional argument after keyword argument

# f(arg1=10, 20)
# SyntaxError: positional argument follows keyword argument


# ============================================================
# IMPORTANT NOTES
# ============================================================

# 1. Required arguments must be supplied.
# 2. Default arguments are optional.
# 3. Positional arguments are assigned based on position.
# 4. Keyword arguments are assigned based on parameter name.
# 5. Keyword arguments can be supplied in any order.
# 6. Default values can be overridden.
# 7. The same parameter cannot receive multiple values.
# 8. Unknown keyword arguments raise TypeError.
# ============================================================
