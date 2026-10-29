# (a) Singular composite boolean expression
def is_leap(year):
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

# (b) Month duration handler
def days_in_month(month, year):
    if not (1 <= month <= 12):
        return None
    if month == 2:
        return 29 if is_leap(year) else 28
    elif month in (4, 6, 9, 11):
        return 30
    else:
        return 31

# (c) Specific target verification
print("--- Leap Status Evaluation ---")
# FIXED: Added the list [2000, 2024, 2100, 2400] after the 'in' keyword
for y in [2000 , 2024, 2100, 2400]:
    status = "leap" if is_leap(y) else "not leap"
    print(f"{y} {status}")

# Quick verify of part (b)
print(f"Feb 2024: {days_in_month(2, 2024)} | Feb 2026: {days_in_month(2, 2026)} | Apr: {days_in_month(4, 2026)} | month 13: {days_in_month(13, 2026)}")

# (d) Loop counter iteration
leap_count = 0
for year in range(2000, 2101):
    if is_leap(year):
        leap_count += 1
print(f"Leap years from 2000 to 2100: {leap_count}")
