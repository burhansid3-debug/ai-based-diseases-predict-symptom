import streamlit as st
import pandas as pd

# Page Configuration
st.set_page_config(page_title="AI Disease Predictor", page_icon="🏥", layout="centered")

# Custom CSS for a clean look
st.markdown("""
    <style>
    .main { background-color: #f5f7f9; }
    .stButton>button { width: 100%; border-radius: 5px; height: 3em; background-color: #007bff; color: white; }
    </style>
    """, unsafe_allow_html=True)

st.title("🏥 AI-Powered Disease Predictor")
st.write("Select the symptoms you are experiencing to see a preliminary analysis.")

# --- SIDEBAR / INFO ---
st.sidebar.header("About")
st.sidebar.info("This AI model uses a Random Forest algorithm to match symptoms to potential conditions.")
st.sidebar.warning("⚠️ **Disclaimer:** This is not a medical diagnosis. Please consult a doctor for professional advice.")

# --- SYMPTOM SELECTION ---
# In a real app, this list would come from your dataset (X.columns)
symptoms_list = [
    'Fever', 'Cough', 'Fatigue', 'Skin Rash', 'Itching', 
    'Joint Pain', 'Stomach Pain', 'Vomiting', 'Breathlessness', 
    'Sweating', 'Headache', 'Yellowish Skin', 'Nausea'
]

st.subheader("Select Symptoms")
selected_symptoms = st.multiselect(
    "Search and select symptoms:",
    options=symptoms_list,
    help="You can select multiple symptoms"
)

# --- PREDICTION LOGIC ---
if st.button("Analyze Symptoms"):
    if len(selected_symptoms) > 0:
        with st.spinner('Analyzing patterns...'):
            # 1. Convert selected symptoms into a format the model understands (0s and 1s)
            # input_vector = [1 if s in selected_symptoms else 0 for s in symptoms_list]
            
            # 2. Placeholder for Model Prediction (Replace this with model.predict())
            # prediction = model.predict([input_vector])
            
            # Simulation for demonstration:
            st.success("Analysis Complete")
            
            col1, col2 = st.columns(2)
            with col1:
                st.metric(label="Primary Prediction", value="Common Cold")
            with col2:
                st.metric(label="Confidence Score", value="88%")
            
            st.info("**Recommended Action:** Rest, stay hydrated, and monitor your temperature. If symptoms persist for more than 7 days, see a GP.")
    else:
        st.error("Please select at least one symptom to run the prediction.")

# --- FOOTER ---
st.markdown("---")
st.caption("Powered by Machine Learning | 2026 HealthTech Solutions")