USE smartcity_delhi;
SELECT COUNT(*)
FROM delhi_accidents;
#1 Display first 10 accidents records
SELECT *
FROM delhi_accidents
LIMIT 10;
USE smartcity_delhi;
#2 FIND Total No. of Accidents
SELECT COUNT(*) AS Total_Accidents
FROM delhi_accidents;
#3 Analyze accidents by severity
SELECT
    Accident_Severity,
    COUNT(*) AS Total_Accidents
FROM delhi_accidents
GROUP BY Accident_Severity
ORDER BY Total_Accidents DESC;
#4 Identify accident prone locations
SELECT
LOCATION_NAME,
COUNT(*) AS Total_Accidents
FROM delhi_accidents
GROUP BY location_name
ORDER BY Total_Accidents DESC
LIMIT 10;
#5 Accidents by weather Conditions
SELECT
Weather_Condition,
COUNT(*)AS Total_Accidents,
SUM(Casualties) AS Total_Casualties
FROM delhi_accidents
GROUP BY Weather_Condition
ORDER BY Total_Accidents DESC;
#6 Accidents by Time of Day
SELECT
Accident_Hour,
COUNT(*) AS Total_Accidents,
SUM(Casualties) as Total_Accidents
FROM delhi_accidents
WHERE Hour_estimated=0
GROUP BY Accident_Hour
ORDER BY Total_Accidents DESC;
#7 Accident Analysis by vehicle type
SELECT
    Vehicle_Type,
    COUNT(*) AS Total_Accidents,
    SUM(Casualties) AS Total_Casualties
FROM delhi_accidents
GROUP BY Vehicle_Type
ORDER BY Total_Accidents DESC;
#8 Accidents Analysis by Vehicle type
SELECT 
DAY_OF_WEEK,
COUNT(*) AS Total_Accidents,
SUM(Casualties) AS Total_Casualties
FROM delhi_accidents
GROUP BY Day_of_Week
Order BY TOTAL_ACCIDENTS DESC;
#9 Analyse Accidents by Road Condition
SELECT
    Road_Condition,
    COUNT(*) AS Total_Accidents,
    SUM(Casualties) AS Total_Casualties,
    ROUND(AVG(Casualties), 2) AS Avg_Casualties
FROM delhi_accidents
GROUP BY Road_Condition
ORDER BY Total_Accidents DESC;
#10 Analyze Accidents by Traffic volume
SELECT
    CASE
        WHEN Traffic_Vehicle_Count < 100 THEN 'Low Traffic'
        WHEN Traffic_Vehicle_Count BETWEEN 100 AND 300 THEN 'Moderate Traffic'
        ELSE 'High Traffic'
    END AS Traffic_Level,
    COUNT(*) AS Total_Accidents,
    SUM(Casualties) AS Total_Casualties,
    ROUND(AVG(Traffic_Vehicle_Count), 2) AS Avg_Traffic_Count
FROM delhi_accidents
GROUP BY Traffic_Level
ORDER BY Total_Accidents DESC;
#Traffic Volume count
SELECT
    MIN(Traffic_Vehicle_Count) AS Minimum_Traffic,
    MAX(Traffic_Vehicle_Count) AS Maximum_Traffic,
    ROUND(AVG(Traffic_Vehicle_Count), 2) AS Average_Traffic
FROM delhi_accidents;
#11 Identify Fatal Accidents by Location
SELECT
    Location_Name,
    COUNT(*) AS Fatal_Accidents,
    SUM(Casualties) AS Total_Casualties
FROM delhi_accidents
WHERE Accident_Severity = 'Fatal'
GROUP BY Location_Name
ORDER BY Fatal_Accidents DESC
LIMIT 10;
SELECT
    Is_Peak_Hour,
    COUNT(*) AS Total_Accidents,
    SUM(Casualties) AS Total_Casualties,
    ROUND(AVG(Casualties), 2) AS Avg_Casualties
FROM delhi_accidents
GROUP BY Is_Peak_Hour;










  