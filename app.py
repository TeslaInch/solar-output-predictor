import streamlit as st
import joblib

# Load model
model = joblib.load("model.pkl")

st.title("☀ Solar Power Output Predictor")
st.write("Enter weather and irradiance data to predict PV power output (kW)")

# Inputs
temperature = st.number_input("Temperature (°C)", step=0.1)
humidity = st.number_input("Humidity (%)", step=0.1)
ground_irr = st.number_input("Ground Irradiance (W/m²)", min_value=0.0, step=1.0)
atmos_irr = st.number_input("Atmospheric Irradiance (W/m²)", min_value=0.0, step=1.0)

if st.button("Predict Output"):
    features = [[temperature, humidity, ground_irr, atmos_irr]]
    prediction = model.predict(features)[0]
    st.success(f"Predicted PV Power Output: {prediction:.2f} kW")
