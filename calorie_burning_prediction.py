import streamlit as st
import pickle
import numpy as np

# Load the saved model
with open('best_rf_model.pkl', 'rb') as f:
    model = pickle.load(f)

# App Title
st.title("Calorie Burn Predictor")

st.write("Enter your details to predict the calories burned during your workout:")

# Input widgets for user parameters
age = st.number_input("Age", min_value=20, max_value=80, value=30)
BMI = st.number_input("BMI", min_value=10.0, max_value=50.0, value=25.0, format="%.2f")
duration = st.number_input("Exercise Duration (minutes)", min_value=1, max_value=180, value=30)
heart_rate = st.number_input("Heart Rate (bpm)", min_value=60, max_value=200, value=100)
body_temp = st.number_input("Body Temperature (°C)", min_value=30.0, max_value=45.0, value=37.0, format="%.1f")
gender = st.selectbox("Gender", options=["Female", "Male"])

# Convert categorical gender to numerical (assuming the training encoded 'Gender_Male' with Female as the reference)
gender_male = 1 if gender == "Male" else 0

# Arrange input features into an array
input_features = np.array([[age, BMI, duration, heart_rate, body_temp, gender_male]])

# When the button is clicked, make a prediction
if st.button("Predict Calories Burned"):
    prediction = model.predict(input_features)
    st.success(f"Predicted Calories Burned: {round(prediction[0], 2)}")
