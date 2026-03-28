import streamlit as st

st.set_page_config(
    page_title="Credit Score Prediction App",
    page_icon="💳",
    layout="wide",
    initial_sidebar_state="expanded"
)

def load_css():
    with open("style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()

st.markdown("""
<div class="hero-box">
    <div class="badge-row">
        <span class="badge-chip">✨ Interactive Dashboard</span>
        <span class="badge-chip">📊 Smart EDA</span>
        <span class="badge-chip">🤖 ML Prediction</span>
        <span class="badge-chip">🚀 Streamlit App</span>
    </div>
    <div class="hero-title">💳 Credit Score Prediction System</div>
    <div class="hero-subtitle">
        A premium machine learning dashboard for exploring financial behavior,
        analyzing credit patterns, and predicting customer credit mix using a high-performing Random Forest model.
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="divider-space"></div>', unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="stat-card">
        <div class="stat-title">Model Accuracy</div>
        <div class="stat-value">96%</div>
        <div class="stat-delta-up">▲ High performance</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="stat-card">
        <div class="stat-title">Top Risk Driver</div>
        <div class="stat-value">Interest Rate</div>
        <div class="stat-delta-down">▼ Higher rate, worse credit</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="stat-card">
        <div class="stat-title">Key Stability Signal</div>
        <div class="stat-value">Low Debt</div>
        <div class="stat-delta-up">▲ Better credit quality</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown('<div class="divider-space"></div>', unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-icon">📈</div>
        <div class="metric-title">EDA Insights</div>
        <div class="metric-text">
            Discover the strongest patterns found in the data, including the relationship between income,
            debt, loans, and overall credit quality.
        </div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-icon">🧠</div>
        <div class="metric-title">ML Model</div>
        <div class="metric-text">
            Explore a robust Random Forest model trained on carefully cleaned and preprocessed financial data
            to classify customer credit profiles.
        </div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-icon">🚀</div>
        <div class="metric-title">Live Prediction</div>
        <div class="metric-text">
            Enter customer financial information and receive an instant credit mix prediction through an
            interactive prediction workflow.
        </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown('<div class="divider-space"></div>', unsafe_allow_html=True)

st.markdown("""
<div class="section-box">
    <div class="section-title">✨ Project Highlights</div>
    <div class="highlight-list">
        • Strong data cleaning with invalid values and outlier handling<br>
        • Meaningful EDA with clear business insights<br>
        • High-performing Random Forest model with 96% accuracy<br>
        • Feature importance analysis for explainability<br>
        • Interactive multi-page Streamlit deployment
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="divider-space"></div>', unsafe_allow_html=True)

st.markdown("""
<div class="small-note">
    Use the sidebar to navigate between Home, EDA, and Prediction pages.
</div>
""", unsafe_allow_html=True)