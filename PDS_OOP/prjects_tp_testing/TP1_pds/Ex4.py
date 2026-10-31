# (b) Function 
def safe_int(text):
    try:
        # strip spaces, convert to float to handle decimals, then convert to int
        return int(float(text.strip()))
    except ValueError:
        return None

# Test the function with the sample data
for sample in ["42", " -8 ", "3.9", "abc", ""]: 
    print(repr(sample), "->", safe_int(sample))

# (c) Summing Two User inputs 
# Ask the user for two numbers
input1 = input("Enter the first number: ")
input2 = input("Enter the second number: ")

# Convert using the safe_int function
num1 = safe_int(input1)
num2 = safe_int(input2)

# Check if both conversions were successful
if num1 is not None and num2 is not None:
    total_sum = num1 + num2
    print(f"The sum of the numbers is: {total_sum}")
else:
    print("Oops! One or both of your inputs were not valid numbers. Please try again.")
