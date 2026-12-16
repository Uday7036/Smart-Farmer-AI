
import streamlit as st
import pandas as pd
import joblib
import os
from scipy.sparse import hstack

# Project model folder
MODEL_FOLDER = os.path.join(
    os.path.dirname(os.path.dirname(__file__)),
    "models"
)
# Load models
crop_model = joblib.load(os.path.join(MODEL_FOLDER, 'crop_recommendation_model.pkl'))
yield_model = joblib.load(os.path.join(MODEL_FOLDER, 'crop_yield_model.pkl'))
price_model = joblib.load(os.path.join(MODEL_FOLDER, 'crop_price_model.pkl'))
fert_model = joblib.load(os.path.join(MODEL_FOLDER, 'fertilizer_model.pkl'))

# Load encoders
yield_encoder = joblib.load(os.path.join(MODEL_FOLDER, 'crop_yield_encoder.pkl'))
price_encoder = joblib.load(os.path.join(MODEL_FOLDER, 'crop_price_encoder.pkl'))
fert_encoder = joblib.load(os.path.join(MODEL_FOLDER, 'fertilizer_encoder.pkl'))

st.set_page_config(page_title="Smart Farmer AI", page_icon="🌾")

st.title("🌾 Smart Farmer AI")
st.write("AI-powered farming recommendations")

option = st.sidebar.selectbox(
    "Choose a Module",
    [
        "Crop Recommendation",
        "Crop Yield Prediction",
        "Crop Price Prediction",
        "Fertilizer Recommendation"
    ]
)

if option == "Crop Recommendation":
    st.header("Crop Recommendation")

    N = st.number_input("Nitrogen (N)", min_value=0.0)
    P = st.number_input("Phosphorus (P)", min_value=0.0)
    K = st.number_input("Potassium (K)", min_value=0.0)
    temperature = st.number_input("Temperature")
    humidity = st.number_input("Humidity")
    ph = st.number_input("Soil pH", min_value=0.0, max_value=14.0, value=6.5)
    rainfall = st.number_input("Rainfall", min_value=0.0)

    if st.button("Recommend Crop"):
        data = pd.DataFrame([{
            'N': N, 'P': P, 'K': K,
            'temperature': temperature,
            'humidity': humidity,
            'ph': ph,
            'rainfall': rainfall
        }])
        result = crop_model.predict(data)[0]
        st.success(f"Recommended Crop: {result}")

elif option == "Crop Yield Prediction":
    st.header("Crop Yield Prediction")

    state = st.text_input("State", "Andhra Pradesh")
    district = st.text_input("District", "Guntur")
    crop = st.text_input("Crop", "Rice")
    season = st.text_input("Season", "Kharif")
    year = st.number_input("Year", min_value=2000, value=2025)
    area = st.number_input("Area", min_value=0.0, value=100.0)
    rainfall = st.number_input("Total Rainfall", min_value=0.0, value=800.0)
    fertilizer = st.number_input("Fertilizer", min_value=0.0, value=120.0)
    pesticide = st.number_input("Pesticide", min_value=0.0, value=20.0)

    if st.button("Predict Yield"):
        data = pd.DataFrame([{
            'State': state, 'District': district,
            'Crop': crop, 'Season': season,
            'Year': year, 'Area': area,
            'Total_Rainfall': rainfall,
            'Fertilizer': fertilizer,
            'Pesticide': pesticide
        }])

        cat_cols = ['State', 'District', 'Crop', 'Season']
        num_cols = ['Year', 'Area', 'Total_Rainfall', 'Fertilizer', 'Pesticide']

        encoded = yield_encoder.transform(data[cat_cols])
        final_data = hstack([encoded, data[num_cols].values])

        result = yield_model.predict(final_data)[0]
        st.success(f"Predicted Crop Yield: {result:.4f}")

elif option == "Crop Price Prediction":
    st.header("Crop Price Prediction")

    state = st.text_input("State", "Andhra Pradesh")
    district = st.text_input("District", "Guntur")
    market = st.text_input("Market", "Guntur")
    commodity = st.text_input("Commodity", "Rice")
    variety = st.text_input("Variety", "Common")
    arrival_date = st.date_input("Arrival Date")
    season = st.text_input("Season", "Kharif")
    quantity = st.number_input("Total Quantity", min_value=0.0, value=100.0)

    if st.button("Predict Price"):
        data = pd.DataFrame([{
            'State': state, 'District': district,
            'Market': market, 'Commodity': commodity,
            'Variety': variety, 'Arrival_Date': arrival_date,
            'Season': season, 'Total_Quantity': quantity
        }])

        data['Month'] = pd.to_datetime(data['Arrival_Date']).dt.month
        data['Day'] = pd.to_datetime(data['Arrival_Date']).dt.day
        data = data.drop('Arrival_Date', axis=1)

        cat_cols = ['State', 'District', 'Market', 'Commodity', 'Variety', 'Season']
        num_cols = ['Total_Quantity', 'Month', 'Day']

        encoded = price_encoder.transform(data[cat_cols])
        final_data = hstack([encoded, data[num_cols].values])

        result = price_model.predict(final_data)[0]
        st.success(f"Predicted Market Price: {result:.2f}")

elif option == "Fertilizer Recommendation":
    st.header("Fertilizer Recommendation")

    temperature = st.number_input("Temperature", value=24.0)
    humidity = st.number_input("Humidity", value=54.3)
    moisture = st.number_input("Soil Moisture", value=74.5)
    soil_type = st.text_input("Soil Type", "loamy")
    crop_type = st.text_input("Crop Type", "chilli")
    nitrogen = st.number_input("Nitrogen", min_value=0.0, value=27.0)
    phosphorous = st.number_input("Phosphorous", min_value=0.0, value=8.0)
    potassium = st.number_input("Potassium", min_value=0.0, value=1.0)

    if st.button("Recommend Fertilizer"):
        data = pd.DataFrame([{
            'Temperature': temperature,
            'Humidity': humidity,
            'Moisture': moisture,
            'Soil_Type': soil_type,
            'Crop_Type': crop_type,
            'Nitrogen': nitrogen,
            'Phosphorous': phosphorous,
            'Potassium': potassium
        }])

        cat_cols = ['Soil_Type', 'Crop_Type']
        num_cols = [
            'Temperature', 'Humidity', 'Moisture',
            'Nitrogen', 'Phosphorous', 'Potassium'
        ]

        encoded = fert_encoder.transform(data[cat_cols])
        final_data = hstack([encoded, data[num_cols].values])

        result = fert_model.predict(final_data)[0]
        st.success(f"Recommended Fertilizer: {result}")
