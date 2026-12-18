#6: Top and bottom performing property categories and regions in Q2 2026.
USE saudi_real_estate;

SELECT
    Property_Category,
    `Index`,
    QoQ_Change_Pct,
    YoY_Change_Pct
FROM property_quarterly
WHERE Year = 2026
  AND Period = 'Q2'
ORDER BY YoY_Change_Pct DESC
LIMIT 5;

SELECT
    Property_Category,
    `Index`,
    QoQ_Change_Pct,
    YoY_Change_Pct
FROM property_quarterly
WHERE Year = 2026
  AND Period = 'Q2'
ORDER BY YoY_Change_Pct ASC
LIMIT 5;

USE saudi_real_estate;

SELECT
    Geography,
    `Index`,
    QoQ_Change_Pct,
    YoY_Change_Pct
FROM region_quarterly
WHERE Year = 2026
  AND Period = 'Q2'
  AND Geography <> 'Saudi Arabia'
ORDER BY YoY_Change_Pct DESC
LIMIT 5;

SELECT
    Geography,
    `Index`,
    QoQ_Change_Pct,
    YoY_Change_Pct
FROM region_quarterly
WHERE Year = 2026
  AND Period = 'Q2'
  AND Geography <> 'Saudi Arabia'
ORDER BY YoY_Change_Pct ASC
LIMIT 5;