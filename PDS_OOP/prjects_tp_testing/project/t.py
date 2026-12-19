try:
    import numpy as np  # type: ignore
    import pandas as pd  # type: ignore
    from scipy import stats  # type: ignore
except ImportError as exc:
    raise SystemExit(
        "This script requires numpy, pandas, and scipy. "
        "Install them with: pip install numpy pandas scipy"
    ) from exc

# 1. Define the ranges
# Degrees of freedom from 1 to 100
df_range = np.arange(1, 101)
confidence_levels = np.arange(1, 100)  # [1, 2, 3, ..., 99]

# 2. Initialize a dictionary to store our table data
# Map the MultiIndex tuple to its corresponding t-values array
table_data = {}

# 3. Calculate critical values and keys for each confidence level
for cl in confidence_levels:
    cl_decimal = cl / 100.0

    # Calculate exact tail alpha regions
    two_tail_alpha = 1.0 - cl_decimal
    one_tail_alpha = two_tail_alpha / 2.0

    # Calculate cumulative left area needed by scipy's ppf function
    left_tail_area = (1 + cl_decimal) / 2

    # Compute the critical t-values array for df 1 to 100
    t_values = stats.t.ppf(left_tail_area, df=df_range)

    # Format the hierarchical row headers to standard statistical layouts
    cl_label = f"{cl}%"
    one_tail_label = f"{one_tail_alpha:.3f}"
    two_tail_label = f"{two_tail_alpha:.2f}"

    # Group them as a tuple key
    table_data[(cl_label, one_tail_label, two_tail_label)] = t_values

# 4. Convert to a Pandas DataFrame with explicit column layer labels
columns_multiindex = pd.MultiIndex.from_tuples(
    table_data.keys(),
    names=["Confidence Level", "One-Tail Area (α)", "Two-Tail Area"],
)

# Build the grid structure and transpose so df forms the vertical index rows
t_table = pd.DataFrame(list(table_data.values()), index=columns_multiindex).T
t_table.index = df_range
t_table.index.name = "df"

# 5. Display a clean terminal preview of df 1-20 across standard levels (90%-99%)
print("--- T-Distribution Complete Hierarchical Table Preview ---")
preview_cols = [f"{i}%" for i in range(90, 100)]

# Use .isin() on the level values to safely extract a slice of multiple columns
mask = t_table.columns.get_level_values("Confidence Level").isin(preview_cols)
sub_table = t_table.loc[:, mask]

print(sub_table.head(20).round(4))

# 6. Save the entire massive 100x99 table to a spreadsheet CSV file
# t_table.round(4).to_csv("t_distribution_hierarchical_table.csv")
