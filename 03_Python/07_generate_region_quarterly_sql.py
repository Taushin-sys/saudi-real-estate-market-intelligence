
import pandas as pd
from pathlib import Path

# Locate project folder
project_folder = Path(__file__).resolve().parent.parent

# Input and output files
csv_file = project_folder / "02_Cleaned_Data" / "Region_Quarterly.csv"
output_file = project_folder / "02_Cleaned_Data" / "Insert_Region_Quarterly.sql"

# Read CSV
df = pd.read_csv(csv_file)

print("CSV records found:", len(df))
print("CSV columns:", list(df.columns))

# Expected columns
columns = [
    "Year",
    "Period",
    "Period_Type",
    "Geography",
    "Index",
    "QoQ_Change_Pct",
    "YoY_Change_Pct",
    "Index_Base",
    "Quarter_Date"
]

# Convert Python values into SQL values
def sql_value(value):
    if pd.isna(value):
        return "NULL"
    if isinstance(value, str):
        return "'" + value.replace("'", "''") + "'"
    return str(value)

# Generate SQL file
with open(output_file, "w", encoding="utf-8") as file:
    file.write("USE saudi_real_estate;\n\n")

    for _, row in df.iterrows():
        values = ", ".join(sql_value(row[column]) for column in columns)

        file.write(
            f"INSERT INTO region_quarterly "
            f"({', '.join('`' + c + '`' for c in columns)}) "
            f"VALUES ({values});\n"
        )

print("SQL records prepared:", len(df))
print("SQL file created:", output_file)
