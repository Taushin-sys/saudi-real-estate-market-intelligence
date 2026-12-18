
import pandas as pd
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent

csv_file = (
    project_folder
    / "02_Cleaned_Data"
    / "Property_Quarterly.csv"
)

df = pd.read_csv(csv_file)

# Select only the missing year
missing_2021 = df[df["Year"] == 2021].copy()

# Export the 2021 records
output_file = (
    project_folder
    / "02_Cleaned_Data"
    / "Property_Quarterly_2021_Missing.csv"
)

missing_2021.to_csv(output_file, index=False)

print("Records selected:", len(missing_2021))
print("Years included:", missing_2021["Year"].unique())
print("Output file:", output_file)
