import numpy as np
import streamlit as st

st.title("Pharma AI Renal Dosage Calculator")
st.write("Enter Your Data To Calculate the Appropriate Dosage for Renal Patients")

patient_age = st.slider("Enter Age", min_value=20 , max_value=100, value=50)
patient_weight = st.number_input("Enter Weight (kg)", min_value=30 , max_value=150 , value=70)
patient_creatinine = st.number_input("Enter Serum Creatinine (mg/dl)" , min_value=0.5 , max_value=5.0 , value=1.0)

if st.button("Calculate Dosage"):
    crcl = ((140-patient_age)*patient_weight) / (72*patient_creatinine)

    if crcl > 50:
        recommendation = "Standard Dosage 500mg every 12 hours"
        st.success(f"Creatinine Clearance: {crcl:.2f} ml/min - {recommendation}")

    elif crcl < 30 :
        recommendation = "Reduced Dosage 250mg every 12 hours"
        st.warning(f"Creatinine Clearance: {crcl:.2f}ml/min - {recommendation}")

    else :
        recommendation = "Reduced Dosage 250mg every 24 hours"
        st.error(f"Creatinine Clearance: {crcl:.2f}ml/min - {recommendation}")
