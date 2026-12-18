
import pandas as pd
from pathlib import Path

# -----------------------------------------
# 1. DEFINE PROJECT PATHS
# -----------------------------------------

project_folder = Path(__file__).resolve().parent.parent

input_file = (
    project_folder
    / "02_Cleaned_Data"
    / "GASTAT_REPI_Cleaned_Starter.xlsx"
)

output_folder = project_folder / "02_Cleaned_Data"

# -----------------------------------------
# 2. LOAD BOTH DATASETS
# -----------------------------------------

df_property = pd.read_excel(
    input_file,
    sheet_name="Index_By_Property_Type"
)

df_region = pd.read_excel(
    input_file,
    sheet_name="Index_By_Region"
)

# -----------------------------------------
# 3. SEPARATE QUARTERLY AND ANNUAL DATA
# -----------------------------------------

property_quarterly = df_property[
    df_property["Period_Type"] == "Quarterly"
].copy()

property_annual = df_property[
    df_property["Period_Type"] == "Annual Average"
].copy()

region_quarterly = df_region[
    df_region["Period_Type"] == "Quarterly"
].copy()

region_annual = df_region[
    df_region["Period_Type"] == "Annual Average"
].copy()

# -----------------------------------------
# 4. CREATE QUARTERLY DATE COLUMN
# -----------------------------------------

quarter_months = {
    "Q1": 1,
    "Q2": 4,
    "Q3": 7,
    "Q4": 10
}

for dataset in [property_quarterly, region_quarterly]:

    dataset["Month"] = dataset["Period"].map(quarter_months)

    dataset["Quarter_Date"] = pd.to_datetime(
        dict(
            year=dataset["Year"],
            month=dataset["Month"],
            day=1
        )
    )

    dataset.drop(columns=["Month"], inplace=True)

# -----------------------------------------
# 5. SORT DATA CHRONOLOGICALLY
# -----------------------------------------

property_quarterly = property_quarterly.sort_values(
    ["Quarter_Date", "Property_Category"]
)

region_quarterly = region_quarterly.sort_values(
    ["Quarter_Date", "Geography"]
)

property_annual = property_annual.sort_values(
    ["Year", "Property_Category"]
)

region_annual = region_annual.sort_values(
    ["Year", "Geography"]
)

# -----------------------------------------
# 6. EXPORT PREPARED DATASETS
# -----------------------------------------

property_quarterly.to_csv(
    output_folder / "Property_Quarterly.csv",
    index=False
)

property_annual.to_csv(
    output_folder / "Property_Annual.csv",
    index=False
)

region_quarterly.to_csv(
    output_folder / "Region_Quarterly.csv",
    index=False
)

region_annual.to_csv(
    output_folder / "Region_Annual.csv",
    index=False
)

# -----------------------------------------
# 7. VERIFY EXPORTED DATASETS
# -----------------------------------------

print("\n========== PREPARATION RESULTS ==========")

print("Property quarterly:", property_quarterly.shape)
print("Property annual:", property_annual.shape)

print("Regional quarterly:", region_quarterly.shape)
print("Regional annual:", region_annual.shape)

print("\nLatest quarterly property observations:")

print(
    property_quarterly[
        property_quarterly["Year"] == 2026
    ].tail(11)
)

print("\nFiles successfully exported to:", output_folder)
