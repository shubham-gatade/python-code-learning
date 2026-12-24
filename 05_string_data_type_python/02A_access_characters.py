# ============================================================
# Program: String Traversal in Forward and Backward Direction
# Topic: While Loop, String Indexing, Negative Indexing
# ============================================================

s = "Learning Python is very easy !!!"

n = len(s)  # Total number of characters
i = 0  # Starting index

# ------------------------------------------------------------
# 1. Forward Direction Using Positive Indexing
# ------------------------------------------------------------

print("Forward direction")

while i < n:
    print(s[i], end=" ")
    i += 1

# Expected Output:
# L e a r n i n g   P y t h o n   i s   v e r y   e a s y   ! ! !


# ------------------------------------------------------------
# 2. Backward Direction Using Negative Indexing
# ------------------------------------------------------------

print("\nBackward direction")

i = -1  # Start from the last character

while i >= -n:
    print(s[i], end=" ")
    i = i - 1

# Expected Output:
# ! ! !   y s a e   y r e v   s i   n o h t y P   g n i n r a e L


# ------------------------------------------------------------
# 3. Forward Direction Using For Loop
# ------------------------------------------------------------

print("\nForward using for loop")

for char in s:
    print(char, end=" ")

# Expected Output:
# L e a r n i n g   P y t h o n   i s   v e r y   e a s y   ! ! !


# ------------------------------------------------------------
# 4. Backward Direction Using Slicing
# ------------------------------------------------------------

print("\nBackward using slicing")

print(s[::-1])

# Expected Output:
# !!! ysae yrev si nohtyP gninraeL


# ------------------------------------------------------------
# 5. Backward Direction Using reversed()
# ------------------------------------------------------------

print("\nBackward using reversed()")

for char in reversed(s):
    print(char, end=" ")

# Expected Output:
# ! ! !   y s a e   y r e v   s i   n o h t y P   g n i n r a e L


# ============================================================
# IMPORTANT NOTES
# ============================================================

# len(s)       -> Returns the number of characters
# s[0]         -> First character
# s[-1]        -> Last character
# s[::-1]      -> Reverses the string
# reversed(s)  -> Returns a reverse iterator
# end=' '      -> Prints characters separated by spaces
# i += 1       -> Increment index
# i -= 1       -> Decrement index

# Positive indexing starts from 0.
# Negative indexing starts from -1.
# Strings are immutable in Python.
# ============================================================
