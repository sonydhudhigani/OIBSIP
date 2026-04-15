# Step 1: Import libraries
import pandas as pd
import matplotlib.pyplot as plt

# Step 2: Load dataset
df = pd.read_csv("Unemployment_Rate_upto_11_2020.csv")

# Step 3: Display basic info
print("First 5 rows:\n", df.head())
print("\nColumns:\n", df.columns)

# Step 4: Clean column names
df.columns = df.columns.str.strip()
print("\nCleaned Columns:\n", df.columns)

# Step 5: Convert Date column
df['Date'] = pd.to_datetime(df['Date'], dayfirst=True)

# Step 6: Check missing values
print("\nMissing Values:\n", df.isnull().sum())

# Step 7: Basic statistics
print("\nStatistical Summary:\n", df.describe())

# Step 8: Plot unemployment rate over time
plt.figure()
for region in df['Region'].unique():
    region_data = df[df['Region'] == region]
    plt.plot(region_data['Date'], region_data['Estimated Unemployment Rate (%)'], label=region)

plt.title("Unemployment Rate Over Time (Covid-19 Analysis)")
plt.xlabel("Date")
plt.ylabel("Unemployment Rate (%)")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Step 9: Average unemployment rate by region
avg_unemp = df.groupby('Region')['Estimated Unemployment Rate (%)'].mean()

plt.figure()
avg_unemp.plot(kind='bar')
plt.title("Average Unemployment Rate by Region")
plt.xlabel("Region")
plt.ylabel("Unemployment Rate (%)")
plt.xticks(rotation=90)
plt.tight_layout()
plt.show()