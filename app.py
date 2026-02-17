import streamlit as st
import pickle
import numpy as np

# Load trained model
model = pickle.load(open('final_laptop_model.pkl', 'rb'))

st.title("💻 Laptop Price Predictor")

st.write("Enter Laptop Details Below:")

ram = st.selectbox("Select RAM (GB)", [4, 8, 16, 32])
weight = st.number_input("Enter Weight (kg)", min_value=0.5, max_value=5.0, step=0.1)
ssd = st.selectbox("Select SSD Size (GB)", [128, 256, 512, 1024])

if st.button("Predict Price"):
    input_data = np.array([[ram, weight, ssd]])
    prediction = model.predict(input_data)
    st.success(f"Predicted Price: ₹ {int(prediction[0])}")
