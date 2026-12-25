# Reverse String
# str = input("Enter input String value : ")
str = "Testing reversing the string"
print("".join(reversed(str)))

print()

print(str[::-1])

print()

rev_str = ""
i = len(str)-1
while i >= 0 :
    rev_str += str[i]
    i -= 1
    
print(rev_str)

