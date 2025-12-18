import streamlit as st
import pandas as pd
import os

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
    text-align: center;
    font-family: 'Poppins', sans-serif;
    font-weight: 900;
}

/* Inputs */
.stTextInput > div, .stTextArea > div, .stSlider > div {
    background: #e0e5ec !important;
    padding: 14px !important;
    border-radius: 12px !important;
    box-shadow: 3px 3px 8px #0d1b2a55 !important;
}

/* Labels */
label {
    color: #f1c40f !important;
    font-weight: 600 !important;
}

/* Buttons */
.stButton>button {
    background-color: #f1c40f !important;
    color: #0d1b2a !important;
    border-radius: 12px !important;
    padding: 10px 24px !important;
    font-size: 17px !important;
    font-weight: bold !important;
    border: none !important;
}
.stButton>button:hover {
    background-color: #cfa70c !important;
    color: white !important;
}

/* Dataframe box */
.stDataFrame {
    background: #ffffff !important;
    border-radius: 12px !important;
    padding: 15px !important;
}

/* Success message */
.success-msg {
    background: rgba(46, 204, 113, 0.2);
    padding: 12px;
    border-left: 5px solid #2ecc71;
    border-radius: 10px;
}
</style>
"""
st.markdown(theme_css, unsafe_allow_html=True)

st.title("Student Feedback Collection System")

if not os.path.exists("feedback.csv"):
    df = pd.DataFrame(columns=[
        "Name",
        "Email",
        "Usability_Feedback",
        "Accuracy_Rating",
        "Improvement_Suggestions"
    ])
    df.to_csv("feedback.csv", index=False)

st.header("Submit Your Feedback")

name = st.text_input("Your Name")
email = st.text_input("Email Address")
usability = st.text_area("How easy was the model to use?")
accuracy = st.slider("Accuracy Rating (1 = Poor, 5 = Excellent)", 1, 5)
suggestions = st.text_area("Suggestions to Improve the Model")

def clean_text(text):
    return text.replace(",", " ")

if st.button("Submit Feedback"):
    new_data = pd.DataFrame([[
        clean_text(name),
        clean_text(email),
        clean_text(usability),
        accuracy,
        clean_text(suggestions)
    ]], 
    columns=[
        "Name", "Email", "Usability_Feedback",
        "Accuracy_Rating", "Improvement_Suggestions"
    ])

    new_data.to_csv("feedback.csv", mode='a', header=False, index=False)

    st.markdown("<div class='success-msg'>🌟 Thank you! Your feedback has been recorded.</div>",
                unsafe_allow_html=True)

