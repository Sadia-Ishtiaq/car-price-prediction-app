import streamlit as st
import pandas as pd
import pickle
import json

theme_css = """
<style>
.stApp {
    background: linear-gradient(135deg, #0d1b2a, #1b263b, #415a77);
    color: #f1c40f;
    padding: 20px;
}

/* Titles */
h1, h2, h3, h4 {
    color: #f1c40f !important;
    text-align: center !important;
    font-family: 'Poppins', sans-serif;
    font-weight: 900 !important;
}

/* Input fields */
.stNumberInput > div, .stTextInput > div, .stSelectbox > div {
    background: #e0e5ec !important;
    color: #000 !important;
    padding: 12px !important;
    border-radius: 12px !important;
    box-shadow: 3px 3px 8px #0d1b2a55 !important;
}

/* Labels */
label {
    color: #f1c40f !important;
    font-size: 16px !important;
    font-weight: 600 !important;
}

/* Button */
.stButton>button {
    background-color: #f1c40f !important;
    color: #0d1b2a !important;
    font-size: 17px !important;
    font-weight: bold !important;
    border-radius: 10px !important;
    padding: 10px 20px !important;
    border: none !important;
}
.stButton>button:hover {
    background-color: #cfa70c !important;
    color: white !important;
}

/* Price result box */
.result-box {
    background: rgba(46, 204, 113, 0.15);
    padding: 15px;
    border-radius: 12px;
    color: white;
    border-left: 5px solid #2ecc71;
    margin-top: 20px;
    font-size: 18px;
}
</style>
"""
st.markdown(theme_css, unsafe_allow_html=True)

st.title(" Car Price Prediction App")

st.write("<h4>Fill in the details below</h4>", unsafe_allow_html=True)

model = pickle.load(open("car_price_model.pkl", "rb"))
columns = json.load(open("model/columns.json"))

year = st.number_input("Manufacture Year", 1990, 2024, 2015)
km_driven = st.number_input("Kilometers Driven", 0, 500000, 30000)
fuel = st.selectbox("Fuel Type", ["Petrol", "Diesel", "CNG"])
seller_type = st.selectbox("Seller Type", ["Individual", "Dealer"])
transmission = st.selectbox("Transmission", ["Manual", "Automatic"])
owner = st.selectbox("Number of Previous Owners", [0, 1, 2, 3])

input_data = pd.DataFrame([[year, km_driven, fuel, seller_type, transmission, owner]],
                          columns=['year', 'km_driven', 'fuel', 'seller_type', 'transmission', 'owner'])

input_data = pd.get_dummies(input_data)
input_data = input_data.reindex(columns=columns, fill_value=0)

if st.button("Predict Price"):
    result = model.predict(input_data)[0]

    st.markdown(
        f"<div class='result-box'>Estimated Selling Price: <b>PKR {result:,.0f}</b></div>",
        unsafe_allow_html=True
    )
