import streamlit as st
import pandas as pd
import joblib

st.set_page_config(page_title="Prediction", page_icon="🤖", layout="wide")

# -----------------------------
# Load CSS
# -----------------------------
def load_css():
    with open("style.css", "r", encoding="utf-8") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()

# -----------------------------
# Load model
# -----------------------------
@st.cache_resource
def load_model():
    return joblib.load("model.pkl")

model = load_model()

# -----------------------------
# Default values
# -----------------------------
DEFAULT_VALUES = {
    "month": "September",
    "age": 30,
    "occupation": "Scientist",
    "annual_income": 50000.0,
    "monthly_inhand_salary": 4000.0,
    "num_of_loan": 2,
    "outstanding_debt": 800.0,
    "credit_utilization_ratio": 30.0,
    "num_of_delayed_payment": 5.0,
    "payment_of_min_amount": "Yes",
    "payment_behaviour": "Low_spent_Small_value_payments",
    "num_bank_accounts": 3,
    "num_credit_card": 4,
    "interest_rate": 8.0,
    "type_of_loan": "Auto Loan",
    "delay_from_due_date": 10,
    "changed_credit_limit": 5.0,
    "num_credit_inquiries": 4,
    "credit_history_age": 240,
    "total_emi_per_month": 100.0,
    "amount_invested_monthly": 150.0,
    "monthly_balance": 300.0
}

GOOD_PROFILE = {
    "month": "September",
    "age": 35,
    "occupation": "Engineer",
    "annual_income": 85000.0,
    "monthly_inhand_salary": 7000.0,
    "num_of_loan": 1,
    "outstanding_debt": 350.0,
    "credit_utilization_ratio": 22.0,
    "num_of_delayed_payment": 1.0,
    "payment_of_min_amount": "No",
    "payment_behaviour": "Low_spent_Large_value_payments",
    "num_bank_accounts": 3,
    "num_credit_card": 2,
    "interest_rate": 5.0,
    "type_of_loan": "Mortgage Loan",
    "delay_from_due_date": 2,
    "changed_credit_limit": 2.0,
    "num_credit_inquiries": 2,
    "credit_history_age": 300,
    "total_emi_per_month": 80.0,
    "amount_invested_monthly": 400.0,
    "monthly_balance": 1200.0
}

STANDARD_PROFILE = {
    "month": "September",
    "age": 29,
    "occupation": "Teacher",
    "annual_income": 42000.0,
    "monthly_inhand_salary": 3200.0,
    "num_of_loan": 3,
    "outstanding_debt": 1400.0,
    "credit_utilization_ratio": 42.0,
    "num_of_delayed_payment": 6.0,
    "payment_of_min_amount": "Yes",
    "payment_behaviour": "Low_spent_Medium_value_payments",
    "num_bank_accounts": 4,
    "num_credit_card": 4,
    "interest_rate": 11.0,
    "type_of_loan": "Personal Loan",
    "delay_from_due_date": 10,
    "changed_credit_limit": 6.0,
    "num_credit_inquiries": 5,
    "credit_history_age": 180,
    "total_emi_per_month": 180.0,
    "amount_invested_monthly": 100.0,
    "monthly_balance": 250.0
}

BAD_PROFILE = {
    "month": "September",
    "age": 24,
    "occupation": "Mechanic",
    "annual_income": 18000.0,
    "monthly_inhand_salary": 1200.0,
    "num_of_loan": 8,
    "outstanding_debt": 4200.0,
    "credit_utilization_ratio": 78.0,
    "num_of_delayed_payment": 14.0,
    "payment_of_min_amount": "Yes",
    "payment_behaviour": "High_spent_Small_value_payments",
    "num_bank_accounts": 8,
    "num_credit_card": 9,
    "interest_rate": 24.0,
    "type_of_loan": "Payday Loan",
    "delay_from_due_date": 28,
    "changed_credit_limit": 18.0,
    "num_credit_inquiries": 14,
    "credit_history_age": 48,
    "total_emi_per_month": 650.0,
    "amount_invested_monthly": 20.0,
    "monthly_balance": 40.0
}

# -----------------------------
# Session state init
# -----------------------------
for key, value in DEFAULT_VALUES.items():
    if key not in st.session_state:
        st.session_state[key] = value

def apply_profile(profile_dict):
    for key, value in profile_dict.items():
        st.session_state[key] = value

def reset_profile():
    for key, value in DEFAULT_VALUES.items():
        st.session_state[key] = value

# -----------------------------
# Header
# -----------------------------
st.markdown("""
<div class="hero-box">
    <div class="badge-row">
        <span class="badge-chip">🤖 Live Prediction</span>
        <span class="badge-chip">💳 Smart Inputs</span>
        <span class="badge-chip">⚡ Instant Result</span>
    </div>
    <div class="hero-title">Credit Mix Prediction</div>
    <div class="hero-subtitle">
        Enter the most important customer financial details and get an instant credit profile prediction.
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="divider-space"></div>', unsafe_allow_html=True)

# -----------------------------
# Top summary cards
# -----------------------------
top1, top2, top3 = st.columns(3)

with top1:
    st.markdown("""
    <div class="stat-card">
        <div class="stat-title">Best Model</div>
        <div class="stat-value">Random Forest</div>
        <div class="stat-delta-up">▲ High prediction power</div>
    </div>
    """, unsafe_allow_html=True)

with top2:
    st.markdown("""
    <div class="stat-card">
        <div class="stat-title">Model Accuracy</div>
        <div class="stat-value">96%</div>
        <div class="stat-delta-up">▲ Strong classification</div>
    </div>
    """, unsafe_allow_html=True)

with top3:
    st.markdown("""
    <div class="stat-card">
        <div class="stat-title">Prediction Type</div>
        <div class="stat-value">3 Classes</div>
        <div class="stat-delta-up">▲ Good / Standard / Bad</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown('<div class="divider-space"></div>', unsafe_allow_html=True)

# -----------------------------
# Scenario buttons
# -----------------------------
st.markdown("""
<div class="section-box">
    <div class="section-title">🎭 Quick Scenario Autofill</div>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="divider-space"></div>', unsafe_allow_html=True)

s1, s2, s3, s4 = st.columns(4)

with s1:
    if st.button("🟢 Autofill Good", key="good_profile_btn"):
        apply_profile(GOOD_PROFILE)

with s2:
    if st.button("🟡 Autofill Standard", key="standard_profile_btn"):
        apply_profile(STANDARD_PROFILE)

with s3:
    if st.button("🔴 Autofill Bad", key="bad_profile_btn"):
        apply_profile(BAD_PROFILE)

with s4:
    if st.button("🔄 Reset Inputs", key="reset_btn"):
        reset_profile()

st.markdown('<div class="divider-space"></div>', unsafe_allow_html=True)

# -----------------------------
# Input section
# -----------------------------
st.markdown("""
<div class="section-box">
    <div class="section-title">📝 Basic Customer Inputs</div>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="divider-space"></div>', unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    age = st.number_input("Age", min_value=18, max_value=100, key="age")
    occupation = st.selectbox("Occupation", [
        "Scientist", "Teacher", "Engineer", "Entrepreneur", "Developer",
        "Lawyer", "Media_Manager", "Doctor", "Journalist", "Manager",
        "Accountant", "Musician", "Mechanic", "Writer", "Architect"
    ], key="occupation")
    annual_income = st.number_input("Annual Income", min_value=0.0, key="annual_income")
    monthly_inhand_salary = st.number_input("Monthly Inhand Salary", min_value=0.0, key="monthly_inhand_salary")
    num_of_loan = st.number_input("Number of Loans", min_value=0, max_value=15, key="num_of_loan")

with col2:
    outstanding_debt = st.number_input("Outstanding Debt", min_value=0.0, key="outstanding_debt")
    credit_utilization_ratio = st.number_input("Credit Utilization Ratio", min_value=0.0, max_value=100.0, key="credit_utilization_ratio")
    num_of_delayed_payment = st.number_input("Number of Delayed Payments", min_value=0.0, key="num_of_delayed_payment")
    payment_of_min_amount = st.selectbox("Payment of Minimum Amount", ["Yes", "No"], key="payment_of_min_amount")
    payment_behaviour = st.selectbox("Payment Behaviour", [
        "Low_spent_Small_value_payments",
        "Low_spent_Medium_value_payments",
        "Low_spent_Large_value_payments",
        "High_spent_Small_value_payments",
        "High_spent_Medium_value_payments",
        "High_spent_Large_value_payments"
    ], key="payment_behaviour")

st.markdown('<div class="divider-space"></div>', unsafe_allow_html=True)

with st.expander("⚙️ Advanced Inputs"):
    adv1, adv2, adv3 = st.columns(3)

    with adv1:
        month = st.selectbox("Month", [
            "January", "February", "March", "April", "May", "June",
            "July", "August", "September", "October", "November", "December"
        ], key="month")
        num_bank_accounts = st.number_input("Number of Bank Accounts", min_value=0, max_value=20, key="num_bank_accounts")
        num_credit_card = st.number_input("Number of Credit Cards", min_value=0, max_value=20, key="num_credit_card")
        interest_rate = st.number_input("Interest Rate", min_value=0.0, max_value=100.0, key="interest_rate")

    with adv2:
        type_of_loan = st.selectbox("Type of Loan", [
            "Auto Loan", "Credit-Builder Loan", "Personal Loan",
            "Home Equity Loan", "Mortgage Loan", "Student Loan",
            "Payday Loan", "Debt Consolidation Loan"
        ], key="type_of_loan")
        delay_from_due_date = st.number_input("Delay from Due Date", min_value=0, key="delay_from_due_date")
        changed_credit_limit = st.number_input("Changed Credit Limit", min_value=0.0, key="changed_credit_limit")
        num_credit_inquiries = st.number_input("Number of Credit Inquiries", min_value=0, max_value=50, key="num_credit_inquiries")

    with adv3:
        credit_history_age = st.number_input("Credit History Age (Months)", min_value=0, key="credit_history_age")
        total_emi_per_month = st.number_input("Total EMI per Month", min_value=0.0, key="total_emi_per_month")
        amount_invested_monthly = st.number_input("Amount Invested Monthly", min_value=0.0, key="amount_invested_monthly")
        monthly_balance = st.number_input("Monthly Balance", key="monthly_balance")

st.markdown('<div class="divider-space"></div>', unsafe_allow_html=True)

# -----------------------------
# Predict button
# -----------------------------
predict_col1, predict_col2, predict_col3 = st.columns([1, 2, 1])

with predict_col2:
    predict_clicked = st.button("🚀 Predict Credit Mix", key="predict_btn")

# -----------------------------
# Prediction
# -----------------------------
if predict_clicked:
    input_data = pd.DataFrame({
        "Month": [st.session_state["month"]],
        "Age": [st.session_state["age"]],
        "Occupation": [st.session_state["occupation"]],
        "Annual_Income": [st.session_state["annual_income"]],
        "Monthly_Inhand_Salary": [st.session_state["monthly_inhand_salary"]],
        "Num_Bank_Accounts": [st.session_state["num_bank_accounts"]],
        "Num_Credit_Card": [st.session_state["num_credit_card"]],
        "Interest_Rate": [st.session_state["interest_rate"]],
        "Num_of_Loan": [st.session_state["num_of_loan"]],
        "Type_of_Loan": [st.session_state["type_of_loan"]],
        "Delay_from_due_date": [st.session_state["delay_from_due_date"]],
        "Num_of_Delayed_Payment": [st.session_state["num_of_delayed_payment"]],
        "Changed_Credit_Limit": [st.session_state["changed_credit_limit"]],
        "Num_Credit_Inquiries": [st.session_state["num_credit_inquiries"]],
        "Outstanding_Debt": [st.session_state["outstanding_debt"]],
        "Credit_Utilization_Ratio": [st.session_state["credit_utilization_ratio"]],
        "Credit_History_Age": [st.session_state["credit_history_age"]],
        "Payment_of_Min_Amount": [st.session_state["payment_of_min_amount"]],
        "Total_EMI_per_month": [st.session_state["total_emi_per_month"]],
        "Amount_invested_monthly": [st.session_state["amount_invested_monthly"]],
        "Payment_Behaviour": [st.session_state["payment_behaviour"]],
        "Monthly_Balance": [st.session_state["monthly_balance"]],
    })

    prediction = model.predict(input_data)[0]

    prob_df = None
    if hasattr(model, "predict_proba"):
        probabilities = model.predict_proba(input_data)[0]
        class_names = model.classes_
        prob_df = pd.DataFrame({
            "Class": class_names,
            "Probability": probabilities
        }).sort_values(by="Probability", ascending=False)

    st.markdown('<div class="divider-space"></div>', unsafe_allow_html=True)

    if prediction == "Good":
        st.balloons()
        st.markdown("""
        <div class="result-good">
            <div class="result-title">✅ Prediction: GOOD</div>
            <div class="result-text">
                This customer appears to have a strong and stable credit profile.<br>
                Financial behavior indicates lower risk and healthier credit quality.
            </div>
            <div class="result-trend-up">▲ Positive financial outlook</div>
        </div>
        """, unsafe_allow_html=True)

    elif prediction == "Standard":
        st.markdown("""
        <div class="result-standard">
            <div class="result-title">⚠️ Prediction: STANDARD</div>
            <div class="result-text">
                This customer shows a moderate credit profile.<br>
                The financial behavior is acceptable, but there may still be room for improvement.
            </div>
            <div class="result-trend-mid">➜ Moderate stability</div>
        </div>
        """, unsafe_allow_html=True)

    elif prediction == "Bad":
        st.snow()
        st.markdown("""
        <div class="result-bad">
            <div class="result-title">🚨 Prediction: BAD</div>
            <div class="result-text">
                This customer appears to have a weak credit profile.<br>
                Financial indicators suggest higher risk and lower credit quality.
            </div>
            <div class="result-trend-down">▼ Warning: high financial risk</div>
        </div>
        """, unsafe_allow_html=True)

    if prob_df is not None:
        st.markdown('<div class="divider-space"></div>', unsafe_allow_html=True)

        st.markdown("""
        <div class="section-box">
            <div class="section-title">📊 Prediction Confidence</div>
        </div>
        """, unsafe_allow_html=True)

        for _, row in prob_df.iterrows():
            st.write(f"**{row['Class']}**")
            st.progress(float(row["Probability"]))
            st.write(f"{row['Probability']:.2%}")

    st.markdown('<div class="divider-space"></div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="small-note">
        The prediction is generated using the trained Random Forest model based on the entered financial attributes.
    </div>
    """, unsafe_allow_html=True)