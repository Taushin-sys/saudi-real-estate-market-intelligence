
import pandas as pd

# 1. Load the cleaned Excel workbook
file_path = r"C:\Users\mkhal\Desktop\Saudi_Real_Estate_Analytics\02_Cleaned_Data\GASTAT_REPI_Cleaned_Starter.xlsx"
# 2. Read the workbook
excel_file = pd.ExcelFile(file_path)

# 3. Display worksheet names
print("Available worksheets:")
print(excel_file.sheet_names)

# 4. Load the property type dataset
df = pd.read_excel(
    file_path,
    sheet_name="Index_By_Property_Type"
)

# 5. Display the first five records
print("\nFirst five records:")
print(df.head())

# 6. Display dataset dimensions
print("\nDataset shape:")
print(df.shape)

# 7. Display column information
print("\nColumn information:")
print(df.info())

# 8. Check missing values
print("\nMissing values:")
print(df.isnull().sum())


# -----------------------------------------
# 2. INSPECT REGIONAL REAL ESTATE DATA
# -----------------------------------------

df_region = pd.read_excel(
    file_path,
    sheet_name="Index_By_Region"
)

print("\n\n========== REGIONAL DATASET ==========")

print("\nFirst five records:")
print(df_region.head())

print("\nDataset shape:")
print(df_region.shape)

print("\nColumn information:")
df_region.info()

print("\nMissing values:")
print(df_region.isnull().sum())

print("\nAvailable regions:")
print(df_region["Geography"].unique())



# -----------------------------------------
# 3. DATA QUALITY CHECKS
# -----------------------------------------

print("\n\n========== DATA QUALITY CHECKS ==========")

# A. Check duplicate records

print("\n1. Duplicate records:")

property_duplicates = df.duplicated(
    subset=["Year", "Period", "Period_Type", "Property_Category"]
).sum()

region_duplicates = df_region.duplicated(
    subset=["Year", "Period", "Period_Type", "Geography"]
).sum()

print("Property dataset duplicates:", property_duplicates)
print("Regional dataset duplicates:", region_duplicates)


# B. Count unique property categories and regions

print("\n2. Unique categories and regions:")

print("Number of property categories:",
      df["Property_Category"].nunique())

print("Property categories:")
print(df["Property_Category"].unique())

print("\nNumber of geographical entries:",
      df_region["Geography"].nunique())

print("Geographical entries:")
print(df_region["Geography"].unique())


# C. Check the time period covered

print("\n3. Time coverage:")

print("First year:", df["Year"].min())
print("Last year:", df["Year"].max())

print("\nPeriod types:")
print(df["Period_Type"].value_counts())

print("\nAvailable periods:")
print(df["Period"].unique())


# D. Check whether the index column has invalid values

print("\n4. Index validation:")

print("Property index values less than or equal to zero:",
      (df["Index"] <= 0).sum())

print("Regional index values less than or equal to zero:",
      (df_region["Index"] <= 0).sum())


# E. Check missing values again

print("\n5. Missing values:")

print("\nProperty dataset:")
print(df.isnull().sum())

print("\nRegional dataset:")
print(df_region.isnull().sum())


# -----------------------------------------
# 4. INVESTIGATE MISSING VALUES
# -----------------------------------------

print("\n\n========== MISSING VALUE INVESTIGATION ==========")

# Property dataset
print("\n1. Property dataset: Missing values by period type")

print(
    df.groupby("Period_Type")[
        ["QoQ_Change_Pct", "YoY_Change_Pct"]
    ].agg(["count", lambda x: x.isnull().sum()])
)


# Regional dataset
print("\n2. Regional dataset: Missing values by period type")

print(
    df_region.groupby("Period_Type")[
        ["QoQ_Change_Pct", "YoY_Change_Pct"]
    ].agg(["count", lambda x: x.isnull().sum()])
)


# Check the number of records per period type
print("\n3. Property records by period type")

print(df["Period_Type"].value_counts())


print("\n4. Regional records by period type")

print(df_region["Period_Type"].value_counts())


# Check the latest available observations
print("\n5. Latest property observations")

latest_year = df["Year"].max()

print(
    df[
        (df["Year"] == latest_year) &
        (df["Period_Type"] == "Quarterly")
    ].tail(11)
)
