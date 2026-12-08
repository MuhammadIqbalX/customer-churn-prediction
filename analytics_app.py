
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Customer Churn Analytics",
    page_icon="📊",
    layout="wide"
)

st.title("Customer Churn Analytics Dashboard")

st.markdown(
    "Interactive business intelligence dashboard "
    "for Telco Customer Churn Analysis."
)

@st.cache_data
def load_data():
    return pd.read_csv("telco_churn_analytics.csv")

df = load_data()

st.success("Dataset loaded successfully!")

st.write("Dataset Overview")
st.dataframe(df.head())

st.write("Dataset Shape:", df.shape)

# =====================================
# KPI CARDS
# =====================================

total_customers = len(df)
churned_customers = (df["Churn"] == "Yes").sum()
retained_customers = (df["Churn"] == "No").sum()
churn_rate = (churned_customers / total_customers) * 100

st.subheader("Executive Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Customers", f"{total_customers:,}")
col2.metric("Churned Customers", f"{churned_customers:,}")
col3.metric("Retained Customers", f"{retained_customers:,}")
col4.metric("Churn Rate", f"{churn_rate:.2f}%")

# =====================================
# INTERACTIVE CUSTOMER FILTERS
# =====================================

st.sidebar.header("Customer Filters")

filtered_df = df.copy()

# Gender Filter
gender_options = ["All"] + sorted(df["gender"].dropna().unique().tolist())
selected_gender = st.sidebar.selectbox(
    "Gender",
    gender_options
)

if selected_gender != "All":
    filtered_df = filtered_df[
        filtered_df["gender"] == selected_gender
    ]

# Contract Filter
contract_options = ["All"] + sorted(df["Contract"].dropna().unique().tolist())
selected_contract = st.sidebar.selectbox(
    "Contract Type",
    contract_options
)

if selected_contract != "All":
    filtered_df = filtered_df[
        filtered_df["Contract"] == selected_contract
    ]

# Internet Service Filter
internet_options = ["All"] + sorted(df["InternetService"].dropna().unique().tolist())
selected_internet = st.sidebar.selectbox(
    "Internet Service",
    internet_options
)

if selected_internet != "All":
    filtered_df = filtered_df[
        filtered_df["InternetService"] == selected_internet
    ]

# Senior Citizen Filter
senior_options = ["All"] + sorted(df["SeniorCitizen"].dropna().unique().tolist())
selected_senior = st.sidebar.selectbox(
    "Senior Citizen",
    senior_options
)

if selected_senior != "All":
    filtered_df = filtered_df[
        filtered_df["SeniorCitizen"] == selected_senior
    ]

st.subheader("Filtered Customer Data")

st.write("Customers matching filters:", len(filtered_df))

st.dataframe(filtered_df, use_container_width=True)

# =====================================
# CHURN VISUALIZATIONS
# =====================================

st.header("Customer Churn Analysis")

# Chart 1: Churn Distribution
col1, col2 = st.columns(2)

with col1:
    churn_counts = filtered_df["Churn"].value_counts().reset_index()
    churn_counts.columns = ["Churn", "Customers"]

    fig1 = px.pie(
        churn_counts,
        names="Churn",
        values="Customers",
        title="Customer Churn Distribution",
        hole=0.45
    )

    st.plotly_chart(fig1, use_container_width=True)

# Chart 2: Churn by Contract
with col2:
    contract_churn = (
        filtered_df.groupby(["Contract", "Churn"])
        .size()
        .reset_index(name="Customers")
    )

    fig2 = px.bar(
        contract_churn,
        x="Contract",
        y="Customers",
        color="Churn",
        barmode="group",
        title="Customer Churn by Contract Type"
    )

    st.plotly_chart(fig2, use_container_width=True)

# Chart 3: Churn by Internet Service
internet_churn = (
    filtered_df.groupby(["InternetService", "Churn"])
    .size()
    .reset_index(name="Customers")
)

fig3 = px.bar(
    internet_churn,
    x="InternetService",
    y="Customers",
    color="Churn",
    barmode="group",
    title="Customer Churn by Internet Service"
)

st.plotly_chart(fig3, use_container_width=True)

# =====================================
# CUSTOMER TENURE ANALYTICS
# =====================================

st.header("Customer Tenure Analysis")

# Create tenure groups
tenure_df = filtered_df.copy()

tenure_df["TenureGroup"] = pd.cut(
    tenure_df["tenure"],
    bins=[-1, 12, 24, 48, 72],
    labels=[
        "0-12 Months",
        "13-24 Months",
        "25-48 Months",
        "49-72 Months"
    ]
)

# Churn by tenure group
tenure_churn = (
    tenure_df.groupby(
        ["TenureGroup", "Churn"],
        observed=False
    )
    .size()
    .reset_index(name="Customers")
)

fig4 = px.bar(
    tenure_churn,
    x="TenureGroup",
    y="Customers",
    color="Churn",
    barmode="group",
    title="Customer Churn by Tenure Group"
)

st.plotly_chart(fig4, use_container_width=True)

# Average tenure comparison
avg_tenure = (
    filtered_df.groupby("Churn")["tenure"]
    .mean()
    .reset_index()
)

fig5 = px.bar(
    avg_tenure,
    x="Churn",
    y="tenure",
    color="Churn",
    title="Average Customer Tenure",
    labels={"tenure": "Average Tenure (Months)"}
)

st.plotly_chart(fig5, use_container_width=True)

# =====================================
# FINANCIAL ANALYTICS
# =====================================

st.header("Financial Analytics")

# Financial KPIs
total_monthly_revenue = df["MonthlyCharges"].sum()
average_monthly_charge = df["MonthlyCharges"].mean()
average_total_charge = df["TotalCharges"].mean()

col1, col2, col3 = st.columns(3)

col1.metric(
    "Monthly Revenue",
    f"${total_monthly_revenue:,.2f}"
)

col2.metric(
    "Average Monthly Charge",
    f"${average_monthly_charge:,.2f}"
)

col3.metric(
    "Average Total Charges",
    f"${average_total_charge:,.2f}"
)

# Monthly charges by churn status
charge_churn = (
    filtered_df.groupby("Churn")["MonthlyCharges"]
    .mean()
    .reset_index()
)

fig6 = px.bar(
    charge_churn,
    x="Churn",
    y="MonthlyCharges",
    color="Churn",
    title="Average Monthly Charges by Churn Status",
    labels={"MonthlyCharges": "Average Monthly Charges ($)"}
)

st.plotly_chart(fig6, use_container_width=True)

# Revenue by contract
revenue_contract = (
    filtered_df.groupby("Contract")["MonthlyCharges"]
    .sum()
    .reset_index()
)

fig7 = px.bar(
    revenue_contract,
    x="Contract",
    y="MonthlyCharges",
    title="Monthly Revenue by Contract Type",
    labels={"MonthlyCharges": "Monthly Revenue ($)"}
)

st.plotly_chart(fig7, use_container_width=True)

# =====================================
# BUSINESS INSIGHTS
# =====================================

st.header("Business Insights & Recommendations")

# Overall churn rate
overall_churn_rate = (
    (df["Churn"] == "Yes").sum() / len(df)
) * 100

# Contract churn rate
contract_rates = (
    df.groupby("Contract")["Churn"]
    .apply(lambda x: (x == "Yes").mean() * 100)
)

highest_contract = contract_rates.idxmax()
highest_contract_rate = contract_rates.max()

# Internet service churn rate
internet_rates = (
    df.groupby("InternetService")["Churn"]
    .apply(lambda x: (x == "Yes").mean() * 100)
)

highest_internet = internet_rates.idxmax()
highest_internet_rate = internet_rates.max()

# Tenure insight
early_customers = df[df["tenure"] <= 12]
early_churn_rate = (
    (early_customers["Churn"] == "Yes").mean() * 100
)

st.markdown("### Key Findings")

st.info(
    f"Overall customer churn rate: "
    f"{overall_churn_rate:.2f}%"
)

st.warning(
    f"Highest contract churn: {highest_contract} "
    f"({highest_contract_rate:.2f}%)"
)

st.warning(
    f"Highest internet service churn: {highest_internet} "
    f"({highest_internet_rate:.2f}%)"
)

st.info(
    f"Customers with 12 months or less tenure "
    f"have a churn rate of {early_churn_rate:.2f}%."
)

st.markdown("### Business Recommendations")

st.markdown("""
1. **Improve Early Customer Retention:** 
   Introduce onboarding programs and first-year loyalty offers.

2. **Review Month-to-Month Contracts:** 
   Encourage longer-term contracts through suitable incentives.

3. **Investigate Fiber Optic Churn:** 
   Examine pricing, service quality and customer satisfaction.

4. **Improve Customer Support:** 
   Identify service issues before customers decide to leave.

5. **Monitor High-Billing Customers:** 
   Review value perception and provide suitable retention offers.
""")

# =====================================
# PROFESSIONAL DASHBOARD STYLING
# =====================================

st.markdown("""
<style>

.main {
    background-color: #0E1117;
}

[data-testid="stMetric"] {
    background-color: #192333;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #26364A;
}

[data-testid="stMetricLabel"] {
    color: #AAB8C8;
}

[data-testid="stMetricValue"] {
    color: #38BDF8;
}

section[data-testid="stSidebar"] {
    background-color: #111827;
}

h1, h2, h3 {
    color: #38BDF8;
}

[data-testid="stPlotlyChart"] {
    background-color: #192333;
    border-radius: 12px;
    padding: 10px;
}

</style>
""", unsafe_allow_html=True)

st.divider()

st.markdown(
    "**Telco Customer Churn Analytics** | "
    "Machine Learning & Business Intelligence Project"
)

st.caption("Developed using Python, Pandas, Streamlit and Plotly.")
