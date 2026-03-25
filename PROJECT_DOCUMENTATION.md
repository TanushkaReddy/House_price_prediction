1. Project Title
House Price Prediction using Linear Regression
2. Problem Statement
Real estate companies need to estimate house prices based on property features.
The goal of this project is to build a Machine Learning model that predicts house sale price using Linear Regression.
3. Objective
• Build a regression model to predict house prices.
• Perform feature engineering to improve model performance.
• Evaluate model using regression metrics.
• Deploy the model using Streamlit.
4. Dataset Information
Dataset used: Ames Housing Dataset.
Source:
https://www.kaggle.com/competitions/house-prices-advanced-regression-techniques
Dataset contains 1460 rows and 81 columns describing different house features.
Target variable:
SalePrice
5. Tools & Technologies
• Python
• Pandas
• NumPy
• Scikit-learn
• Streamlit
• GitHub
• VS Code
6. Data Preprocessing
Steps performed:
Loaded dataset using pandas.
Checked dataset shape and column information.
Handled missing values using median.
Feature engineering performed.
New features created:
TotalArea = Basement + 1st Floor + 2nd Floor
HouseAge = Current Year – Year Built
Selected features:
OverallQual
GrLivArea
GarageCars
TotalArea
HouseAge
7. Model Building
Algorithm used:Linear Regression
Example code:
from sklearn.linear_model import LinearRegression
model = LinearRegression()
model.fit(X_train,y_train)
8. Model Evaluation
Metrics used:
• RMSE
• R² Score
Example:
from sklearn.metrics import mean_squared_error, r2_score
Model results:
RMSE : 39646.59
R2 Score : 0.79
9. Model Saving
Model saved using joblib (.pkl) format.
import joblib
joblib.dump(model,"house_price_model.pkl")
10. Deployment
Model deployed using Streamlit.
Example:
import streamlit as st
import joblib
model = joblib.load("house_price_model.pkl")
User enters input values and the application predicts house price.
11. Results
The model successfully predicts house prices based on selected features.
Example input:
OverallQual = 7
GrLivArea = 1500
GarageCars = 2
TotalArea = 2000
HouseAge = 20
Predicted output:
Estimated House Price ≈ $200000
12. GitHub Repository
Project code available at:
https://github.com/Hasini848/house-price-prediction
13. Streamlit Deployment
Live application:
https://house-price-prediction-bi86frtrvqpesncbcjlbub.streamlit.app/
14. Conclusion
This project demonstrates how Linear Regression can be used to predict house prices using property features. The model was trained, evaluated, and successfully deployed as a web application using Streamlit.