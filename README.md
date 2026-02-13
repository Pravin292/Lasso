# 🏥 Health Risk Score Predictor

A beautiful, modern Streamlit web application that predicts health risk scores based on various health metrics using Machine Learning.

![Health Risk Predictor](https://img.shields.io/badge/Python-3.9+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.0+-red.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

## 📋 Overview

This application uses a Linear Regression model to predict health risk scores based on 11 different health and lifestyle parameters. The model achieves an **85.25% accuracy (R² score)** and provides color-coded risk assessments with personalized health recommendations.

## ✨ Features

- **Modern UI Design**: Beautiful gradient interface with glassmorphism effects
- **Comprehensive Health Assessment**: Analyzes 11 different health parameters
- **Real-time Predictions**: Instant health risk score calculations
- **Color-coded Risk Levels**:
  - 🟢 **Low Risk** (< 120): Green
  - 🟠 **Moderate Risk** (120-160): Orange
  - 🔴 **High Risk** (> 160): Red
- **Personalized Recommendations**: Tailored health advice based on your risk score
- **User-Friendly Interface**: Intuitive number inputs and dropdowns

## 🚀 Installation

### Prerequisites

- Python 3.9 or higher
- pip package manager

### Setup

1. **Clone or download this repository**

2. **Navigate to the project directory**
   ```bash
   cd "Lasso Ds"
   ```

3. **Install required dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## 💻 Usage

1. **Start the application**
   ```bash
   streamlit run app.py
   ```

2. **Open your browser**
   - The app will automatically open at `http://localhost:8501`
   - Or manually navigate to the URL shown in the terminal

3. **Enter your health metrics**
   - Fill in all 11 health parameters
   - Click "🔮 Predict Health Risk Score"
   - View your personalized health risk assessment

## 📊 Input Parameters

The model analyzes the following health metrics:

### Basic Information
- **Age**: 18-100 years
- **BMI (Body Mass Index)**: 15.0-40.0
- **Blood Pressure**: 80-200 mmHg
- **Cholesterol**: 150-300 mg/dL
- **Glucose Level**: 70-180 mg/dL
- **Insulin Level**: 2-25 μU/mL

### Lifestyle Factors
- **Heart Rate**: 60-100 bpm
- **Activity Level**: 0-10 scale
- **Diet Quality**: 0-10 scale
- **Smoking Status**: Yes/No
- **Alcohol Intake**: 0-5 drinks/week

## 🤖 Model Information

- **Algorithm**: Linear Regression
- **Training Data**: 251 patient health records
- **Features**: 11 health and lifestyle parameters
- **Target Variable**: Health Risk Score
- **Model Performance**: R² Score of 0.8525 (85.25% accuracy)

## 📁 Project Structure

```
Lasso Ds/
├── app.py                      # Main Streamlit application
├── lin_reg_model.pkl           # Trained Linear Regression model
├── patient_health_data.csv     # Training dataset (251 records)
├── requirements.txt            # Python dependencies
└── README.md                   # Project documentation
```

## 🛠️ Technologies Used

- **Python** - Programming language
- **Streamlit** - Web application framework
- **Scikit-learn** - Machine learning library
- **Pandas** - Data manipulation
- **NumPy** - Numerical computing
- **Pickle** - Model serialization

## 📈 How It Works

1. **Data Input**: User enters their health metrics through the web interface
2. **Preprocessing**: Data is formatted into a pandas DataFrame matching the model's expected input
3. **Prediction**: The trained Linear Regression model predicts the health risk score
4. **Risk Assessment**: The score is categorized into Low/Moderate/High risk
5. **Recommendations**: Personalized health advice is displayed based on the risk level

## 🎨 UI Highlights

- **Gradient Background**: Purple-to-blue gradient for a premium look
- **Glassmorphism**: Frosted glass effect on input containers
- **Responsive Layout**: Two-column design for organized input
- **Color-coded Results**: Visual feedback with colored score displays
- **Professional Typography**: Clean, modern font choices

## ⚠️ Disclaimer

This is a **predictive model for educational purposes only** and should not replace professional medical advice. Always consult with qualified healthcare professionals for medical decisions.

## 📝 License

This project is open source and available under the MIT License.

## 👨‍💻 Development

### Retraining the Model

If you want to retrain the model with new data:

```python
import pandas as pd
from sklearn.linear_model import LinearRegression
import pickle

# Load your data
df = pd.read_csv('patient_health_data.csv')

# Prepare features and target
X = df.drop('health_risk_score', axis=1)
y = df['health_risk_score']

# Convert smoking_status to numeric
X['smoking_status'] = X['smoking_status'].map({'No': 0, 'Yes': 1})

# Train the model
model = LinearRegression()
model.fit(X, y)

# Save the model
with open('lin_reg_model.pkl', 'wb') as f:
    pickle.dump(model, f)
```

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to check the issues page.

## 📧 Contact

For questions or feedback, please open an issue in the repository.

---

**Made with ❤️ using Streamlit and Python**
