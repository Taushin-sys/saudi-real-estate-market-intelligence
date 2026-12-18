USE saudi_real_estate;

SELECT 'property_quarterly' AS Table_Name,
       COUNT(*) AS Total_Records
FROM property_quarterly

UNION ALL

SELECT 'property_annual',
       COUNT(*)
FROM property_annual

UNION ALL

SELECT 'region_quarterly',
       COUNT(*)
FROM region_quarterly

UNION ALL

SELECT 'region_annual',
       COUNT(*)
FROM region_annual;

SELECT
    (SELECT COUNT(*) FROM property_quarterly) +
    (SELECT COUNT(*) FROM property_annual) +
    (SELECT COUNT(*) FROM region_quarterly) +
    (SELECT COUNT(*) FROM region_annual)
    AS Grand_Total;
    
