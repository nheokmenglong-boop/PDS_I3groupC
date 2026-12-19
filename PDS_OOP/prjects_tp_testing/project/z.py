import math

# 1. Define the Standard Normal Cumulative Distribution Function (CDF)
# This calculates the area to the left of a given Z-score without any external libraries.
def standard_normal_cdf(z):
    return 0.5 * (1.0 + math.erf(z / math.sqrt(2.0)))

# 2. Set the table ranges
# Rows go from 0.0 to 3.5 (tenths place)
# Columns go from 0.00 to 0.09 (hundredths place)
rows = [i / 10.0 for i in range(0, 36)]
columns = [j / 100.0 for j in range(0, 10)]

# 3. Create the table header string
header = f"{'Z':>5} " + " ".join(f".{j:02d}".rjust(7) for j in range(0, 10))

# 4. Generate the full table grid
table_lines = [header]

for r in rows:
    # Start the row with the Z tenths value (e.g., 0.0, 1.4)
    row_str = f"{r:>5.1f} "
    
    for c in columns:
        z_score = r + c
        probability = standard_normal_cdf(z_score)
        
        # Format the probability area to 4 decimal places
        row_str += f"{probability:>7.4f} "
        
    table_lines.append(row_str)

# 5. Print the complete table to your console
print("\n".join(table_lines))

# 6. Optional: Save the table directly to a text file
# with open("z_table_positive.txt", "w", encoding="utf-8") as f:
#     f.write("\n".join(table_lines))
