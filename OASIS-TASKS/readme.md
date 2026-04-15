# Machine Learning Projects - Oasis Tasks

This repository contains three separate machine learning projects implemented in Python:

1. **Iris Dataset Classification using K-Nearest Neighbors (KNN)**
2. **Unemployment Rate Analysis in India**
3. **Car Price Prediction using Linear Regression**

---

## 1. Iris Dataset Classification

**Purpose:**  
Classify Iris flowers into species (`setosa`, `versicolor`, `virginica`) using the KNN algorithm.

**Code Summary:**  
- Load the Iris dataset from `sklearn.datasets`.  
- Split the dataset into training and testing sets.  
- Train a KNN classifier with 3 neighbors.  
- Evaluate the model using accuracy and a classification report.  
- Predict the species of a sample flower.


---

## 2. Unemployment Rate Analysis

**Purpose:**  
Visualize unemployment rates across different Indian regions over time and find the average unemployment rate by region.

**Code Summary:**  
- Load dataset `Unemployment_Rate_upto_11_2020.csv`.  
- Clean column names and convert `Date` column to datetime.  
- Check for missing values and display basic statistics.  
- Plot unemployment rate over time for each region.  
- Plot average unemployment rate by region.

**Example Plots:**  
- Line graph: Unemployment rate over time for each region.  
- Bar chart: Average unemployment rate by region.

---

## 3. Car Price Prediction

**Purpose:**  
Predict the selling price of cars based on features like year, present price, kilometers driven, fuel type, seller type, transmission, and owner.

**Code Summary:**  
- Load dataset `car data.csv`.  
- Drop unnecessary column (`Car_Name`).  
- Convert categorical columns (`Fuel_Type`, `Seller_Type`, `Transmission`) to numeric using LabelEncoder.  
- Split the data into training and testing sets.  
- Train a Linear Regression model.  
- Evaluate model using Mean Absolute Error and R² Score.  
- Predict price for a new car input.

