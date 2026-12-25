def wish(name="Guest"):
    print("Hello", name, "Good Morning")


wish("Shubham")
wish()

# ============================================================
# Topic: Default Arguments in Python Functions
# ============================================================


# ------------------------------------------------------------
# Example 1: Both arguments have default values (VALID)
# ------------------------------------------------------------


def wish(name="Guest", msg="Good Morning"):
    print(f"Hello {name}, {msg}")


wish()
# Output: Hello Guest, Good Morning

wish("Shubham")
# Output: Hello Shubham, Good Morning

wish("Shubham", "Good Evening")
# Output: Hello Shubham, Good Evening

wish(msg="Good Night")
# Output: Hello Guest, Good Night


# ------------------------------------------------------------
# Example 2: Required argument followed by default (VALID)
# ------------------------------------------------------------


def greet(name, msg="Good Morning"):
    print(f"Hello {name}, {msg}")


greet("Shubham")
# Output: Hello Shubham, Good Morning

greet("Shubham", "Good Afternoon")
# Output: Hello Shubham, Good Afternoon

greet(name="Shubham", msg="Good Night")
# Output: Hello Shubham, Good Night


# ------------------------------------------------------------
# Example 3: Default argument before required (INVALID)
# ------------------------------------------------------------

# def wish(name="Guest", msg):
#     print(name, msg)

# SyntaxError: non-default argument follows default argument


# ------------------------------------------------------------
# Example 4: Correct version of Example 3
# ------------------------------------------------------------


def display(msg, name="Guest"):
    print(f"Hello {name}, {msg}")


display("Good Morning")
# Output: Hello Guest, Good Morning

display("Good Evening", "Shubham")
# Output: Hello Shubham, Good Evening


# ============================================================
# IMPORTANT NOTES
# ============================================================

# 1. Default arguments are optional during function calls.
#
# 2. Required arguments must be supplied.
#
# 3. Non-default parameters must appear before default
#    parameters in the same positional parameter section.
#
# 4. Default values are used when arguments are omitted.
#
# 5. You can override default values by passing arguments.
#
# 6. Keyword arguments allow specifying values by name.
#
# 7. Avoid mutable default arguments like [] and {}.
# ============================================================
