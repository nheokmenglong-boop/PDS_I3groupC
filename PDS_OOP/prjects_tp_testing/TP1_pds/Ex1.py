# Variables definition
name = "Sok Dara"
age = 20
major = "Data Science"
gpa = 3.67
is_scholar = True

# (a) Print the profile card
print("================================")
print(f"Name    : {name}")
print(f"Age     : {age}")
print(f"Major   : {major}")
print(f"GPA     : {gpa:.2f}")
print(f"Scholar : {is_scholar}")
print("================================")

# (b) Print values and their type names
print(f"'{name}' -> {type(name).__name__}")
print(f"{age} -> {type(age).__name__}")
print(f"'{major}' -> {type(major).__name__}")
print(f"{gpa:.2f} -> {type(gpa).__name__}")
print(f"{is_scholar} -> {type(is_scholar).__name__}")

# (c) Re-assigning age to a string
age = "20"
print(f"\nAfter re-assignment, type(age) -> {type(age).__name__}")
