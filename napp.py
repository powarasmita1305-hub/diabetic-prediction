import streamlit as st
import pandas as pd
import pickle as pkl

# ---------- PAGE CONFIG ----------
st.set_page_config(
    page_title="Diabetes Risk Predictor",
    page_icon="🩺",
    layout="centered"
)

# ---------- LOAD MODEL ----------
scaler = pkl.load(open('scaler.pkl', 'rb'))
model = pkl.load(open('model.pkl', 'rb'))

# ---------- CUSTOM STYLE ----------
st.markdown("""
    <style>
    .main {
        background-color: #0f172a;
    }
    h1 {
        color: #38bdf8;
        text-align: center;
    }
    .stButton>button {
        background-color: #22c55e;
        color: white;
        font-size: 18px;
        border-radius: 10px;
        height: 3em;
        width: 100%;
    }
    .result-box {
        padding: 20px;
        border-radius: 12px;
        text-align: center;
        font-size: 20px;
        font-weight: bold;
    }
    </style>
""", unsafe_allow_html=True)

# ---------- TITLE ----------
st.title("🩺 Diabetes Risk Prediction System")
st.write("Fill in patient details to predict diabetes risk instantly.")

st.divider()

# ---------- INPUT UI (TWO COLUMNS) ----------
col1, col2 = st.columns(2)

with col1:
    gender = st.selectbox("Gender", ['Female', 'Male', 'Other'])
    age = st.number_input("Age", 0, 100, 50)
    hypertension = st.selectbox("Hypertension", ["Yes", "No"])
    heart_disease = st.selectbox("Heart Disease", ["Yes", "No"])

with col2:
    smoking_history = st.selectbox(
        "Smoking History",
        ['never', 'No Info', 'former', 'not current', 'ever', 'current']
    )
    bmi = st.number_input("BMI", 20, 50, 28)
    HbA1c_level = st.number_input("HbA1c Level", 5.0, 10.0, 6.6, step=0.1)
    blood_glucose_level = st.number_input("Blood Glucose Level", 25, 500, 200)

st.divider()

# ---------- ENCODING ----------
if gender == 'Female':
    gender = 0
elif gender == 'Male':
    gender = 1
else:
    gender = 2

if smoking_history == 'never':
    smoking_history = 0
elif smoking_history == 'No Info':
    smoking_history = 1
elif smoking_history == 'former' or smoking_history == 'not current':
    smoking_history = 2
elif smoking_history == 'ever':
    smoking_history = 3
else:
    smoking_history = 4

hypertension = 1 if hypertension == "Yes" else 0
heart_disease = 1 if heart_disease == "Yes" else 0

# ---------- PREDICTION ----------
if st.button("🔍 Predict Risk"):

    myinput = [[gender, age, hypertension, heart_disease,
                smoking_history, bmi, HbA1c_level, blood_glucose_level]]

    columns = ['gender', 'age', 'hypertension', 'heart_disease',
               'smoking_history', 'bmi', 'HbA1c_level', 'blood_glucose_level']

    data = pd.DataFrame(myinput, columns=columns)
    data_scaled = scaler.transform(data)
    result = model.predict(data_scaled)

    st.divider()

    # ---------- RESULT UI ----------
    if result[0] == 1:
        st.markdown(
            "<div style='background-color:#ef4444;color:white;' class='result-box'>⚠️ High Risk: Patient is Diabetic</div>",
            unsafe_allow_html=True
        )
    else:
        st.markdown(
            "<div style='background-color:#22c55e;color:white;' class='result-box'>✅ Low Risk: Patient is Not Diabetic</div>",
            unsafe_allow_html=True
        )