\# SQL Analysis – Saudi Arabia Real Estate Market Intelligence



\## 1. Project Overview



SQL was used to analyse the cleaned Saudi Real Estate Price Index (REPI) dataset published by the General Authority for Statistics (GASTAT).



The objective was to identify national market trends, property category performance, regional differences, and quarterly and annual growth patterns.



\*\*Database:\*\* `saudi\_real\_estate`  

\*\*Database tool:\*\* MySQL Workbench  

\*\*Data source:\*\* GASTAT – Real Estate Price Index, Q2 2026  

\*\*Index base year:\*\* 2023 = 100



\## 2. Database Structure



Four tables were created to store the prepared datasets:



| Table | Records | Description |

|---|---:|---|

| property\_quarterly | 242 | Quarterly property category indices |

| property\_annual | 55 | Annual property category averages |

| region\_quarterly | 308 | Quarterly national and regional indices |

| region\_annual | 70 | Annual national and regional averages |

| \*\*Total\*\* | \*\*675\*\* | |



Primary keys, unique constraints and appropriate data types were used to structure the database.



\## 3. SQL Analysis and Business Questions



\### Analysis 1 – National Real Estate Market Trend



\*\*Business question:\*\* How has the Saudi Arabian real estate price index changed over time?



The national index was analysed from Q1 2021 to Q2 2026.



Key findings:

\- Q1 2021 index: 81.37

\- Q2 2026 index: 106.34

\- Absolute increase: 24.97 index points

\- Cumulative increase: approximately 30.69%

\- Latest quarterly growth: 3.00%

\- Latest annual growth: 1.30%



\*\*Insight:\*\* The national real estate price index increased over the analysed period, although the rate of change varied across quarters.



\### Analysis 2 – Property Category Performance



\*\*Business question:\*\* Which property categories performed best and worst in Q2 2026?



The latest index values and quarterly and annual percentage changes were compared across 11 property categories.



Key findings:

\- Agricultural and Agricultural Land recorded the highest annual growth at 11.30%.

\- Residential Plot recorded annual growth of 6.30%.

\- Residential property recorded annual growth of 2.60%.

\- Villa recorded the weakest annual performance at -9.70%.



\*\*Insight:\*\* Property category performance varied considerably. Agricultural categories showed strong annual growth, while villas experienced a notable decline.



\### Analysis 3 – Regional Real Estate Performance



\*\*Business question:\*\* Which Saudi regions recorded the highest and lowest real estate price index values?



Regional index values for Q2 2026 were compared.



Key findings:

\- Highest index: Riyadh – 115.98

\- Lowest index: Al Baha – 77.91



\*\*Insight:\*\* The regional index comparison highlights considerable differences in real estate price index levels across Saudi Arabia.



\### Analysis 4 – Regional Growth Analysis



\*\*Business question:\*\* Which regions experienced the strongest and weakest annual growth?



The latest year-on-year and quarter-on-quarter changes were compared across the 13 administrative regions, excluding the national total.



Key findings:

\- Al Jouf recorded the highest annual growth at 10.40%.

\- Northern Borders recorded annual growth of 4.60%.

\- Riyadh recorded annual growth of 4.20%.

\- Hail recorded the weakest annual performance at -10.10%.

\- 4 of the 13 regions recorded positive annual growth, while 9 recorded negative growth.



\*\*Insight:\*\* Regional growth was uneven, with most regions recording negative annual changes in Q2 2026.



\### Analysis 5 – Property Segment Trends



\*\*Business question:\*\* How have residential, commercial and agricultural property indices changed over time?



The three major property segments were compared from Q1 2021 to Q2 2026.



Key findings:



| Property segment | Q1 2021 | Q2 2026 | Cumulative change |

|---|---:|---:|---:|

| Agricultural | 84.39 | 114.23 | +35.36% |

| Commercial | 82.86 | 111.96 | +35.12% |

| Residential | 80.78 | 104.25 | +29.05% |



Latest annual growth:

\- Agricultural: +11.30%

\- Commercial: -3.20%

\- Residential: +2.60%



\*\*Insight:\*\* Agricultural and commercial indices recorded the strongest cumulative increases over the analysed period, although commercial property experienced a recent annual decline.



\### Analysis 6 – Top and Bottom Performers



\*\*Business question

