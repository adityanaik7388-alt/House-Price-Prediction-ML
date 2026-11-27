
import streamlit as st
import pandas as pd
import pickle

# Page Configuration
st.set_page_config(
    page_title="House Price Predictor",
    page_icon="🏠"
)

# Load trained model
with open("house_price_model.pkl", "rb") as file:
    saved_data = pickle.load(file)

model = saved_data["model"]
feature_columns = saved_data["feature_columns"]

# Application Title
st.title("🏠 House Price Prediction")
st.write("Enter the house details below to estimate its price.")

# User Inputs
bedrooms = st.number_input(
    "Number of bedrooms",
    min_value=1,
    max_value=10,
    value=2
)

area_sqft = st.number_input(
    "Area (square feet)",
    min_value=300,
    max_value=10000,
    value=1200,
    step=50
)

bathrooms = st.number_input(
    "Number of bathrooms",
    min_value=1,
    max_value=10,
    value=2
)

age_years = st.number_input(
    "Age of house (years)",
    min_value=0,
    max_value=100,
    value=5
)

location = st.selectbox(
    "Location",
    ["Downtown", "Suburban", "Outskirts"]
)

parking = st.selectbox(
    "Parking available?",
    ["Yes", "No"]
)

# Prediction Button
if st.button("Predict House Price"):

    # Create input dataframe
    input_df = pd.DataFrame([{
        "area_sqft": area_sqft,
        "bedrooms": bedrooms,
        "bathrooms": bathrooms,
        "age_years": age_years,
        "location": location,
        "parking": parking
    }])

    # Encoding categorical columns
    input_df = pd.get_dummies(
        input_df,
        columns=["location", "parking"],
        drop_first=False
    )

    # Match training columns
    input_df = input_df.reindex(
        columns=feature_columns,
        fill_value=0
    )

    # Predict house price
    prediction = model.predict(input_df)[0]

    # Display Result
    st.success(
        f"Estimated House Price: ₹{prediction:.2f} Lakhs"
    )

    st.caption("This is a practice-model estimate.")
