\# Saudi Arabia Real Estate Market Intelligence Dashboard



A data analytics and business intelligence project analysing Saudi Arabia's real estate price index using Python, MySQL and Power BI.


\## Executive Summary

This project analyses Saudi Arabia’s Real Estate Price Index (REPI) using publicly available GASTAT data, with Python, MySQL and Power BI.

Key Findings – Q2 2026

1. Riyadh recorded the highest regional index at 115.98, while Al Baha recorded the lowest at 77.91, highlighting differences in regional property-market performance.
2. Saudi Arabia’s overall real estate price index reached 106.34, increasing by 3.00% quarter-on-quarter and 1.30% year-on-year.
3. Property segments showed different performance patterns. Agricultural and agricultural land recorded the strongest year-on-year growth at 11.30%, while villas recorded a decline of 9.70%.

What This Means for Real Estate Stakeholders

* Developers: Regional and property-type differences can help inform market research and development planning.
* Investors: Comparing property segments and regional trends can support further investment research.
* Business analysts: Tracking quarterly and annual movements helps identify changing market patterns and areas requiring closer attention.

Note: The Real Estate Price Index measures price movements, not absolute property values, rental yields or investment returns.



\## Project Overview



How has Saudi Arabia's real estate market changed over time Which property categories are showing the strongest growth, and how does performance differ across regions



This project explores these questions using official Real Estate Price Index (REPI) data published by the General Authority for Statistics (GASTAT), Saudi Arabia.



I built an end-to-end data analytics workflow, starting with raw Excel data, preparing and validating the datasets using Python, analysing market trends with SQL, and developing an interactive Power BI dashboard to communicate the findings.



The analysis covers quarterly and annual data from 2021 to Q2 2026, with a focus on national trends, property categories and regional performance.



\## Dashboard Preview



![Saudi Arabia Real Estate Market Intelligence Dashboard](05_PowerBI/Saudi_Real_Estate_Market_Intelligence.png)



\## Technology Stack



&#x20;Technology  Application 

\------

&#x20;Python  Data inspection, cleaning and transformation 

&#x20;Pandas  Data manipulation and preparation 

&#x20;OpenPyXL  Excel workbook processing 

&#x20;MySQL  Database design, storage and querying 

&#x20;SQL  Market trend analysis and performance comparisons 

&#x20;Power BI  Interactive dashboard and data visualization 

&#x20;Microsoft Excel  Source data inspection and preparation 



\## Data Source



Publisher General Authority for Statistics (GASTAT), Saudi Arabia  

Dataset Real Estate Price Index (REPI), Q2 2026  

Coverage 2021 – Q2 2026  

Index Base Year 2023 = 100



The dataset includes

\- 11 property categories.

\- 13 Saudi administrative regions.

\- National-level real estate price index data.

\- Quarterly observations and annual averages.



Note REPI is a price index, not a record of actual property transaction prices in Saudi Riyals. An index value of 100 represents the base-year level.



\## Project Workflow



\### 1. Data Inspection and Preparation – Python



Used Python, Pandas and OpenPyXL to inspect the original GASTAT workbook and prepare the data for analysis.



Key tasks

\- Examined worksheet structures, columns and data types.

\- Handled unavailable values represented by dashes.

\- Separated quarterly observations from annual averages.

\- Created a `Quarter\_Date` field for time-series analysis.

\- Exported four structured CSV datasets.

\- Checked duplicate records, missing values and index validity.



\### 2. Database Development and Analysis – MySQL



Created a MySQL database named `saudi\_real\_estate` and organised the prepared data into four tables.



&#x20;Database table  Records 

\------

&#x20;property\_quarterly  242 

&#x20;property\_annual  55 

&#x20;region\_quarterly  308 

&#x20;region\_annual  70 

&#x20;Total  675 



Used SQL queries, aggregate functions, filtering, grouping, sorting and date-based analysis to investigate market performance.



\### 3. Business Intelligence Dashboard – Power BI



Developed an interactive dashboard to present the key findings through



\- National real estate price index KPIs.

\- Historical national index trend.

\- Property category performance comparison.

\- Regional index comparison.

\- Regional year-on-year growth analysis.

\- Year and quarter slicers for exploring different reporting periods.



\## Key Findings – Q2 2026



\### National Market Performance



\- National real estate price index 106.34

\- Quarter-on-quarter growth +3.00%

\- Year-on-year growth +1.30%

\- Increase from Q1 2021 to Q2 2026 approximately 30.69%



\### Property Category Performance



&#x20;Property category  Index  YoY change 

\---------

&#x20;Agricultural  114.23  +11.30% 

&#x20;Agricultural Land  114.23  +11.30% 

&#x20;Residential Plot  107.65  +6.30% 

&#x20;Residential  104.25  +2.60% 

&#x20;Villa  94.89  -9.70% 



Agricultural categories recorded the strongest annual growth, while villas experienced the steepest annual decline.



\### Regional Performance



\- Highest regional index Riyadh – 115.98

\- Lowest regional index Al Baha – 77.91

\- Strongest annual regional growth Al Jouf – +10.40%

\- Weakest annual regional growth Hail – -10.10%



Only 4 of the 13 administrative regions recorded positive year-on-year growth in Q2 2026.



\### Property Segment Trends



From Q1 2021 to Q2 2026



&#x20;Segment  Cumulative index increase 

\------

&#x20;Agricultural  +35.36% 

&#x20;Commercial  +35.12% 

&#x20;Residential  +29.05% 



These results show that long-term index growth and recent annual performance can differ, particularly in the commercial segment.



\## Repository Structure



```text

Saudi\_Real\_Estate\_Analytics

│

├── 01\_Raw\_Data

│

├── 02\_Cleaned\_Data

│   ├── Property\_Quarterly.csv

│   ├── Property\_Annual.csv

│   ├── Region\_Quarterly.csv

│   └── Region\_Annual.csv

│

├── 03\_Python

│   └── Data inspection, preparation and SQL generation scripts

│

├── 04\_SQL

│   └── Database creation, validation and analysis queries

│

├── 05\_PowerBI

│   ├── Saudi\_Real\_Estate\_Market\_Intelligence.pbix

│   ├── Saudi\_Real\_Estate\_Market\_Intelligence.pdf

│   └── Saudi\_Real\_Estate\_Market\_Intelligence.png

│

├── 06\_Documentation

│   ├── Python\_Data\_Preparation.md

│   └── SQL\_Analysis.md

│

└── README.md

```



\## Project Outcomes



Through this project, I worked across the complete data analytics workflow



\- Prepared and validated structured datasets using Python.

\- Designed a relational database in MySQL.

\- Used SQL to investigate national, regional and property-level trends.

\- Built an interactive Power BI dashboard with KPIs, time-series analysis and comparison visuals.

\- Translated statistical findings into clear, business-oriented insights.



The project strengthened my practical experience in Data Analytics, SQL, Python, Business Intelligence, Power BI and Data Visualization, with a specific focus on real estate market intelligence.



\## Author



Sayed Taushin



Real Estate Data \& BI Analyst  Power BI  SQL  Python



[LinkedIn](https://www.linkedin.com/in/sayed-taushin/) · [GitHub](https://github.com/Taushin-sys)
