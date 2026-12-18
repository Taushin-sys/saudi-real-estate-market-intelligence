#Which regions are experiencing the fastest growth and which are declining?

USE saudi_real_estate;

SELECT
    Geography,
    YoY_Change_Pct,
    QoQ_Change_Pct,
    `Index`
FROM region_quarterly
WHERE Year = 2026
  AND Period = 'Q2'
  AND Geography <> 'Saudi Arabia'
ORDER BY YoY_Change_Pct DESC;