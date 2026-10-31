# (a) Flexible arguments with positional packing (*args) and default values
def describe(*numbers, decimals=2, label="Data"):
    if not numbers:
        print(f"{label}: no values")
        return None
    
    count = len(numbers)
    minimum = min(numbers)
    maximum = max(numbers)
    mean = round(sum(numbers) / count, decimals)
    
    print(f"{label}: n={count} min={minimum} max={maximum} mean={mean}")
    return (count, minimum, maximum, mean)

# (b) Keyword argument packing (**kwargs) to build HTML strings
def make_tag(text, **style):
    # Formats each key-value pair as key="value"
    attributes = " ".join([f'{k}="{v}"' for k, v in style.items()])
    if attributes:
        return f"<span {attributes}>{text}</span>"
    return f"<span>{text}</span>"

# (c) Concise one-liner functions using Lambda expressions
square = lambda x: x ** 2
is_adult = lambda age: age >= 18


# ==========================================
# TEST RUN (Matches the problem description)
# ==========================================
print("EXPECTED OUTPUT")
describe(12, 7, 30, 4)
describe(3.14159, 2.71828, decimals=3, label="Constants")
describe()
print(make_tag("Hello", color="red", size=14))
print(square(9), is_adult(17), is_adult(21))
