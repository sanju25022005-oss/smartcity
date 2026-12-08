
# =====================================================
# SMART CITY TRAFFIC AND ROAD SAFETY ANALYTICS
# SQL QUERIES ANALYSIS USING PYTHON AND MYSQL
# =====================================================

import mysql.connector

# STEP 1: CONNECT TO MYSQL
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="system",
    database="smartcity_delhi"
)

cursor = connection.cursor(dictionary=True)

print("Successfully connected to MySQL!")


# FUNCTION TO EXECUTE AND DISPLAY SQL QUERIES

def run_query(title, query):

    print("\n" + "=" * 65)
    print(title)
    print("=" * 65)

    cursor.execute(query)

    results = cursor.fetchall()

    for row in results:
        print(row)

    print("Total rows displayed:", len(results))


# =====================================================
# QUERY 1: DISPLAY FIRST 10 ACCIDENT RECORDS
# =====================================================

run_query(
    "1. DISPLAY FIRST 10 ACCIDENT RECORDS",
    """
    SELECT *
    FROM delhi_accidents
    LIMIT 10
    """
)


# =====================================================
# QUERY 2: TOTAL NUMBER OF ACCIDENTS
# =====================================================

run_query(
    "2. TOTAL NUMBER OF ACCIDENTS",
    """
    SELECT COUNT(*) AS Total_Accidents
    FROM delhi_accidents
    """
)


# =====================================================
# QUERY 3: ACCIDENT SEVERITY ANALYSIS
# =====================================================

run_query(
    "3. ACCIDENT SEVERITY ANALYSIS",
    """
    SELECT
        Accident_Severity,
        COUNT(*) AS Total_Accidents
    FROM delhi_accidents
    GROUP BY Accident_Severity
    ORDER BY Total_Accidents DESC
    """
)


# =====================================================
# QUERY 4: TOP 10 ACCIDENT-PRONE LOCATIONS
# =====================================================

run_query(
    "4. TOP 10 ACCIDENT-PRONE LOCATIONS",
    """
    SELECT
        Location_Name,
        COUNT(*) AS Total_Accidents
    FROM delhi_accidents
    GROUP BY Location_Name
    ORDER BY Total_Accidents DESC
    LIMIT 10
    """
)


# =====================================================
# QUERY 5: WEATHER CONDITION VS ACCIDENTS
# =====================================================

run_query(
    "5. WEATHER CONDITION VS ACCIDENTS",
    """
    SELECT
        Weather_Condition,
        COUNT(*) AS Total_Accidents,
        SUM(Casualties) AS Total_Casualties
    FROM delhi_accidents
    GROUP BY Weather_Condition
    ORDER BY Total_Accidents DESC
    """
)


# =====================================================
# QUERY 6: ACCIDENT ANALYSIS BY HOUR
# =====================================================

run_query(
    "6. ACCIDENT ANALYSIS BY HOUR",
    """
    SELECT
        Accident_Hour,
        COUNT(*) AS Total_Accidents,
        SUM(Casualties) AS Total_Casualties
    FROM delhi_accidents
    WHERE Hour_Estimated = 0
    GROUP BY Accident_Hour
    ORDER BY Total_Accidents DESC
    """
)


# =====================================================
# QUERY 7: ACCIDENT ANALYSIS BY VEHICLE TYPE
# =====================================================

run_query(
    "7. ACCIDENT ANALYSIS BY VEHICLE TYPE",
    """
    SELECT
        Vehicle_Type,
        COUNT(*) AS Total_Accidents,
        SUM(Casualties) AS Total_Casualties
    FROM delhi_accidents
    GROUP BY Vehicle_Type
    ORDER BY Total_Accidents DESC
    """
)


# =====================================================
# QUERY 8: ACCIDENT ANALYSIS BY DAY OF WEEK
# =====================================================

run_query(
    "8. ACCIDENT ANALYSIS BY DAY OF WEEK",
    """
    SELECT
        Day_Of_Week,
        COUNT(*) AS Total_Accidents,
        SUM(Casualties) AS Total_Casualties
    FROM delhi_accidents
    GROUP BY Day_Of_Week
    ORDER BY Total_Accidents DESC
    """
)


# =====================================================
# QUERY 9: ACCIDENT ANALYSIS BY ROAD CONDITION
# =====================================================

run_query(
    "9. ACCIDENT ANALYSIS BY ROAD CONDITION",
    """
    SELECT
        Road_Condition,
        COUNT(*) AS Total_Accidents,
        SUM(Casualties) AS Total_Casualties,
        ROUND(AVG(Casualties), 2) AS Avg_Casualties
    FROM delhi_accidents
    GROUP BY Road_Condition
    ORDER BY Total_Accidents DESC
    """
)


# =====================================================
# QUERY 10: ACCIDENT ANALYSIS BY TRAFFIC VOLUME
# =====================================================

run_query(
    "10. ACCIDENT ANALYSIS BY TRAFFIC VOLUME",
    """
    SELECT
        CASE
            WHEN Traffic_Vehicle_Count < 100
                THEN 'Low Traffic'
            WHEN Traffic_Vehicle_Count BETWEEN 100 AND 300
                THEN 'Moderate Traffic'
            ELSE 'High Traffic'
        END AS Traffic_Level,

        COUNT(*) AS Total_Accidents,
        SUM(Casualties) AS Total_Casualties,
        ROUND(AVG(Traffic_Vehicle_Count), 2)
            AS Avg_Traffic_Count

    FROM delhi_accidents
    GROUP BY Traffic_Level
    ORDER BY Total_Accidents DESC
    """
)


# =====================================================
# QUERY 11: FATAL ACCIDENT ANALYSIS BY LOCATION
# =====================================================

run_query(
    "11. TOP 10 LOCATIONS WITH FATAL ACCIDENTS",
    """
    SELECT
        Location_Name,
        COUNT(*) AS Fatal_Accidents,
        SUM(Casualties) AS Total_Casualties
    FROM delhi_accidents
    WHERE Accident_Severity = 'Fatal'
    GROUP BY Location_Name
    ORDER BY Fatal_Accidents DESC
    LIMIT 10
    """
)


# =====================================================
# QUERY 12: PEAK HOUR VS NON-PEAK HOUR ANALYSIS
# =====================================================

run_query(
    "12. PEAK HOUR VS NON-PEAK HOUR ANALYSIS",
    """
    SELECT
        Is_Peak_Hour,
        COUNT(*) AS Total_Accidents,
        SUM(Casualties) AS Total_Casualties,
        ROUND(AVG(Casualties), 2) AS Avg_Casualties
    FROM delhi_accidents
    GROUP BY Is_Peak_Hour
    """
)


# STEP 2: CLOSE MYSQL CONNECTION

cursor.close()
connection.close()

print("\nAll 12 SQL queries executed successfully!")
print("MySQL connection closed.")
