# ============================================================
# PYTHON SYS MODULE - COMPLETE STUDY
# ============================================================

import sys
import os
import traceback


def section(title):
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)


# ============================================================
# EXAMPLE 1: PYTHON VERSION
# ============================================================

section("1. PYTHON VERSION")

print(sys.version)

# Displays Python version and build information.


# ============================================================
# EXAMPLE 2: VERSION INFORMATION
# ============================================================

section("2. VERSION INFO")

print(sys.version_info)

print("Major:", sys.version_info.major)
print("Minor:", sys.version_info.minor)
print("Micro:", sys.version_info.micro)

# Useful for checking Python version compatibility.


# ============================================================
# EXAMPLE 3: PYTHON EXECUTABLE LOCATION
# ============================================================

section("3. PYTHON EXECUTABLE")

print(sys.executable)

# Displays the Python interpreter executable path.
#
# Example on Windows:
# C:\Python315\python.exe
#
# Actual output depends on your installation.


# ============================================================
# EXAMPLE 4: OPERATING SYSTEM
# ============================================================

section("4. OPERATING SYSTEM")

print(sys.platform)

# Common values:
# win32  -> Windows
# linux  -> Linux
# darwin -> macOS

# On 64-bit Windows, sys.platform is normally "win32".


# ============================================================
# EXAMPLE 5: COMMAND-LINE ARGUMENTS
# ============================================================

section("5. COMMAND-LINE ARGUMENTS")

print(sys.argv)

print("Number of arguments:", len(sys.argv))

# sys.argv[0] contains the script name.
# sys.argv[1:] contains additional arguments.
#
# Example command:
# python sys_module_complete.py Java Python AWS
#
# Example output:
# ['sys_module_complete.py', 'Java', 'Python', 'AWS']


# ============================================================
# EXAMPLE 6: PROCESS COMMAND-LINE ARGUMENTS
# ============================================================

section("6. PROCESS COMMAND-LINE ARGUMENTS")

if len(sys.argv) > 1:
    print("Arguments provided:")

    for index, argument in enumerate(sys.argv[1:], start=1):
        print(index, argument)
else:
    print("No additional arguments provided.")


# ============================================================
# EXAMPLE 7: MODULE SEARCH PATH
# ============================================================

section("7. MODULE SEARCH PATH")

for path in sys.path:
    print(path)

# Python searches these locations when importing modules.


# ============================================================
# EXAMPLE 8: ADD CUSTOM MODULE PATH
# ============================================================

section("8. CUSTOM MODULE PATH")

custom_path = os.path.abspath("my_modules")

# Demonstration only:
# sys.path.append(custom_path)

print("Custom path:", custom_path)

# Prefer proper Python packages for production applications.
# Avoid adding untrusted directories to sys.path.


# ============================================================
# EXAMPLE 9: LOADED MODULES
# ============================================================

section("9. LOADED MODULES")

print("sys loaded:", "sys" in sys.modules)
print("os loaded:", "os" in sys.modules)

print("Total loaded modules:", len(sys.modules))

# sys.modules is a dictionary of loaded modules.


# ============================================================
# EXAMPLE 10: CHECK WHETHER MODULE IS LOADED
# ============================================================

section("10. MODULE CHECK")

module_name = "json"

if module_name in sys.modules:
    print(module_name, "is already loaded")
else:
    print(module_name, "is not currently loaded")


# ============================================================
# EXAMPLE 11: OBJECT MEMORY SIZE
# ============================================================

section("11. GET OBJECT SIZE")

a = 10
b = 1000000
c = "Python"
d = [10, 20, 30]
e = (10, 20, 30)

print("Integer:", sys.getsizeof(a))
print("Large Integer:", sys.getsizeof(b))
print("String:", sys.getsizeof(c))
print("List:", sys.getsizeof(d))
print("Tuple:", sys.getsizeof(e))

# Results depend on Python implementation and platform.
#
# IMPORTANT:
# getsizeof() reports the object's shallow size.
# It does not recursively include referenced objects.


# ============================================================
# EXAMPLE 12: LIST VS TUPLE MEMORY
# ============================================================

section("12. LIST VS TUPLE MEMORY")

numbers_list = [10, 20, 30, 40, 50]
numbers_tuple = (10, 20, 30, 40, 50)

print("List size:", sys.getsizeof(numbers_list))
print("Tuple size:", sys.getsizeof(numbers_tuple))

# Compare the memory footprint of the containers.


# ============================================================
# EXAMPLE 13: OBJECT REFERENCE COUNT
# ============================================================

section("13. REFERENCE COUNT")


class Employee:
    pass


e1 = Employee()

print("Initial count:", sys.getrefcount(e1))

e2 = e1
e3 = e1

print("After references:", sys.getrefcount(e1))

# getrefcount() itself temporarily adds a reference.
# This function is CPython-specific.


# ============================================================
# EXAMPLE 14: REFERENCE COUNT AFTER DELETION
# ============================================================

section("14. REFERENCE COUNT AFTER DELETION")

del e2
del e3

print("Reference count:", sys.getrefcount(e1))

# del removes variable bindings.
# It does not necessarily destroy an object immediately.


# ============================================================
# EXAMPLE 15: RECURSION LIMIT
# ============================================================

section("15. RECURSION LIMIT")

print(sys.getrecursionlimit())

# Displays the interpreter recursion limit.
# The exact value depends on the interpreter configuration.


# ============================================================
# EXAMPLE 16: SET RECURSION LIMIT
# ============================================================

section("16. SET RECURSION LIMIT")

original_limit = sys.getrecursionlimit()

print("Original limit:", original_limit)

# Example:
# sys.setrecursionlimit(2000)
#
# CAUTION:
# Setting an excessively high limit can crash Python.
# We do not modify it in this demonstration.


# ============================================================
# EXAMPLE 17: MAXIMUM INTEGER INDEX SIZE
# ============================================================

section("17. MAXSIZE")

print(sys.maxsize)

# Usually:
# 9223372036854775807 on 64-bit builds.
#
# This is not the maximum Python integer value.
# Python integers can grow beyond sys.maxsize.


# ============================================================
# EXAMPLE 18: FLOAT INFORMATION
# ============================================================

section("18. FLOAT INFORMATION")

print(sys.float_info)

print("Maximum finite float:", sys.float_info.max)
print("Minimum positive normalized float:", sys.float_info.min)
print("Float epsilon:", sys.float_info.epsilon)

# Useful for understanding floating-point precision.


# ============================================================
# EXAMPLE 19: INTEGER INFORMATION
# ============================================================

section("19. INTEGER INFORMATION")

print(sys.int_info)

# Contains information about Python integer representation.


# ============================================================
# EXAMPLE 20: STANDARD OUTPUT
# ============================================================

section("20. STANDARD OUTPUT")

sys.stdout.write("Hello from stdout\n")

print("Hello from print()")

# print() normally writes to sys.stdout.


# ============================================================
# EXAMPLE 21: STANDARD ERROR
# ============================================================

section("21. STANDARD ERROR")

sys.stderr.write("Example diagnostic message\n")

# stderr is used for errors and diagnostics.
# It is separate from stdout.


# ============================================================
# EXAMPLE 22: STANDARD INPUT
# ============================================================

section("22. STANDARD INPUT")

# Uncomment to test interactive input:
#
# name = sys.stdin.readline().strip()
# print("Name:", name)

print("sys.stdin is available for reading input.")

# input() normally reads from standard input.


# ============================================================
# EXAMPLE 23: FLUSH OUTPUT
# ============================================================

section("23. FLUSH OUTPUT")

sys.stdout.write("Flushing output...\n")
sys.stdout.flush()

# flush() requests that buffered output be written.


# ============================================================
# EXAMPLE 24: EXIT STATUS
# ============================================================

section("24. EXIT STATUS")

# sys.exit(0) -> Successful termination
# sys.exit(1) -> Nonzero exit status

print("Exit demonstration skipped.")

# Uncomment only when you want to stop the program:
#
# sys.exit(0)


# ============================================================
# EXAMPLE 25: HANDLE SYSTEMEXIT
# ============================================================

section("25. SYSTEMEXIT EXCEPTION")

try:
    sys.exit(5)
except SystemExit as error:
    print("Caught SystemExit:", error.code)

# sys.exit() raises SystemExit.
# Catching it prevents termination here.


# ============================================================
# EXAMPLE 26: EXCEPTION INFORMATION
# ============================================================

section("26. EXCEPTION INFORMATION")

try:
    result = 10 / 0
except ZeroDivisionError:
    exception_type, exception_value, tb = sys.exc_info()

    print("Type:", exception_type)
    print("Value:", exception_value)
    print("Traceback available:", tb is not None)

# sys.exc_info() returns:
# (exception_type, exception_value, traceback)


# ============================================================
# EXAMPLE 27: CURRENT EXCEPTION
# ============================================================

section("27. CURRENT EXCEPTION")

try:
    int("abc")
except ValueError:
    if hasattr(sys, "exception"):
        print("Current exception:", sys.exception())

# sys.exception() is available from Python 3.11.


# ============================================================
# EXAMPLE 28: FORMAT TRACEBACK
# ============================================================

section("28. FORMAT TRACEBACK")

try:
    value = 10 / 0
except ZeroDivisionError:
    formatted = traceback.format_exc()
    print(formatted)

# traceback is a separate standard-library module.


# ============================================================
# EXAMPLE 29: BYTE ORDER
# ============================================================

section("29. BYTE ORDER")

print(sys.byteorder)

# little -> Little-endian
# big    -> Big-endian


# ============================================================
# EXAMPLE 30: DEFAULT ENCODING
# ============================================================

section("30. DEFAULT ENCODING")

print(sys.getdefaultencoding())

# Usually utf-8 in modern Python.


# ============================================================
# EXAMPLE 31: FILESYSTEM ENCODING
# ============================================================

section("31. FILESYSTEM ENCODING")

print(sys.getfilesystemencoding())

# Encoding used for filesystem-related conversions.


# ============================================================
# EXAMPLE 32: INTERPRETER IMPLEMENTATION
# ============================================================

section("32. PYTHON IMPLEMENTATION")

print(sys.implementation.name)
print(sys.implementation.version)

# Example:
# cpython


# ============================================================
# EXAMPLE 33: VIRTUAL ENVIRONMENT DETECTION
# ============================================================

section("33. VIRTUAL ENVIRONMENT")

print("Current prefix:", sys.prefix)
print("Base prefix:", sys.base_prefix)

if sys.prefix != sys.base_prefix:
    print("Virtual environment is active.")
else:
    print("No standard venv detected.")

# Useful when troubleshooting VS Code environments.


# ============================================================
# EXAMPLE 34: INTERPRETER FLAGS
# ============================================================

section("34. INTERPRETER FLAGS")

print(sys.flags)

# Contains interpreter startup flags.
#
# Examples:
# -O  -> Optimization
# -B  -> Do not write bytecode files
# -I  -> Isolated mode


# ============================================================
# EXAMPLE 35: PLATFORM-SPECIFIC LOGIC
# ============================================================

section("35. PLATFORM-SPECIFIC LOGIC")

if sys.platform == "win32":
    print("Running on Windows")
elif sys.platform == "linux":
    print("Running on Linux")
elif sys.platform == "darwin":
    print("Running on macOS")
else:
    print("Other platform:", sys.platform)


# ============================================================
# IMPORTANT INTERVIEW POINTS
# ============================================================

# 1. sys is part of Python's standard library.
# 2. sys.version returns Python version information.
# 3. sys.version_info provides structured version data.
# 4. sys.executable gives the interpreter path.
# 5. sys.argv contains command-line arguments.
# 6. sys.argv[0] is normally the script name.
# 7. sys.path contains module search locations.
# 8. sys.modules tracks loaded modules.
# 9. sys.getsizeof() returns shallow object size.
# 10. sys.getrefcount() is CPython-specific.
# 11. sys.getrecursionlimit() returns recursion limit.
# 12. sys.setrecursionlimit() changes recursion limit.
# 13. sys.maxsize is not the maximum Python integer.
# 14. sys.float_info describes floating-point properties.
# 15. sys.stdin is standard input.
# 16. sys.stdout is standard output.
# 17. sys.stderr is standard error.
# 18. sys.exit() raises SystemExit.
# 19. sys.exc_info() provides exception information.
# 20. sys.exception() returns the active exception.
# 21. sys.byteorder identifies byte ordering.
# 22. sys.platform identifies the platform.
# 23. sys.prefix helps locate the active environment.
# 24. sys.flags contains interpreter flags.
# 25. sys.implementation identifies Python implementation.
