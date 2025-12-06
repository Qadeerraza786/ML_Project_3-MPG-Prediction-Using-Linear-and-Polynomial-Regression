#Import Necessary Libraries
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
from sklearn.metrics import mean_squared_error, r2_score

#Load dataset
url = "https://archive.ics.uci.edu/ml/machine-learning-databases/auto-mpg/auto-mpg.data"
column_names = ['MPG', 'Cylinder', 'Displacement', 'Horsepower', 'Weight', 'Acceleration', 'Model Year', 'Origin', 'Car Name']
data = pd.read_csv(url, delim_whitespace=True, names=column_names, na_values='?')

#Data Preprocessing: Remove missing values and unnecessary columns
data.dropna(inplace=True)
data = data[['Horsepower', 'MPG']]

#Prepare data for Linear regression
X = data['Horsepower'].values.reshape(-1,1)
y = data['MPG'].values

#Fit Linear Regression Model
linear_model = LinearRegression()
linear_model.fit(X,y)
y_pred_linear = linear_model.predict(X)

#Plot Linear Regression results
plt.figure(figsize=(10,6))
plt.scatter(X,y, color='blue', label= 'Actual Data')
plt.plot(X, y_pred_linear, color='red', linewidth=2, label='Linear Regression Line')
plt.title('Linear Regression: MPG vs Horsepower')
plt.xlabel('Horsepower')
plt.ylabel('MPG')
plt.legend()
plt.show()

#Evaluate Linear Regression Model
mse_linear = mean_squared_error(y, y_pred_linear)
r2_linear = r2_score(y, y_pred_linear)
print(f"Linear Regression mean Squared Error (MSE): {mse_linear:.2f}")
print(f"Linear Regression R-Squared (R^2): {r2_linear:.2f}")

#Prepare Data for Polynomial Regression (Quadratic)
poly = PolynomialFeatures(degree=2)
X_poly = poly.fit_transform(X)

#Fit Polynomial Regression Model
poly_model = LinearRegression()
poly_model.fit(X_poly, y)
y_pred_poly = poly_model.predict(X_poly)

#Plot Polynomial Regression results
plt.figure(figsize=(10,6))
plt.scatter(X,y, color='blue', label='Actual Data')
plt.plot(X, y_pred_poly, color='green', linewidth=2, label='Quadratic Regression Line')
plt.title('Quadratic Regression: MPG vs Horsepower')
plt.xlabel('Horsepower')
plt.ylabel('MPG')
plt.legend()
plt.show()

#Evaluate Polynomial regression Model
mse_poly = mean_squared_error(y,y_pred_poly)
r2_poly = r2_score(y,y_pred_poly)
print(f"Quadratic Regression Mean Square Error (MSE): {mse_poly:.2f}")
print(f"Reduction in MSE From Linear to Quadratic Regression: {mse_linear-mse_poly:.2f}")

while True:
    #Prediction using Linear Regression Model
    horsepower_input = float(input("Enter the horsepower for linear Regression Prediction"))
    predicted_mpg_linear = linear_model.predict([[horsepower_input]])
    print(f"Predicted MPG Using Linear Regression for Horsepower = {horsepower_input}: {predicted_mpg_linear[0]:.2f}")

    #Prediction Using Polynomial Regression Model
    predicted_mpg_poly = poly_model.predict(poly.transform([[horsepower_input]]))
    print(f"Predicted MPG Using Quadratic Regression for Horsepower = {horsepower_input}: {predicted_mpg_poly[0]:.2f}")
    doAgain=input("if you want to predict again for some other values press y otherwise press n:")
    if doAgain=='n':
        break