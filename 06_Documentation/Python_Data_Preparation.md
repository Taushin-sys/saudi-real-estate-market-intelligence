\# Python Data Preparation – Saudi Arabia Real Estate Analytics



\## 1. Project Overview



This project uses official real estate price index data published by the General Authority for Statistics (GASTAT), Saudi Arabia.



Python was used to inspect, clean, transform, and validate the original Excel dataset before loading the prepared data into MySQL and Power BI.



\*\*Dataset:\*\* Real Estate Price Index (REPI), Q2 2026  

\*\*Data source:\*\* General Authority for Statistics (GASTAT)  

\*\*Base year:\*\* 2023 = 100  

\*\*Coverage:\*\* 2021 to Q2 2026



\## 2. Tools and Libraries



\- Python 3.10

\- Pandas – data manipulation and cleaning

\- OpenPyXL – Excel file handling

\- MySQL – database storage and analysis

\- Power BI – dashboard development



\## 3. Data Inspection



The original GASTAT Excel workbook was inspected to understand its structure, columns, data types, reporting periods, and missing values.



The dataset contained two main analytical dimensions:



\- Property categories

\- Saudi Arabia's national and regional geographies



\## 4. Data Cleaning and Transformation



The following preparation steps were performed:



1\. Inspected the original Excel worksheets.

2\. Standardised the dataset structure and column names.

3\. Converted unavailable values represented by dashes into missing values.

4\. Separated quarterly observations from annual averages.

5\. Created a `Quarter\_Date` field for quarterly records.

6\. Exported the cleaned datasets into separate CSV files.



Annual averages were kept separate from quarterly observations to avoid mixing different reporting frequencies in time-series analysis.



\## 5. Prepared Datasets



| Dataset | Records |

|---|---:|

| Property Quarterly | 242 |

| Property Annual | 55 |

| Region Quarterly | 308 |

| Region Annual | 70 |

| \*\*Total\*\* | \*\*675\*\* |



\## 6. Data Validation



Validation checks were performed to confirm:



\- No duplicate records in the prepared datasets.

\- Index values were positive.

\- Year coverage was consistent from 2021 to 2026.

\- Quarterly and annual records were separated correctly.

\- Quarterly dates followed the correct calendar quarters.



The final prepared datasets contained 675 records across four CSV files.



\## 7. Output Files



The cleaned datasets were saved in the `02\_Cleaned\_Data` folder:



\- `Property\_Quarterly.csv`

\- `Property\_Annual.csv`

\- `Region\_Quarterly.csv`

\- `Region\_Annual.csv`



These files were subsequently imported into MySQL for SQL analysis and Power BI for dashboard development.



\## 8. Outcome



Python provided a repeatable data preparation workflow that transformed the original GASTAT Excel workbook into structured, validated datasets suitable for database analysis and business intelligence reporting.

