import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="EDA Insights", page_icon="📊", layout="wide")

# -----------------------------
# Load CSS
# -----------------------------
def load_css():
    with open("style.css", "r", encoding="utf-8") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()

# -----------------------------
# Load and clean data
# -----------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("test.csv")

    # Drop irrelevant columns
    df = df.drop(columns=["ID", "Customer_ID", "Name", "SSN"])

    # Clean Age
    df["Age"] = df["Age"].astype(str).str.replace("_", "", regex=False)
    df["Age"] = pd.to_numeric(df["Age"], errors="coerce")

    # Clean Occupation
    df["Occupation"] = df["Occupation"].replace("_______", None)

    # Convert Credit_History_Age to months
    def convert_credit_history(x):
        try:
            parts = str(x).split(" ")
            years = int(parts[0])
            months = int(parts[3])
            return years * 12 + months
        except:
            return None

    df["Credit_History_Age"] = df["Credit_History_Age"].apply(convert_credit_history)

    # Fill missing values
    num_cols = df.select_dtypes(include=["float64", "int64"]).columns
    cat_cols = df.select_dtypes(include=["object"]).columns

    for col in num_cols:
        df[col] = df[col].fillna(df[col].median())

    for col in cat_cols:
        df[col] = df[col].fillna(df[col].mode()[0])

    # Remove invalid target
    df = df[df["Credit_Mix"] != "_"]

    # Clean Annual_Income
    df["Annual_Income"] = df["Annual_Income"].astype(str).str.replace("_", "", regex=False)
    df["Annual_Income"] = pd.to_numeric(df["Annual_Income"], errors="coerce")
    df["Annual_Income"] = df["Annual_Income"].fillna(df["Annual_Income"].median())

    # Clean Monthly_Inhand_Salary
    df["Monthly_Inhand_Salary"] = pd.to_numeric(df["Monthly_Inhand_Salary"], errors="coerce")
    df["Monthly_Inhand_Salary"] = df["Monthly_Inhand_Salary"].fillna(df["Monthly_Inhand_Salary"].median())

    # Clean Outstanding_Debt
    df["Outstanding_Debt"] = pd.to_numeric(df["Outstanding_Debt"], errors="coerce")
    df["Outstanding_Debt"] = df["Outstanding_Debt"].fillna(df["Outstanding_Debt"].median())

    # Clean Num_of_Loan
    df["Num_of_Loan"] = df["Num_of_Loan"].astype(str).str.replace("_", "", regex=False)
    df["Num_of_Loan"] = pd.to_numeric(df["Num_of_Loan"], errors="coerce")
    df["Num_of_Loan"] = df["Num_of_Loan"].fillna(df["Num_of_Loan"].median())

    # Fix misclassified numeric columns
    cols_to_fix = [
        "Num_of_Delayed_Payment",
        "Changed_Credit_Limit",
        "Amount_invested_monthly",
        "Monthly_Balance"
    ]

    for col in cols_to_fix:
        df[col] = pd.to_numeric(df[col], errors="coerce")
        df[col] = df[col].fillna(df[col].median())

    # Outlier / logical filtering
    df = df[(df["Age"] > 0) & (df["Age"] < 100)]
    df = df[df["Num_Bank_Accounts"] < 20]
    df = df[df["Num_Credit_Card"] < 20]
    df = df[df["Interest_Rate"] < 100]
    df = df[df["Num_Credit_Inquiries"] < 50]
    df = df[df["Total_EMI_per_month"] < 10000]
    df = df[df["Annual_Income"] < 500000]
    df = df[df["Monthly_Inhand_Salary"] < 20000]
    df = df[(df["Num_of_Loan"] >= 0) & (df["Num_of_Loan"] < 15)]

    return df

df = load_data()

# -----------------------------
# Page Header
# -----------------------------
st.markdown("""
<div class="hero-box">
    <div class="badge-row">
        <span class="badge-chip">📊 Exploratory Analysis</span>
        <span class="badge-chip">💡 Business Insights</span>
        <span class="badge-chip">📈 Financial Patterns</span>
    </div>
    <div class="hero-title">EDA Insights Dashboard</div>
    <div class="hero-subtitle">
        Explore the strongest relationships between customer financial behavior and credit quality.
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="divider-space"></div>', unsafe_allow_html=True)

# -----------------------------
# KPI Cards
# -----------------------------
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="stat-card">
        <div class="stat-title">Income Effect</div>
        <div class="stat-value">Positive</div>
        <div class="stat-delta-up">▲ Higher income, better credit</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="stat-card">
        <div class="stat-title">Debt Effect</div>
        <div class="stat-value">Negative</div>
        <div class="stat-delta-down">▼ Higher debt, worse credit</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="stat-card">
        <div class="stat-title">Loans Effect</div>
        <div class="stat-value">Negative</div>
        <div class="stat-delta-down">▼ More loans, weaker profile</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown('<div class="divider-space"></div>', unsafe_allow_html=True)

# -----------------------------
# Key Findings Summary
# -----------------------------
st.markdown("""
<div class="section-box">
    <div class="section-title">🔍 Key EDA Findings</div>
    <div class="highlight-list">
        • Customers with higher annual income tend to have better credit profiles<br>
        • Monthly salary supports the same positive trend as annual income<br>
        • Outstanding debt is strongly associated with poor credit quality<br>
        • A larger number of loans is linked to worse credit mix
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="divider-space"></div>', unsafe_allow_html=True)

# -----------------------------
# Insight Navigator
# -----------------------------
st.markdown('<div class="slider-title">🎯 Explore Key Insights</div>', unsafe_allow_html=True)

insights = [
    "Annual Income",
    "Monthly Salary",
    "Outstanding Debt",
    "Number of Loans"
]

if "insight_index" not in st.session_state:
    st.session_state.insight_index = 0

nav1, nav2, nav3 = st.columns([1, 2, 1])

with nav1:
    if st.button("⬅ Previous", key="prev_btn"):
        st.session_state.insight_index = (st.session_state.insight_index - 1) % len(insights)

with nav2:
    st.markdown(
        f"""
        <div class="nav-card">
            Currently Viewing: {insights[st.session_state.insight_index]}
        </div>
        """,
        unsafe_allow_html=True
    )

with nav3:
    if st.button("Next ➡", key="next_btn"):
        st.session_state.insight_index = (st.session_state.insight_index + 1) % len(insights)

st.write("")

quick1, quick2, quick3, quick4 = st.columns(4)

with quick1:
    if st.button("💰 Annual Income", key="income_btn"):
        st.session_state.insight_index = 0

with quick2:
    if st.button("📅 Monthly Salary", key="salary_btn"):
        st.session_state.insight_index = 1

with quick3:
    if st.button("📉 Outstanding Debt", key="debt_btn"):
        st.session_state.insight_index = 2

with quick4:
    if st.button("🏦 Number of Loans", key="loan_btn"):
        st.session_state.insight_index = 3

selected_insight = insights[st.session_state.insight_index]

st.markdown('<div class="chart-card">', unsafe_allow_html=True)

# -----------------------------
# Single Chart Renderer
# -----------------------------
if selected_insight == "Annual Income":
    st.markdown('<div class="chart-title">💰 Annual Income vs Credit Mix</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="chart-subtitle">This analysis shows how annual income is associated with customer credit quality.</div>',
        unsafe_allow_html=True
    )

    fig, ax = plt.subplots(figsize=(8, 4))
    sns.boxplot(data=df, x="Credit_Mix", y="Annual_Income", ax=ax)
    ax.set_title("Annual Income vs Credit Mix")
    st.pyplot(fig, use_container_width=True)
    plt.close(fig)

    st.markdown("""
    <div class="insight-box">
        <b>Insight:</b> Customers with a <b>Good</b> credit mix tend to have higher annual incomes,
        while customers with a <b>Bad</b> credit mix generally have lower income levels.
        This indicates a strong positive relationship between income and credit quality.
    </div>
    """, unsafe_allow_html=True)

elif selected_insight == "Monthly Salary":
    st.markdown('<div class="chart-title">📅 Monthly Salary vs Credit Mix</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="chart-subtitle">This analysis highlights the relationship between monthly salary and credit profile.</div>',
        unsafe_allow_html=True
    )

    fig, ax = plt.subplots(figsize=(8, 4))
    sns.boxplot(data=df, x="Credit_Mix", y="Monthly_Inhand_Salary", ax=ax)
    ax.set_title("Monthly Salary vs Credit Mix")
    st.pyplot(fig, use_container_width=True)
    plt.close(fig)

    st.markdown("""
    <div class="insight-box">
        <b>Insight:</b> Customers with a <b>Good</b> credit mix usually have higher monthly salaries,
        while customers with a <b>Bad</b> credit mix tend to have lower salary levels.
        This reinforces the importance of financial stability.
    </div>
    """, unsafe_allow_html=True)

elif selected_insight == "Outstanding Debt":
    st.markdown('<div class="chart-title">📉 Outstanding Debt vs Credit Mix</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="chart-subtitle">This analysis shows how outstanding debt affects creditworthiness.</div>',
        unsafe_allow_html=True
    )

    fig, ax = plt.subplots(figsize=(8, 4))
    sns.boxplot(data=df, x="Credit_Mix", y="Outstanding_Debt", ax=ax)
    ax.set_title("Outstanding Debt vs Credit Mix")
    st.pyplot(fig, use_container_width=True)
    plt.close(fig)

    st.markdown("""
    <div class="insight-box">
        <b>Insight:</b> Customers with a <b>Bad</b> credit mix tend to have significantly higher outstanding debt.
        Lower debt levels are strongly associated with better credit quality.
    </div>
    """, unsafe_allow_html=True)

elif selected_insight == "Number of Loans":
    st.markdown('<div class="chart-title">🏦 Number of Loans vs Credit Mix</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="chart-subtitle">This analysis explores how the number of loans is linked to customer credit profile.</div>',
        unsafe_allow_html=True
    )

    fig, ax = plt.subplots(figsize=(8, 4))
    sns.boxplot(data=df, x="Credit_Mix", y="Num_of_Loan", ax=ax)
    ax.set_title("Number of Loans vs Credit Mix")
    st.pyplot(fig, use_container_width=True)
    plt.close(fig)

    st.markdown("""
    <div class="insight-box">
        <b>Insight:</b> Customers with a <b>Bad</b> credit mix generally have a higher number of loans,
        while customers with a <b>Good</b> credit mix tend to have fewer loans.
        A larger number of loans is associated with weaker credit quality.
    </div>
    """, unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<div class="divider-space"></div>', unsafe_allow_html=True)

# -----------------------------
# Final Conclusion
# -----------------------------
st.markdown("""
<div class="section-box">
    <div class="section-title">📌 Final EDA Conclusion</div>
    <div class="highlight-list">
        Financial stability plays a major role in customer creditworthiness.<br>
        Higher income and salary are associated with stronger credit profiles,<br>
        while high debt and many loans are linked to lower credit quality.
    </div>
</div>
""", unsafe_allow_html=True)