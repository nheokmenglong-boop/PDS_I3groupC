def celsius_to_fahrenheit(c, round_to=1):
    f = c * 9 / 5 + 32
    return round(f, round_to)

def fahrenheit_to_celsius(f, round_to=1):
    c = (f - 32) * 5 / 9
    return round(c, round_to)

# (a) Generate Table
print("  °C |  °F")
print("-----+-------")
for c in range(0, 101, 20):
    f_val = celsius_to_fahrenheit(c)
    print(f"{c:4d} | {f_val:5.1f}")

# (b) Convert normal body temp
print(f"98.6 °F = {fahrenheit_to_celsius(98.6)} °C")

# (c) Convert 37 °C back and forth
f_37 = celsius_to_fahrenheit(37)
c_back = fahrenheit_to_celsius(f_37)
print(f"37 °C -> {f_37} °F -> {c_back} °C. (Yes, we get 37.0 back)")

# (d) Call with custom round_to
print(f"Precision call (round_to=3): {fahrenheit_to_celsius(98.6, round_to=3)}")
