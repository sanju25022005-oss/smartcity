import pandas as pd
import numpy as np
df = pd.read_csv("delhi_new.csv")
'''print("Original Dataset Shape:", df.shape)
print(df.head())
print("\nDataset Information:")
df.info()

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())

print(df.head())
print(df.tail())
print(df.info())
print(df.describe())
print(df.isnull().sum())
print(df.nunique())'''

'''import os

print(os.getcwd())
print(os.listdir())'''
1.# Load Dataset
'''df1 = pd.read_csv("delhi_accidents_raw (1).csv")

# 2. Preview Dataset
print("\n========== DATA PREVIEW ==========")
print("First 5 Rows:")
print(df1.head())

print("\nLast 5 Rows:")
print(df1.tail())

# 3. Dataset Structure
print("\n========== DATASET INFORMATION ==========")
print("Shape (Rows, Columns):", df1.shape)
print("Total Rows:", df1.shape[0])
print("Total Columns:", df1.shape[1])
print("Column Names:", df1.columns.tolist())

# 4. Data Types and Information
print("\n========== DATA TYPES ==========")
print(df1.dtypes)

print("\n========== DATAFRAME INFO ==========")
df1.info()

# 5. Data Quality Cstaheck
print("\n========== DATA QUALITY ==========")
print("Missing Values:")
print(df1.isnull().sum())

print("\nDuplicate Rows:", df1.duplicated().sum())

# 6. Statistical Summary
print("\n========== STATISTICAL SUMMARY ==========")
print(df1.describe(include="all").to_string())

# 7. Unique Values
print("\n========== UNIQUE VALUES ==========")
print(df1.nunique())

print("\nDataset inspection completed successfully!")'''
# Convert Accident_Date into datetime

'''df['Accident_Date'] = pd.to_datetime(
    df['Accident_Date'],
    format='%d-%m-%Y',
    errors='coerce'
)

# Convert Accident_Time into datetime
df['Accident_Time'] = pd.to_datetime(
    df['Accident_Time'],
    format='%H:%M',
    errors='coerce'
).dt.time'''

# Check updated data types
'''print(df[['Accident_Date', 'Accident_Time']].dtypes)

categorical_columns = [
    'Day_Of_Week',
    'Location_Name',
    'Road_Name',
    'City',
    'Accident_Severity',
    'Vehicle_Type',
    'Road_Condition',
    'Weather_Condition',
    'Weather_Category'
]

#EDA VISUALIZATIONS
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
sns.set_theme(style="whitegrid")
BLUE = "#257de0"
os.makedirs("visuals", exist_ok=True)   # charts are saved here

# ---------- 1. LOAD & UNDERSTAND ----------
df = pd.read_csv("delhi_new.csv")
df['Accident_Date'] = pd.to_datetime(df['Accident_Date'], format="%d-%m-%Y")
df['Month'] = df['Accident_Date'].dt.month_name()
df['Time_Of_Day'] = pd.cut(df['Accident_Hour'], [-1, 5, 11, 17, 23],
                           labels=['Night', 'Morning', 'Afternoon', 'Evening'])

print(df.shape)
df.info()
print(df.isnull().sum().sum(), "missing |", df.duplicated().sum(), "duplicates")
print(df.describe().T)

day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
sev_order = ['Minor', 'Major', 'Fatal']

# ---------- 2. UNIVARIATE (one column at a time) ----------
# Chart 1: Severity
plt.figure(figsize=(6, 4))
sns.countplot(x='Accident_Severity', data=df, order=sev_order, color=BLUE)
plt.title('Accidents by Severity'); plt.tight_layout(); plt.savefig('visuals/1_severity.png', dpi=150); plt.show()

# Chart 2: Junction
plt.figure(figsize=(8, 5))
sns.countplot(y='Location_Name', data=df, order=df['Location_Name'].value_counts().index, color=BLUE)
plt.title('Accidents by Junction'); plt.tight_layout(); plt.savefig('visuals/2_junction.png', dpi=150); plt.show()

# Chart 3: Hour of day (only real hours)
real = df[df['Hour_Estimated'] == 0]
plt.figure(figsize=(9, 4))
sns.countplot(x='Accident_Hour', data=real, color=BLUE)
plt.title('Accidents by Hour of Day'); plt.tight_layout(); plt.savefig('visuals/3_hour.png', dpi=150); plt.show()

# Chart 4: Day of week
plt.figure(figsize=(8, 4))
sns.countplot(x='Day_Of_Week', data=df, order=day_order, color=BLUE)
plt.title('Accidents by Day of Week'); plt.xticks(rotation=30); plt.tight_layout(); plt.savefig('visuals/4_weekday.png', dpi=150); plt.show()

# Chart 5: Weather
plt.figure(figsize=(6, 4))
sns.countplot(x='Weather_Category', data=df, order=df['Weather_Category'].value_counts().index, color=BLUE)
plt.title('Accidents by Weather'); plt.tight_layout(); plt.savefig('visuals/5_weather.png', dpi=150); plt.show()

# Chart 6: Vehicle type
plt.figure(figsize=(8, 4))
sns.countplot(y='Vehicle_Type', data=df, order=df['Vehicle_Type'].value_counts().index, color=BLUE)
plt.title('Accidents by Vehicle Type'); plt.tight_layout(); plt.savefig('visuals/6_vehicle.png', dpi=150); plt.show()

# ---------- 3. BIVARIATE (two columns together) ----------
# Chart 7: Fatal % by weather
fatal_w = (df['Accident_Severity'] == 'Fatal').groupby(df['Weather_Category']).mean().mul(100).sort_values()
plt.figure(figsize=(6, 4))
sns.barplot(x=fatal_w.values, y=fatal_w.index, color=BLUE)
plt.title('Fatal Accidents (%) by Weather'); plt.xlabel('% fatal'); plt.tight_layout(); plt.savefig('visuals/7_fatal_weather.png', dpi=150); plt.show()

# Chart 8: Fatal % by time of day
fatal_t = (df['Accident_Severity'] == 'Fatal').groupby(df['Time_Of_Day'], observed=True).mean().mul(100)
plt.figure(figsize=(6, 4))
sns.barplot(x=fatal_t.index, y=fatal_t.values, color=BLUE)
plt.title('Fatal Accidents (%) by Time of Day'); plt.ylabel('% fatal'); plt.tight_layout(); plt.savefig('visuals/8_fatal_timeofday.png', dpi=150); plt.show()

# Chart 9: Casualties by severity
plt.figure(figsize=(6, 4))
sns.boxplot(x='Accident_Severity', y='Casualties', data=df, order=sev_order, color=BLUE)
plt.title('Casualties by Severity'); plt.tight_layout(); plt.savefig('visuals/9_casualties.png', dpi=150); plt.show()

# ---------- 4. MULTIVARIATE (three or more columns) ----------
# Chart 10: Day of week x Hour heatmap
pivot = real.pivot_table(index='Day_Of_Week', columns='Accident_Hour', values='Accident_ID', aggfunc='count').reindex(day_order)
plt.figure(figsize=(12, 4))
sns.heatmap(pivot, cmap='Blues')
plt.title('Accidents: Day of Week vs Hour'); plt.tight_layout(); plt.savefig('visuals/10_day_hour_heatmap.png', dpi=150); plt.show()

# Chart 11: Correlation heatmap
num = ['Accident_Hour', 'Casualties', 'Temperature', 'Rainfall', 'Humidity', 'Wind_Speed', 'Traffic_Vehicle_Count']
plt.figure(figsize=(8, 6))
sns.heatmap(df[num].corr(), annot=True, fmt='.2f', cmap='coolwarm', center=0)
plt.title('Correlation Heatmap'); plt.tight_layout(); plt.savefig('visuals/11_correlation.png', dpi=150); plt.show()

# ---------- 5. NUMBERS FOR YOUR FINDINGS ----------
print(df['Location_Name'].value_counts().head(3))
print(real['Accident_Hour'].value_counts().head(3))
print(df['Day_Of_Week'].value_counts())
print(fatal_w.round(1)); print(fatal_t.round(1))
print(df['Vehicle_Type'].value_counts(normalize=True).mul(100).round(1))
print(pd.crosstab(df['Time_Of_Day'], df['Weather_Category'], values=(df['Accident_Severity']=='Fatal'), aggfunc='mean').mul(100).round(1))'''

'''import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_absolute_error

df = pd.read_csv("delhi_new.csv")
df['Accident_Date'] = pd.to_datetime(df['Accident_Date'], format="%d-%m-%Y")

# 1. One row per day: weather + number of accidents
daily = df.groupby('Accident_Date').agg(
    Accidents=('Accident_ID', 'count'),
    Temperature=('Temperature', 'first'),
    Rainfall=('Rainfall', 'first'),
    Humidity=('Humidity', 'first'),
    Wind_Speed=('Wind_Speed', 'first'),
    Weather=('Weather_Category', 'first'),
    Traffic=('Traffic_Vehicle_Count', 'mean')).reset_index()
print(daily.shape, "days with at least 1 accident")

daily['Is_Weekend'] = (daily['Accident_Date'].dt.dayofweek >= 5).astype(int)
daily = pd.concat([daily, pd.get_dummies(daily['Weather'], dtype=int)], axis=1)

# 2. Inputs (X) and target (y)
X = daily[['Temperature', 'Rainfall', 'Humidity', 'Wind_Speed', 'Traffic', 'Is_Weekend', 'Fog', 'Rain', 'Haze']]
y = daily['Accidents']

# 3. Split, train, test
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = LinearRegression()
model.fit(X_train, y_train)
pred = model.predict(X_test)

print("R2 score :", round(r2_score(y_test, pred), 3))
print("MAE      :", round(mean_absolute_error(y_test, pred), 2), "| average daily accidents:", round(y.mean(), 2))
print(pd.Series(model.coef_, index=X.columns).round(3).sort_values())

# 4. Actual vs predicted chart
plt.figure(figsize=(7, 5))
plt.scatter(y_test, pred, alpha=0.6, color="#257de0")
plt.plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], color='red')
plt.title('Actual vs Predicted Daily Accidents')
plt.xlabel('Actual Accidents'); plt.ylabel('Predicted Accidents')
plt.savefig('regression_chart.png', dpi=150); plt.show()''' 


import pandas as pd
import mysql.connector

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="system",
    database="smartcity_delhi"
)

# Retrieve data from MySQL
query = "SELECT * FROM delhi_accidents"

df = pd.read_sql_query(query, conn)

# Display results
print("Data retrieved successfully!")
print("Total rows and columns:", df.shape)

print(df.head(10))

conn.close()
