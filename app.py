import streamlit as st
import pickle
import numpy as np

st.set_page_config(page_title="Diabetes Prediction", page_icon="🩺")

st.title("🩺 Diabetes Prediction App")

st.write("Enter the health parameters below:")

# load model
model = pickle.load(open("model.pkl", "rb"))

preg = st.number_input("Pregnancies", 0, 20, 1)
glucose = st.number_input("Glucose", 0, 300, 120)
bp = st.number_input("Blood Pressure", 0, 200, 70)
skin = st.number_input("Skin Thickness", 0, 100, 20)
insulin = st.number_input("Insulin", 0, 900, 80)
bmi = st.number_input("BMI", 0.0, 70.0, 25.0)
dpf = st.number_input("Diabetes Pedigree Function", 0.0, 3.0, 0.5)
age = st.number_input("Age", 1, 120, 30)

if st.button("Predict"):
    X = np.array([[preg, glucose, bp, skin, insulin, bmi, dpf, age]])
    pred = model.predict(X)[0]

    if pred == 1:
        st.error("❌ HIGH RISK: You may have diabetes!")
    else:
        st.success("✅ LOW RISK: You are safe!")


