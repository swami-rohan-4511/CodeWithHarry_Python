str= "Rohan" 

# Slicing

print(str[0:3])  # Output: Roh
print(str[1:4])  # Output: oha
print(str[2:])   # Output: han
print(str[:3])   # Output: Roh
print(str[1:])   # Output: ohan
print(str[:])    # Output: Rohan
print(str[-1])   # Output: n
print(str[-2])   # Output: a]
print(str[-3:])  # Output: han
print(str[-4:-1])  # Output: Roh 

print("\n")
print("\n")
print("\n")
print("\n")

# String function

length=len(str);
print(str.capitalize())
print(str.upper())
print(str.lower())
print(str.title())
print(str.swapcase())
print(str.strip())
print(str.replace("Rohan", "John"))
print(str.split(" "))
print(str.join(["Hello", "World"]))

print("\n")
print("\n")
print("\n")
print("\n")

# Escape Sequences
print("Hello\nWorld")  # Newline
print("Hello\tWorld")  # Tab
print("Hello\\World")  # Backslash
print("Hello\'World")  # Single Quote
print("Hello\"World")  # Double Quote