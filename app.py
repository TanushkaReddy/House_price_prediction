import streamlit as st
import joblib
import numpy as np

model = joblib.load("house_price_model.pkl")

st.title("House Price Prediction")

OverallQual = st.number_input("Overall Quality (1-10)",1,10)
GrLivArea = st.number_input("Living Area (sq ft)")
GarageCars = st.number_input("Garage Cars")
TotalArea = st.number_input("Total Area")
HouseAge = st.number_input("House Age")

if st.button("Predict Price"):

    data = np.array([[OverallQual,GrLivArea,GarageCars,TotalArea,HouseAge]])

    prediction = model.predict(data)

    st.success(f"Predicted House Price: {prediction[0]:,.2f}")