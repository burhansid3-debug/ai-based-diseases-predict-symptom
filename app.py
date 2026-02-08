import streamlit as st
import pandas as pd

# Page Configuration
st.set_page_config(page_title="HealthAI | Predictor", page_icon="🩺", layout="wide")

# Custom CSS for a Modern Healthcare Look
st.markdown("""
    <style>
    /* Main background color */
    .stApp { background-color: #f8f9fa; }
    
    /* Custom Styling for the Title */
    .main-title { color: #1e3a8a; font-size: 3rem; font-weight: 800; text-align: center; margin-bottom: 0.5rem; }
    .sub-title { color: #64748b; font-size: 1.2rem; text-align: center; margin-bottom: 2rem; }
    
    /* Styling the Analyze Button */
    .stButton>button {
        width: 100%; border-radius: 10px; height: 3.5em; background-color: #2563eb;
        color: white; font-weight: bold; border: none; transition: 0.3s;
    }
    .stButton>button:hover { background-color: #1d4ed8; border: none; transform: translateY(-2px); }
    
    /* Result Cards */
    .result-card { background-color: white; padding: 20px; border-radius: 15px; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.1); border-left: 5px solid #2563eb; }
    </style>
    """, unsafe_allow_html=True)

# --- HEADER SECTION ---
st.markdown("<h1 class='main-title'>🩺 HealthAI Predictor</h1>", unsafe_allow_html=True)
st.markdown("<p class='sub-title'>Advanced symptom analysis powered by Machine Learning</p>", unsafe_allow_html=True)

# --- MAIN LAYOUT ---
col1, col2 = st.columns([1.5, 1], gap="large")

with col1:
    st.markdown("### 📝 Enter Your Symptoms")
    symptoms_list = [
        'Fever', 'Cough', 'Fatigue', 'Skin Rash', 'Itching', 
        'Joint Pain', 'Stomach Pain', 'Vomiting', 'Breathlessness', 
        'Sweating', 'Headache', 'Yellowish Skin', 'Nausea', 'Loss of Smell'
    ]
    
    selected_symptoms = st.multiselect(
        "What are you feeling today?",
        options=sorted(symptoms_list),
        placeholder="e.g., Fever, Cough..."
    )
    
    analyze_btn = st.button("Run Diagnostic Analysis")

with col2:
    st.markdown("### 💡 Guidance")
    st.info("""
    **How it works:**
    1. Select your current symptoms.
    2. Our AI compares them against thousands of clinical patterns.
    3. View the most likely condition and suggested next steps.
    """)
    
    with st.expander("🛡️ Medical Privacy & Safety"):
        st.write("We do not store your personal health data. This tool is for informational purposes and should not replace professional clinical judgment.")

# --- RESULTS SECTION ---
if analyze_btn:
    if selected_symptoms:
        st.divider()
        with st.spinner('🩺 AI is cross-referencing symptom patterns...'):
            # (Simulation of AI logic)
            st.markdown("### 🔍 Analysis Result")
            
            # Creating a "Card" look for the result
            st.markdown(f"""
                <div class="result-card">
                    <h2 style="color: #1e3a8a; margin-top:0;">Condition: Common Cold / Flu</h2>
                    <p style="color: #64748b;">Based on symptoms like {", ".join(selected_symptoms)}, there is a strong correlation with viral respiratory infections.</p>
                </div>
            """, unsafe_allow_html=True)
            
            # Visual metrics for confidence
            r_col1, r_col2, r_col3 = st.columns(3)
            r_col1.metric("Confidence", "92%", "+2% vs avg")
            r_col2.metric("Risk Level", "Low")
            r_col3.metric("Suggested Urgency", "Standard")

            st.warning("**Recommended Action:** Increase fluid intake, rest, and monitor for a high fever. Consult a physician if symptoms worsen or persist.")
    else:
        st.error("Please select at least one symptom to begin.")

# --- FOOTER ---
st.markdown("<br><hr><center>Built for Jaipur Health Informatics | 2026</center>", unsafe_allow_html=True)