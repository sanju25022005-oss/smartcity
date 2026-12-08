
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df1 = pd.read_csv("delhi_accidents_clean.csv", parse_dates=["Accident_Date"])
df2 = pd.read_csv("delhi_traffic_clean.csv", parse_dates=["Observation_Date"])
df3 = pd.read_csv("delhi_weather_clean.csv", parse_dates=["Date"])
loc = pd.read_csv("delhi_location_master.csv")

'''plt.figure(figsize=(9, 5))
sns.countplot(data=df1, y='Location', order=df1['Location'].value_counts().index)
plt.title('Accidents by Location')
plt.xlabel('Number of Accidents')
plt.ylabel('Location')
plt.show()'''
# Summary statistics
'''print(df1[['Temperature', 'Visibility_km', 'Casualties', 'Vehicles_Involved']].describe())
print(df2['Vehicle_Count'].describe())
'''
# Temperature at accident time
'''plt.figure(figsize=(8, 5))
sns.histplot(df1['Temperature'], bins=20, kde=True)
plt.title('Distribution of Temperature at Accident Time')
plt.xlabel('Temperature (C)')
plt.ylabel('Number of Accidents')
plt.show()'''

# Casualties per accident
'''plt.figure(figsize=(7, 5))
sns.countplot(data=df1, x='Casualties')
plt.title('Casualties per Accident')
plt.xlabel('Casualties')
plt.ylabel('Number of Accidents')
plt.show()'''

# Hourly vehicle count: distribution
'''plt.figure(figsize=(8, 5))
sns.histplot(df2['Vehicle_Count'], bins=30)
plt.title('Distribution of Hourly Vehicle Count')
plt.xlabel('Vehicles per Hour')
plt.ylabel('Number of Records')
plt.show()'''

# Vehicle count: outlier check
'''plt.figure(figsize=(8, 3))
sns.boxplot(x=df2['Vehicle_Count'])
plt.title('Vehicle Count - Outlier Check')
plt.xlabel('Vehicles per Hour')
plt.show()'''

# Severity share by weather (%)
'''pd.crosstab(df1['Weather_Condition'], df1['Accident_Severity'], normalize='index').mul(100).plot(kind='bar', stacked=True, figsize=(9, 5))
plt.title('Severity Share by Weather (%)')
plt.xlabel('Weather')
plt.ylabel('% of Accidents')
plt.xticks(rotation=0)
plt.show()'''

# Hour of day by severity
'''plt.figure(figsize=(8, 5))
sns.boxplot(data=df1, x='Accident_Severity', y='Accident_Hour', order=['Minor', 'Major', 'Fatal'])
plt.title('Hour of Day by Severity')
plt.xlabel('Severity')
plt.ylabel('Hour')
plt.show()'''

# Casualties by severity
'''plt.figure(figsize=(8, 5))
sns.boxplot(data=df1, x='Accident_Severity', y='Casualties', order=['Minor', 'Major', 'Fatal'])
plt.title('Casualties by Severity')
plt.xlabel('Severity')
plt.ylabel('Casualties')
plt.show()'''

# Severity by vehicle type
'''plt.figure(figsize=(10, 5))
sns.countplot(data=df1, x='Vehicle_Type', hue='Accident_Severity', hue_order=['Minor', 'Major', 'Fatal'])
plt.title('Severity by Vehicle Type')
plt.xlabel('Vehicle Type')
plt.ylabel('Number of Accidents')
plt.xticks(rotation=45)
plt.show()'''

# Daily accidents by weather (adds an Accidents column to df3)
'''df3['Accidents'] = df3['Date'].map(df1.groupby('Accident_Date').size()).fillna(0)
plt.figure(figsize=(8, 5))
sns.boxplot(data=df3, x='Weather_Category', y='Accidents')
plt.title('Daily Accidents by Weather')
plt.xlabel('Weather')
plt.ylabel('Accidents per Day')
plt.show()'''

# Daily accidents vs rainfall
'''df3['Accidents'] = df3['Date'].map(df1.groupby('Accident_Date').size()).fillna(0)

plt.figure(figsize=(8, 5))
sns.scatterplot(data=df3, x='Rainfall', y='Accidents')
plt.title('Daily Accidents vs Rainfall')
plt.xlabel('Rainfall (mm)')
plt.ylabel('Accidents per Day')
plt.show()'''

# Correlation of weather and daily accidents
# Connection: count accidents per date and attach to the weather table
'''df3['Accidents'] = df3['Date'].map(df1.groupby('Accident_Date').size()).fillna(0)
plt.figure(figsize=(7, 5))
sns.heatmap(df3[['Temperature', 'Rainfall', 'Humidity', 'Wind_Speed', 'Accidents']].corr(), annot=True, cmap='coolwarm', vmin=-1, vmax=1)
plt.title('Correlation: Weather and Daily Accidents')
plt.show()'''

# Fatal accidents (%) by weather and time of day
'''df1['Time_Band'] = df1['Accident_Hour'].map(lambda h: 'Unknown' if pd.isna(h) else 'Night' if (h >= 22 or h <= 5) else 'Morning' if h <= 11 else 'Afternoon' if h <= 16 else 'Evening')
d = df1[(df1['Time_Band'] != 'Unknown') & (df1['Weather_Condition'] != 'Unknown')].copy()
d['Fatal'] = (d['Accident_Severity'] == 'Fatal')
fatal = d.pivot_table(index='Weather_Condition', columns='Time_Band', values='Fatal', aggfunc='mean') * 100
plt.figure(figsize=(8, 5))
sns.heatmap(fatal[['Night', 'Morning', 'Afternoon', 'Evening']], annot=True, fmt='.1f', cmap='Blues')
plt.title('Fatal Accidents (%) by Weather and Time of Day')
plt.xlabel('Time of Day')
plt.ylabel('Weather')
plt.show()'''

# Fatal accidents (%) by weather and time of day
'''df1['Time_Band'] = df1['Accident_Hour'].map(lambda h: 'Unknown' if pd.isna(h) else 'Night' if (h >= 22 or h <= 5) else 'Morning' if h <= 11 else 'Afternoon' if h <= 16 else 'Evening')
d = df1[(df1['Time_Band'] != 'Unknown') & (df1['Weather_Condition'] != 'Unknown')].copy()
d['Fatal'] = (d['Accident_Severity'] == 'Fatal')
fatal = d.pivot_table(index='Weather_Condition', columns='Time_Band', values='Fatal', aggfunc='mean') * 100
plt.figure(figsize=(8, 5))
sns.heatmap(fatal[['Night', 'Morning', 'Afternoon', 'Evening']], annot=True, fmt='.1f', cmap='Blues')
plt.title('Fatal Accidents (%) by Weather and Time of Day')
plt.xlabel('Time of Day')
plt.ylabel('Weather')
plt.show()'''

# Severity by location
'''pd.crosstab(df1['Location'], df1['Accident_Severity'])[['Minor', 'Major', 'Fatal']].plot(kind='barh', stacked=True, figsize=(9, 5))
plt.title('Severity by Location')
plt.xlabel('Number of Accidents')
plt.ylabel('Location')
plt.show()'''

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_absolute_error

# 1. Build one row per day: accidents, traffic and weather
daily = df3.copy()
daily['Accidents'] = daily['Date'].map(df1.groupby('Accident_Date').size()).fillna(0)
daily['Traffic_Million'] = daily['Date'].map(df2.groupby('Observation_Date')['Vehicle_Count'].sum()) / 1e6
daily['Is_Weekend'] = (daily['Date'].dt.dayofweek >= 5).astype(int)
daily = pd.concat([daily, pd.get_dummies(daily['Weather_Category'], dtype=int)], axis=1)

# 2. Choose inputs (X) and target (y)
X = daily[['Temperature', 'Rainfall', 'Humidity', 'Wind_Speed', 'Traffic_Million', 'Is_Weekend', 'Fog', 'Rain', 'Haze']]
y = daily['Accidents']

# 3. Split into training and testing data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 4. Train the model
model = LinearRegression()
model.fit(X_train, y_train)

# 5. Check performance
pred = model.predict(X_test)
print("R2 score :", round(r2_score(y_test, pred), 3))
print("MAE      :", round(mean_absolute_error(y_test, pred), 2), "accidents per day")

# 6. Coefficients
print(pd.Series(model.coef_, index=X.columns).round(2).sort_values())

# 7. Actual vs predicted
plt.figure(figsize=(7, 5))
plt.scatter(y_test, pred, alpha=0.6)
plt.plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], color='red')
plt.title('Actual vs Predicted Daily Accidents')
plt.xlabel('Actual Accidents')
plt.ylabel('Predicted Accidents')
plt.show()