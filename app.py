import streamlit as st
import pandas as pd
import pickle
import numpy as np

# Load the trained model
@st.cache_resource
def load_model():
    with open('lin_reg_model.pkl', 'rb') as file:
        model = pickle.load(file)
    return model

model = load_model()

# Set page configuration
st.set_page_config(
    page_title="Health Risk Predictor",
    page_icon="🏥",
    layout="wide"
)

# Custom CSS for better aesthetics
st.markdown("""
    <style>
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    .stApp {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    .css-1d391kg {
        background-color: rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(10px);
        border-radius: 10px;
        padding: 20px;
    }
    h1 {
        color: white;
        text-align: center;
        font-family: 'Inter', sans-serif;
        font-weight: 700;
    }
    h2, h3 {
        color: white;
        font-family: 'Inter', sans-serif;
    }
    .stNumberInput label, .stSelectbox label {
        color: white !important;
        font-weight: 500;
    }
    </style>
    """, unsafe_allow_html=True)

# Title
st.title("🏥 Health Risk Score Predictor")
st.markdown("<h3 style='text-align: center; color: white;'>Predict Your Health Risk Score</h3>", unsafe_allow_html=True)
st.markdown("---")

# Create two columns for better layout
col1, col2 = st.columns(2)

with col1:
    st.markdown("### 📊 Basic Information")
    age = st.number_input("Age", min_value=18, max_value=100, value=30, step=1)
    bmi = st.number_input("BMI (Body Mass Index)", min_value=15.0, max_value=40.0, value=25.0, step=0.1)
    blood_pressure = st.number_input("Blood Pressure (mmHg)", min_value=80.0, max_value=200.0, value=120.0, step=0.1)
    cholesterol = st.number_input("Cholesterol (mg/dL)", min_value=150.0, max_value=300.0, value=200.0, step=0.1)
    glucose = st.number_input("Glucose Level (mg/dL)", min_value=70.0, max_value=180.0, value=100.0, step=0.1)
    insulin = st.number_input("Insulin Level (μU/mL)", min_value=2.0, max_value=25.0, value=10.0, step=0.1)

with col2:
    st.markdown("### 🏃 Lifestyle Factors")
    heart_rate = st.number_input("Heart Rate (bpm)", min_value=60.0, max_value=100.0, value=75.0, step=0.1)
    activity_level = st.number_input("Activity Level (0-10)", min_value=0.0, max_value=10.0, value=5.0, step=0.1)
    diet_quality = st.number_input("Diet Quality (0-10)", min_value=0.0, max_value=10.0, value=5.0, step=0.1)
    
    smoking_status = st.selectbox("Smoking Status", ["No", "Yes"])
    smoking_encoded = 1 if smoking_status == "Yes" else 0
    
    alcohol_intake = st.number_input("Alcohol Intake (drinks/week)", min_value=0.0, max_value=5.0, value=1.0, step=0.1)

st.markdown("---")

# Predict button
if st.button("🔮 Predict Health Risk Score", use_container_width=True):
    # Prepare input data
    input_data = pd.DataFrame({
        'age': [age],
        'bmi': [bmi],
        'blood_pressure': [blood_pressure],
        'cholesterol': [cholesterol],
        'glucose': [glucose],
        'insulin': [insulin],
        'heart_rate': [heart_rate],
        'activity_level': [activity_level],
        'diet_quality': [diet_quality],
        'smoking_status': [smoking_encoded],
        'alcohol_intake': [alcohol_intake]
    })
    
    # Make prediction
    prediction = model.predict(input_data)[0]
    
    # Display result with styling
    st.markdown("---")
    st.markdown("### 📈 Prediction Result")
    
    # Color code based on risk level
    if prediction < 120:
        color = "#00FF00"  # Green - Low Risk
        risk_level = "Low Risk"
    elif prediction < 160:
        color = "#FFA500"  # Orange - Moderate Risk
        risk_level = "Moderate Risk"
    else:
        color = "#FF0000"  # Red - High Risk
        risk_level = "High Risk"
    
    st.markdown(f"""
        <div style='background-color: rgba(255, 255, 255, 0.2); 
                    backdrop-filter: blur(10px);
                    border-radius: 15px; 
                    padding: 30px; 
                    text-align: center;
                    border: 3px solid {color};'>
            <h2 style='color: white; margin: 0;'>Your Health Risk Score</h2>
            <h1 style='color: {color}; font-size: 60px; margin: 10px 0;'>{prediction:.2f}</h1>
            <h3 style='color: white; margin: 0;'>Risk Level: {risk_level}</h3>
        </div>
        """, unsafe_allow_html=True)
    
    # Additional information
    st.markdown("---")
    st.markdown("### 💡 Recommendations")
    if prediction < 120:
        st.success("✅ Great! Your health risk score is low. Keep maintaining your healthy lifestyle!")
    elif prediction < 160:
        st.warning("⚠️ Your health risk score is moderate. Consider improving your diet and exercise routine.")
    else:
        st.error("🚨 Your health risk score is high. Please consult with a healthcare professional.")

# Footer
st.markdown("---")
st.markdown("<p style='text-align: center; color: white; opacity: 0.7;'>Disclaimer: This is a predictive model and should not replace professional medical advice.</p>", unsafe_allow_html=True)
