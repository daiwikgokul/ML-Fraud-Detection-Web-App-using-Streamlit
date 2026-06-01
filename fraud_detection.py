import streamlit as st
import pandas as pd
import joblib
model = joblib.load('fraud_detection_model.pkl')
st.title("Fraud Detection Prediction App")
st.markdown("Enter transaction details and use predict button to check if the transaction is fraudulent or not.")
st.divider()
transaction_type = st.selectbox(
    "Select Transaction Type",
    ['CASH_OUT', 'PAYMENT', 'TRANSFER', 'DEPOSIT']
)
amount = st.number_input("Amount", min_value=0.0, value=1000.0)
oldbalanceorg = st.number_input(
    "Old Balance (Sender)",
    min_value=0.0,
    value=10000.0
)
newbalanceorg = st.number_input(
    "New Balance (Sender)",
    min_value=0.0,
    value=9000.0
)
oldbalancedest = st.number_input(
    "Old Balance (Receiver)",
    min_value=0.0,
    value=0.0
)
newbalancedest = st.number_input(
    "New Balance (Receiver)",
    min_value=0.0,
    value=0.0
)
if st.button("Predict"):
    input_data = pd.DataFrame([{
        "type": transaction_type,
        "amount": amount,
        "oldbalanceOrg": oldbalanceorg,
        "newbalanceOrig": newbalanceorg,
        "oldbalanceDest": oldbalancedest,
        "newbalanceDest": newbalancedest
    }])
    prediction = model.predict(input_data)[0]
    st.subheader(f"Prediction Result: '{int(prediction)}'")
    if prediction == 1:
        st.error("The transaction is predicted to be fraudulent.")
    else:
        st.success("The transaction is predicted to be non-fraudulent.")