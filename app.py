import streamlit as st
import numpy as np
import joblib

model = joblib.load('models/model.pkl')

st.title("Credit Card Fraud Detection")
st.write("Enter transaction details below to predict fraud.")

amount = st.number_input("Transaction Amount:", min_value=0.0)
time = st.number_input("Time (seconds since first transaction)", min_value=0.0)
scaled_amount = (amount - 88.0)/ 250.0
scaled_time = (time - 94814.0)/ 47488.0
pca_features = np.zeros(28)

input_data = np.array([scaled_amount, scaled_time] + list(pca_features)).reshape(1,-1)

if st.button("Predict"):
    prediction = model.predict(input_data)[0]
    try:

        proba = model.predict_proba(input_data)
        fraud_probability = proba[0][1]
        st.write(f"Fraud Probability:): {fraud_probability:.2f}")
    except AttributeError:
        st.write(f"Fraud probability not available for this model.")
    if prediction == 1:
        st.error(f"Fradulent Transaction Detected!")
    else:
        st.success(f"Legitimate Transaction.")