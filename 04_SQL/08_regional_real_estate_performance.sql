#Which Saudi Arabian regions have the highest and lowest real estate price index?

USE saudi_real_estate;

SELECT
    Geography,
    `Index`,
    QoQ_Change_Pct,
    YoY_Change_Pct
FROM region_quarterly
WHERE Year = 2026
  AND Period = 'Q2'
ORDER BY `Index` DESC;