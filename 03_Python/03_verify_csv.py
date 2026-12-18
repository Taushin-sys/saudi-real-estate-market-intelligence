
import pandas as pd
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent

csv_file = (
    project_folder
    / "02_Cleaned_Data"
    / "Property_Quarterly.csv"
)

df = pd.read_csv(csv_file)

print("CSV shape:", df.shape)

print("\nEarliest year:", df["Year"].min())
print("Latest year:", df["Year"].max())

print("\nRecords by year:")
print(df.groupby("Year").size())

print("\nFirst 15 records:")
print(df.head(15).to_string(index=False))
