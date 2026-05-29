import streamlit as st
import pickle
import numpy as np
import json

# Set up page configuration
st.set_page_config(page_title="Bangalore House Price Predictor", page_icon="🏠", layout="centered")

st.title("🏠 Bangalore Real Estate Price Prediction Engine")
st.write("Input property characteristics below to estimate the market value in Lakhs.")
st.markdown("---")

# Load your artifacts safely
@st.cache_resource
def load_saved_artifacts():
    with open("banglore_home_prices_model.pickle", "rb") as f:
        model = pickle.load(f)
    with open("columns.json", "r") as f:
        data_columns = json.load(f)['data_columns']
    return model, data_columns

try:
    model, data_columns = load_saved_artifacts()
    # Extract locations (columns index 3 onwards)
    locations = data_columns[3:] 
except Exception as e:
    st.error(f"Error loading model artifacts: {e}")
    st.stop()

st.subheader("Property Specifications")
col1, col2 = st.columns(2)

with col1:
    sqft = st.number_input("Total Square Feet Area (sqft)", min_value=300, max_value=25000, value=1200, step=50)
    bhk = st.slider("Number of Bedrooms (BHK)", min_value=1, max_value=10, value=2)

with col2:
    bath = st.slider("Number of Bathrooms", min_value=1, max_value=10, value=2)
    location = st.selectbox("Select Location Area", options=locations)

st.markdown("---")

# Prediction logic
if st.button("Calculate Estimated Value", type="primary"):
    x = np.zeros(len(data_columns))
    x[0] = sqft
    x[1] = bath
    x[2] = bhk
    
    # One-hot encoding mapping for location string matching
    if location in data_columns:
        loc_index = data_columns.index(location)
        x[loc_index] = 1

    # Predict price
    predicted_price = model.predict([x])[0]
    
    st.success("### Estimation Complete!")
    st.metric(
        label="Estimated Market Value", 
        value=f"₹ {round(predicted_price, 2)} Lakhs"
    )