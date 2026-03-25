import pandas as pd
import numpy as np
import joblib
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

df = pd.read_csv("train.csv")

# Feature Engineering
df["TotalArea"] = df["TotalBsmtSF"] + df["1stFlrSF"] + df["2ndFlrSF"]
df["HouseAge"] = 2026 - df["YearBuilt"]

# Handle missing values
df.fillna(df.median(numeric_only=True), inplace=True)

# Features
X = df[["OverallQual","GrLivArea","GarageCars","TotalArea","HouseAge"]]
y = df["SalePrice"]

# Train Test Split
X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2,random_state=42)

# Model
model = LinearRegression()
model.fit(X_train,y_train)

# Prediction
pred = model.predict(X_test)

# Evaluation
rmse = np.sqrt(mean_squared_error(y_test,pred))
r2 = r2_score(y_test,pred)

print("RMSE:",rmse)
print("R2 Score:",r2)

# Save model
joblib.dump(model,"house_price_model.pkl")