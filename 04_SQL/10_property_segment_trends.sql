#How are residential, commercial and agricultural property segments performing over time?

USE saudi_real_estate;

SELECT
    Year,
    Period,
    Property_Category,
    `Index`,
    QoQ_Change_Pct,
    YoY_Change_Pct
FROM property_quarterly
WHERE Property_Category IN (
    'Residential',
    'Commercial',
    'Agricultural'
)
ORDER BY Year, Period, Property_Category;