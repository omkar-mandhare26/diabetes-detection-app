import streamlit as st
import numpy as np
import pickle

st.set_page_config(layout="wide")

st.title("Diabetes Prediction")
st.write("---")

gender_map = {
    "Female": 0,
    "Male": 1,
    "Other": 2
}

gender_value = gender_map[st.radio(
    "Please select your age",
    ["Female", "Male", "Other"]
)]

age = st.text_input("Please enter your age")

yes_no_map = {
    "Yes": 1,
    "No": 0
}

hypertension = yes_no_map[st.radio("Do you have any hypentension issues (Yes or No)", ["Yes", "No"])]
heart_disease = yes_no_map[st.radio("Do you have any heart diesease (Yes or No)", ["Yes", "No"])]

smoking_history_map = {
    "Never": 4,
    "No Info": 0,
    "Current": 1,
    "Former": 3,
    "Ever": 2,
    "Not Current": 5,
}

smoking_history_value = smoking_history_map[st.radio(
    "Please select your smoking history",
    ["Never", "No Info", "Current", "Former", "Ever", "Not Current"]
)]


bmi = st.text_input("Please enter your BMI")
Hba1c_level = st.text_input("Please enter your HbA1c level")
blood_glucose_level = st.text_input("Please enter your blood glucose level")


# Prediction Code
with open("diabetes_model.pkl", "rb") as f:
    model = pickle.load(f)

def to_int(value, field_name):
    if value.strip() == "":
        st.error(f"{field_name} is required.")
        st.stop()
    if not value.isdigit():
        st.error(f"{field_name} must be an integer.")
        st.stop()
    return int(value)

def to_float(value, field_name):
    try:
        return float(value)
    except:
        st.error(f"{field_name} must be a number.")
        st.stop()

def predict_diabetes():
    user_data = np.array([[
            gender_value,
            to_float(age, "Age"),
            hypertension,
            heart_disease,
            smoking_history_value,
            to_float(bmi, "BMI"),
            to_float(Hba1c_level, "HbA1c level"),
            to_int(blood_glucose_level, "Blood glucose level")
        ]])
    prediction = model.predict(user_data)
    msg = "do" if prediction[0] else "don't"
    st.header(f"You {msg} have diabetes")

if st.button("Predict"):
    predict_diabetes()