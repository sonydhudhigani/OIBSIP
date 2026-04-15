# Step 1: Import libraries
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import mean_absolute_error, r2_score

# Step 2: Load dataset
df = pd.read_csv("car data.csv")

# Step 3: Display data
print("First 5 rows:\n", df.head())

# Step 4: Drop unnecessary column
df = df.drop('Car_Name', axis=1)

# Step 5: Convert categorical data to numeric
le = LabelEncoder()

df['Fuel_Type'] = le.fit_transform(df['Fuel_Type'])
df['Seller_Type'] = le.fit_transform(df['Seller_Type'])
df['Transmission'] = le.fit_transform(df['Transmission'])

# Step 6: Feature and target
X = df.drop('Selling_Price', axis=1)
y = df['Selling_Price']

# Step 7: Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Step 8: Train model
model = LinearRegression()
model.fit(X_train, y_train)

# Step 9: Predictions
y_pred = model.predict(X_test)

# Step 10: Evaluation
print("\nModel Performance:")
print("Mean Absolute Error:", mean_absolute_error(y_test, y_pred))
print("R2 Score:", r2_score(y_test, y_pred))

# Step 11: Predict new data
# Example: [Year, Present_Price, Kms_Driven, Fuel_Type, Seller_Type, Transmission, Owner]
new_car = [[2018, 5.5, 30000, 1, 0, 1, 0]]
predicted_price = model.predict(new_car)

print("\nPredicted Price:", predicted_price[0])