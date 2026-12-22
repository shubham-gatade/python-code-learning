# Default behavior (sep=" ")
print("2026", "12", "22")
# Output: 2026 12 22

# Custom separator (dashes for a date)
print("2026", "12", "22", sep="-")
# Output: 2026-12-22

# Removing spaces completely (empty string)
print("user", "@", "example.com", sep="")
# Output: user@example.com

# Printing each item on a new line
print("Line 1", "Line 2", "Line 3", sep="\n")
# Output:
# Line 1
# Line 2
# Line 3

fruits = ["apple", "banana", "cherry"]

# Without unpacking (sep is ignored because there is only 1 argument)
print(fruits, sep=", ")
# Output: ['apple', 'banana', 'cherry']

# With unpacking (each item becomes a separate argument)
print(*fruits, sep=", ")
# Output: apple, banana, cherry
