#calculate this using SQL
#Now we'll write a query that automatically retrieves the earliest and latest observations and calculates the percentage change.

SELECT
    MIN(Quarter_Date) AS First_Quarter,
    MAX(Quarter_Date) AS Latest_Quarter,

    ROUND(
        (MAX(CASE
            WHEN Quarter_Date = (
                SELECT MIN(Quarter_Date)
                FROM region_quarterly
                WHERE Geography = 'Saudi Arabia'
            )
            THEN `Index`
        END)), 2
    ) AS First_Index,

    ROUND(MAX(`Index`), 2) AS Latest_Index,

    ROUND(
        MAX(`Index`) -
        MIN(CASE
            WHEN Quarter_Date = (
                SELECT MIN(Quarter_Date)
                FROM region_quarterly
                WHERE Geography = 'Saudi Arabia'
            )
            THEN `Index`
        END), 2
    ) AS Index_Point_Change,

    ROUND(
        (
            MAX(`Index`) /
            MIN(CASE
                WHEN Quarter_Date = (
                    SELECT MIN(Quarter_Date)
                    FROM region_quarterly
                    WHERE Geography = 'Saudi Arabia'
                )
                THEN `Index`
            END) - 1
        ) * 100, 2
    ) AS Overall_Change_Pct

FROM region_quarterly
WHERE Geography = 'Saudi Arabia';

#Saudi Arabia's national Real Estate Price Index increased from 81.37 in Q1 2021 to 106.34 in Q2 2026, representing a cumulative increase of 30.69%. In Q2 2026, the index recorded 3.00% quarter-on-quarter growth and 1.30% year-on-year growth.

#Question 2: Which property categories are performing best and worst in Saudi Arabia?
USE saudi_real_estate;

SELECT
    Property_Category,
    `Index`,
    QoQ_Change_Pct,
    YoY_Change_Pct
FROM property_quarterly
WHERE Year = 2026
  AND Period = 'Q2'
ORDER BY YoY_Change_Pct DESC;