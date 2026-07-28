# ============================================
# KOTAK MAHINDRA BANK FINANCIAL DASHBOARD
# Professional Version
# ============================================

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import os

# ============================================
# Page Configuration
# ============================================

st.set_page_config(
    page_title="Kotak Mahindra Bank Dashboard",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================
# Custom CSS
# ============================================

st.markdown("""
<style>

.main{
    background-color:#f5f7fb;
}

.block-container{
    padding-top:2rem;
    padding-bottom:2rem;
}

.main-title{
    font-size:42px;
    font-weight:bold;
    color:#0B3D91;
    text-align:center;
}

.sub-title{
    text-align:center;
    color:#555555;
    font-size:18px;
    margin-bottom:25px;
}

.card{
    background:white;
    padding:20px;
    border-radius:15px;
    box-shadow:0px 4px 15px rgba(0,0,0,0.08);
}

hr{
    margin-top:20px;
    margin-bottom:20px;
}

</style>
""", unsafe_allow_html=True)

# ============================================
# Dashboard Heading
# ============================================

st.markdown(
"""
<div class="main-title">
🏦 Kotak Mahindra Bank Financial Dashboard
</div>

<div class="sub-title">
Interactive Financial Analysis using Python, Streamlit & Machine Learning
</div>
""",
unsafe_allow_html=True
)

st.markdown("---")
# ============================================
# PART 2
# Load Data Professionally
# ============================================

DATA_FOLDER = "data"

FINANCIAL_FILE = os.path.join(DATA_FOLDER, "company_financials_clean.csv")
STATISTICS_FILE = os.path.join(DATA_FOLDER, "statistics.csv")
MODEL_FILE = os.path.join(DATA_FOLDER, "model_comparison.csv")

# ============================================
# Check Required Files
# ============================================

required_files = [
    FINANCIAL_FILE,
    STATISTICS_FILE,
    MODEL_FILE
]

missing_files = [file for file in required_files if not os.path.exists(file)]

if missing_files:

    st.error("❌ Some required project files are missing.")

    st.write("### Missing Files")

    for file in missing_files:
        st.write(f"• {file}")

    st.info("Please run analysis.py first to generate the required CSV files.")

    st.stop()

# ============================================
# Cache Data
# ============================================

@st.cache_data
def load_data():

    financial_df = pd.read_csv(FINANCIAL_FILE)

    statistics_df = pd.read_csv(STATISTICS_FILE)

    model_df = pd.read_csv(MODEL_FILE)

    return financial_df, statistics_df, model_df

# ============================================
# Read CSV Files
# ============================================

try:

    df, stats, model = load_data()

except Exception as e:

    st.error("❌ Error while loading project files.")

    st.exception(e)

    st.stop()

# ============================================
# Data Cleaning
# ============================================

try:
    df["Period"] = pd.to_datetime(df["Period"])
except:
    pass

# ============================================
# Success Message
# ============================================

st.success("✅ Financial data loaded successfully.")
# ============================================
# PART 3
# Professional Sidebar
# ============================================

latest = df.iloc[-1]

st.sidebar.markdown("# 🏦 Dashboard")

st.sidebar.markdown("---")

st.sidebar.success("Kotak Mahindra Bank")

st.sidebar.caption("Financial Performance Dashboard")

st.sidebar.markdown("---")

# ============================================
# Dashboard Statistics
# ============================================

st.sidebar.subheader("📊 Dashboard Summary")

st.sidebar.metric(
    "📄 Total Records",
    len(df)
)

st.sidebar.metric(
    "💰 Latest Sales",
    f"{latest['Sales']:,.2f}"
)

st.sidebar.metric(
    "📈 Latest Net Profit",
    f"{latest['Net_Profit']:,.2f}"
)

st.sidebar.metric(
    "🏦 OPM %",
    f"{latest['OPM_Percent']:.2f}%"
)

st.sidebar.markdown("---")

# ============================================
# Dataset Information
# ============================================

st.sidebar.subheader("📂 Dataset Information")

st.sidebar.write(f"Rows : **{df.shape[0]}**")
st.sidebar.write(f"Columns : **{df.shape[1]}**")

st.sidebar.markdown("---")

# ============================================
# Financial Highlights
# ============================================

st.sidebar.subheader("📌 Financial Highlights")

st.sidebar.write(
    f"📊 Highest Sales : **{df['Sales'].max():,.2f}**"
)

st.sidebar.write(
    f"💵 Highest Profit : **{df['Net_Profit'].max():,.2f}**"
)

st.sidebar.write(
    f"📉 Average OPM : **{df['OPM_Percent'].mean():.2f}%**"
)

st.sidebar.markdown("---")



st.sidebar.markdown("---")

# ============================================
# Developer
# ============================================

st.sidebar.info(
"""
👩‍💻 **Developed By**

Komaldeep Kaur

MCA (Cyber Security)
"""
)
# ============================================
# PART 4
# Professional Dashboard Tabs
# ============================================

st.markdown("---")

tab1, tab2, tab3, tab4, tab5, tab6, tab7 = st.tabs([
    "🏠 Home",
    "📊 Financial Analysis",
    "📈 Visualizations",
    "🤖 Machine Learning",
    "📋 Statistics",
    "📥 Downloads",
    "ℹ️ About"
])
# ============================================
# HOME TAB
# ============================================



# ============================================
# FINANCIAL ANALYSIS
# ============================================



# ============================================
# MACHINE LEARNING
# ============================================


# ============================================
# PART 5
# HOME DASHBOARD
# ============================================

with tab1:

    st.header("🏦 Kotak Mahindra Bank Dashboard")

    st.write(
        """
        Welcome to the **Kotak Mahindra Bank Financial Dashboard**.
        This dashboard provides an interactive analysis of the company's
        financial performance using Python, Streamlit, Plotly and
        Machine Learning.
        """
    )

    st.markdown("---")

    # ========================================
    # KPI Cards
    # ========================================

    latest = df.iloc[-1]

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "💰 Latest Sales",
            f"{latest['Sales']:,.2f}"
        )

    with col2:
        st.metric(
            "📈 Net Profit",
            f"{latest['Net_Profit']:,.2f}"
        )

    with col3:
        st.metric(
            "🏦 OPM %",
            f"{latest['OPM_Percent']:.2f}%"
        )

    with col4:
        st.metric(
            "📄 Records",
            len(df)
        )

    st.markdown("---")

    # ========================================
    # Company Overview
    # ========================================

    left, right = st.columns([2,1])

    with left:

        st.subheader("🏢 Company Overview")

        st.info("""
Kotak Mahindra Bank Limited is one of India's leading private sector banks.
The dashboard analyzes financial statements and visualizes business
performance using interactive charts and machine learning models.
""")

    with right:

        st.subheader("📌 Project Details")

        st.success("""
Developer

Komaldeep Kaur

MCA (Cyber Security)
""")

        st.info("""
Technology

✔ Python

✔ Pandas

✔ Streamlit

✔ Plotly

✔ Scikit-Learn
""")

    st.markdown("---")

    # ========================================
    # Quick Financial Summary
    # ========================================

    st.subheader("📊 Quick Financial Summary")

    summary = pd.DataFrame({

        "Metric":[
            "Average Sales",
            "Average Net Profit",
            "Highest Sales",
            "Highest Net Profit",
            "Average OPM %"
        ],

        "Value":[

            round(df["Sales"].mean(),2),

            round(df["Net_Profit"].mean(),2),

            round(df["Sales"].max(),2),

            round(df["Net_Profit"].max(),2),

            round(df["OPM_Percent"].mean(),2)

        ]

    })

    st.dataframe(
        summary,
        use_container_width=True
    )

    st.markdown("---")

    st.success("✅ Home Dashboard Loaded Successfully")
    # ============================================
# PART 6
# FINANCIAL ANALYSIS
# ============================================

with tab2:

    st.header("📊 Financial Analysis")

    st.write("Analyze the company's financial performance using the dataset.")

    st.markdown("---")

    # ========================================
    # Dataset Preview
    # ========================================

    st.subheader("📄 Financial Dataset")

    st.dataframe(
        df,
        use_container_width=True
    )

    st.markdown("---")

    # ========================================
    # Financial Summary
    # ========================================

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Average Sales",
            f"{df['Sales'].mean():,.2f}"
        )

        st.metric(
            "Maximum Sales",
            f"{df['Sales'].max():,.2f}"
        )

    with col2:

        st.metric(
            "Average Net Profit",
            f"{df['Net_Profit'].mean():,.2f}"
        )

        st.metric(
            "Maximum Net Profit",
            f"{df['Net_Profit'].max():,.2f}"
        )

# ============================================
# VISUALIZATION TAB
# ============================================

with tab3:

    st.header("📈 Financial Visualizations")

    # ========================================
    # Sales Trend
    # ========================================

    fig1 = px.line(
        df,
        x="Period",
        y="Sales",
        title="Sales Trend",
        markers=True
    )

    st.plotly_chart(fig1, use_container_width=True)

    # ========================================
    # Net Profit Trend
    # ========================================

    fig2 = px.line(
        df,
        x="Period",
        y="Net_Profit",
        title="Net Profit Trend",
        markers=True
    )

    st.plotly_chart(fig2, use_container_width=True)

    # ========================================
    # Sales vs Profit
    # ========================================

    fig3 = px.line(
        df,
        x="Period",
        y=["Sales", "Net_Profit"],
        title="Sales vs Net Profit",
        markers=True
    )

    st.plotly_chart(fig3, use_container_width=True)

    # ========================================
    # OPM Chart
    # ========================================

    fig4 = px.bar(
        df,
        x="Period",
        y="OPM_Percent",
        title="Operating Profit Margin",
        text_auto=".2f"
    )

    st.plotly_chart(fig4, use_container_width=True)

    # ========================================
    # Net Profit Box Plot
    # ========================================

    fig5 = px.box(
        df,
        y="Net_Profit",
        title="Net Profit Distribution",
        points="all"
    )

    st.plotly_chart(fig5, use_container_width=True)

    # ========================================
    # Scatter Plot
    # ========================================

    fig6 = px.scatter(
        df,
        x="Sales",
        y="Net_Profit",
        size="OPM_Percent",
        hover_name="Period",
        title="Sales vs Net Profit Relationship"
    )

    st.plotly_chart(fig6, use_container_width=True)

    # ========================================
    # Pie Chart
    # ========================================

    latest = df.tail(5)

    fig7 = px.pie(
        latest,
        names="Period",
        values="Net_Profit",
        title="Net Profit Contribution (Latest Records)"
    )

    st.plotly_chart(fig7, use_container_width=True)

    st.success("✅ Financial Analysis Completed")
    # ============================================
# PART 7
# MACHINE LEARNING + STATISTICS + DOWNLOADS + ABOUT
# ============================================

# ============================================
# MACHINE LEARNING TAB
# ============================================

with tab4:

    st.header("🤖 Machine Learning Dashboard")

    st.write("Comparison of Machine Learning Models")

    st.dataframe(
        model,
        use_container_width=True
    )

    st.markdown("---")

    fig = px.bar(
        model,
        x="Model",
        y="Accuracy",
        color="Model",
        text="Accuracy",
        title="Model Accuracy Comparison"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # Best Model

    best = model.loc[model["Accuracy"].idxmax()]

    st.success(
        f"""
🏆 Best Performing Model

Model : {best['Model']}

Accuracy : {best['Accuracy']:.2f}%
"""
    )

# ============================================
# STATISTICS TAB
# ============================================

with tab5:

    st.header("📋 Statistical Analysis")

    st.dataframe(
        stats,
        use_container_width=True
    )

    st.markdown("---")

    st.subheader("Summary")

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Average Sales",
        f"{df['Sales'].mean():,.2f}"
    )

    c2.metric(
        "Average Profit",
        f"{df['Net_Profit'].mean():,.2f}"
    )

    c3.metric(
        "Average OPM %",
        f"{df['OPM_Percent'].mean():.2f}%"
    )

# ============================================
# DOWNLOAD TAB
# ============================================

with tab6:

    st.header("📥 Download Center")

    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "⬇ Download Clean Dataset",
        csv,
        "company_financials_clean.csv",
        "text/csv"
    )

    stat_csv = stats.to_csv(index=False).encode("utf-8")

    st.download_button(
        "⬇ Download Statistics",
        stat_csv,
        "statistics.csv",
        "text/csv"
    )

    model_csv = model.to_csv(index=False).encode("utf-8")

    st.download_button(
        "⬇ Download Model Comparison",
        model_csv,
        "model_comparison.csv",
        "text/csv"
    )

# ============================================
# ABOUT TAB
# ============================================

with tab7:

    st.header("ℹ️ About Project")

    st.markdown("""
## 🏦 Kotak Mahindra Bank Financial Dashboard

This dashboard was developed to analyze the financial performance
of Kotak Mahindra Bank using Python, Streamlit and Machine Learning.

### 🎯 Objectives

- Financial Performance Analysis
- Interactive Dashboard
- Statistical Analysis
- Machine Learning Model Comparison
- Business Insights

### 🛠 Technologies Used

- Python
- Pandas
- NumPy
- Streamlit
- Plotly
- Scikit-Learn
- Matplotlib

---

### 👩‍💻 Developed By

**Komaldeep Kaur**

MCA (Cyber Security)

---

### 📚 Project Features

✅ Interactive Dashboard

✅ KPI Cards

✅ Financial Analysis

✅ Advanced Charts

✅ Machine Learning

✅ Statistical Analysis

✅ CSV Download

✅ Professional User Interface

---

### 🙏 Thank You
""")

st.markdown("---")

st.success("🎉 Dashboard Successfully Completed")
