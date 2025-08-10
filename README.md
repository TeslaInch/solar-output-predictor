# Solar Power Output Prediction System

This project is a machine learning-powered application designed to predict solar power output based on meteorological and environmental data. It uses Random Forest and other regression algorithms to process features like temperature, humidity, wind speed, and solar irradiance. The system is deployed using **Streamlit** for an interactive, user-friendly interface.

---

## Features

- **Accurate Predictions**: Uses Random Forest for high-quality predictions.
- **Interactive Web App**: Built with Streamlit for quick deployment and easy usage.
- **Customizable**: Easily replace the dataset or adjust features for different prediction goals.
- **Real-Time Inputs**: Accepts live or manually entered environmental data.
- **User-Friendly Interface**: Minimalistic design for quick access to results.

---

## Tech Stack

- **Programming Language**: Python 3.8+
- **Frontend/UI**: Streamlit
- **Machine Learning**: scikit-learn
- **Data Handling**: pandas, NumPy
- **Visualization**: matplotlib, seaborn

---

## Dataset

The model is trained on historical solar power output and weather-related datasets. The dataset should contain:

- Temperature (°C)
- Humidity (%)
- Wind Speed (m/s)
- Solar Irradiance (W/m²)
- Date/Time
- Power Output (kW) — target variable

Example dataset file: `solar_data.csv`

---

## Installation

1. **Clone the Repository**
   ```bash
   git clone https://github.com/your-username/solar-power-prediction.git
   cd solar-power-prediction