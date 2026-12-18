
import pandas as pd
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent

csv_file = (
    project_folder
    / "02_Cleaned_Data"
    / "Property_Quarterly_2021_Missing.csv"
)

output_file = (
    project_folder
    / "02_Cleaned_Data"
    / "Insert_Property_2021.sql"
)

df = pd.read_csv(csv_file)

columns = [
    "Year",
    "Period",
    "Period_Type",
    "Property_Category",
    "Index",
    "QoQ_Change_Pct",
    "YoY_Change_Pct",
    "Index_Base",
    "Quarter_Date"
]

def sql_value(value):
    if pd.isna(value):
        return "NULL"

    if isinstance(value, str):
        return "'" + value.replace("'", "''") + "'"

    return str(value)

with open(output_file, "w", encoding="utf-8") as file:

    file.write("USE saudi_real_estate;\n\n")

    for _, row in df.iterrows():

        values = ", ".join(
            sql_value(row[column])
            for column in columns
        )

        file.write(
            f"INSERT INTO property_quarterly "
            f"({', '.join('`' + c + '`' for c in columns)}) "
            f"VALUES ({values});\n"
        )

print("Records prepared:", len(df))
print("SQL file created:", output_file)
