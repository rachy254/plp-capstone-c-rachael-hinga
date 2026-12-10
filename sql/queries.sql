
-- 1. Count observations by country
SELECT
    c.NAME_SHORT_EN AS Country,
    COUNT(*) AS Available_Records
FROM malnutrition_observations m
JOIN countries c ON m.ISOCODE = c.ISOCODE
GROUP BY c.NAME_SHORT_EN
ORDER BY Available_Records DESC;


-- 2. Average malnutrition indicators by country
SELECT
    c.NAME_SHORT_EN AS Country,
    ROUND(AVG(m.HA_2), 2) AS Average_Stunting,
    ROUND(AVG(m.WH_2), 2) AS Average_Wasting,
    ROUND(AVG(m.WA_2), 2) AS Average_Underweight
FROM malnutrition_observations m
JOIN countries c ON m.ISOCODE = c.ISOCODE
GROUP BY c.NAME_SHORT_EN
ORDER BY Average_Stunting DESC;


-- 3. Countries with average stunting above 40%
SELECT
    c.NAME_SHORT_EN AS Country,
    ROUND(AVG(m.HA_2), 2) AS Average_Stunting,
    COUNT(m.HA_2) AS Available_Records
FROM malnutrition_observations m
JOIN countries c ON m.ISOCODE = c.ISOCODE
GROUP BY c.NAME_SHORT_EN
HAVING AVG(m.HA_2) > 40
ORDER BY Average_Stunting DESC;


-- 4. Compare rural and urban malnutrition
SELECT
    CASE
        WHEN AREA = 'NUTRITION_RUR' THEN 'Rural'
        WHEN AREA = 'NUTRITION_URB' THEN 'Urban'
    END AS Area,
    ROUND(AVG(HA_2), 2) AS Average_Stunting,
    ROUND(AVG(WH_2), 2) AS Average_Wasting,
    ROUND(AVG(WA_2), 2) AS Average_Underweight
FROM malnutrition_observations
WHERE AREA IN ('NUTRITION_RUR', 'NUTRITION_URB')
GROUP BY AREA;


-- 5. Compare malnutrition by wealth quintile
SELECT
    WEALTHQ AS Wealth_Quintile,
    ROUND(AVG(HA_2), 2) AS Average_Stunting,
    ROUND(AVG(WH_2), 2) AS Average_Wasting,
    ROUND(AVG(WA_2), 2) AS Average_Underweight
FROM malnutrition_observations
WHERE WEALTHQ IN ('WQ1', 'WQ2', 'WQ3', 'WQ4', 'WQ5')
GROUP BY WEALTHQ
ORDER BY WEALTHQ;


-- 6. Rank countries by average stunting
SELECT
    Country,
    Average_Stunting,
    RANK() OVER (ORDER BY Average_Stunting DESC) AS Stunting_Rank
FROM (
    SELECT
        c.NAME_SHORT_EN AS Country,
        AVG(m.HA_2) AS Average_Stunting
    FROM malnutrition_observations m
    JOIN countries c ON m.ISOCODE = c.ISOCODE
    GROUP BY c.NAME_SHORT_EN
);


