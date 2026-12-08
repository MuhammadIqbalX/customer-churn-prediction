
import streamlit as st
import pandas as pd
import joblib

# PAGE CONFIGURATION
st.set_page_config(
    page_title="Customer Churn Prediction",
    page_icon="📊",
    layout="wide"
)

# STYLING
st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}
h1 {
    color: #172554;
}
[data-testid="stMetric"] {
    background-color: white;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #e5e7eb;
}
</style>
""", unsafe_allow_html=True)

# LOAD MODEL
@st.cache_resource
def load_model():
    return joblib.load("customer_churn_model.pkl")

model = load_model()

with open("threshold.txt", "r") as f:
    threshold = float(f.read())

# HEADER
st.title("📊 Customer Churn Prediction")
st.write(
    "An intelligent machine learning application "
    "to predict customer churn and support retention decisions."
)

st.divider()

st.subheader("Customer Information")
st.write("Enter customer details below to generate a churn prediction.")

# 1. CUSTOMER PROFILE
st.subheader("1. Customer Profile")

col1, col2, col3 = st.columns(3)

with col1:
    gender = st.selectbox("Gender", ["Male", "Female"])

with col2:
    senior = st.selectbox(
        "Senior Citizen",
        [0, 1],
        format_func=lambda x: "Yes" if x == 1 else "No"
    )

with col3:
    partner = st.selectbox("Partner", ["Yes", "No"])

col1, col2 = st.columns(2)

with col1:
    dependents = st.selectbox("Dependents", ["Yes", "No"])

with col2:
    tenure = st.slider("Tenure (Months)", 0, 72, 12)

st.divider()

# 2. SERVICES INFORMATION
st.subheader("2. Services Information")

col1, col2, col3 = st.columns(3)

with col1:
    phone = st.selectbox("Phone Service", ["Yes", "No"])

    multiple = st.selectbox(
        "Multiple Lines",
        ["No phone service"] if phone == "No" else ["No", "Yes"]
    )

    internet = st.selectbox(
        "Internet Service",
        ["DSL", "Fiber optic", "No"]
    )

    security = st.selectbox(
        "Online Security",
        ["No internet service"] if internet == "No" else ["No", "Yes"]
    )

with col2:
    backup = st.selectbox(
        "Online Backup",
        ["No internet service"] if internet == "No" else ["No", "Yes"]
    )

    protection = st.selectbox(
        "Device Protection",
        ["No internet service"] if internet == "No" else ["No", "Yes"]
    )

    support = st.selectbox(
        "Tech Support",
        ["No internet service"] if internet == "No" else ["No", "Yes"]
    )

with col3:
    streaming_tv = st.selectbox(
        "Streaming TV",
        ["No internet service"] if internet == "No" else ["No", "Yes"]
    )

    streaming_movies = st.selectbox(
        "Streaming Movies",
        ["No internet service"] if internet == "No" else ["No", "Yes"]
    )

st.divider()

# 3. CONTRACT AND BILLING
st.subheader("3. Contract & Billing")

col1, col2 = st.columns(2)

with col1:
    contract = st.selectbox(
        "Contract",
        ["Month-to-month", "One year", "Two year"]
    )

    paperless = st.selectbox("Paperless Billing", ["Yes", "No"])

with col2:
    payment = st.selectbox(
        "Payment Method",
        [
            "Electronic check",
            "Mailed check",
            "Credit card (automatic)",
            "Bank transfer (automatic)"
        ]
    )

st.divider()

# 4. FINANCIAL INFORMATION
st.subheader("4. Financial Information")

col1, col2 = st.columns(2)

with col1:
    monthly = st.number_input(
        "Monthly Charges",
        min_value=18.4,
        max_value=118.75,
        value=64.93,
        step=0.1
    )

with col2:
    total = st.number_input(
        "Total Charges",
        min_value=0.0,
        max_value=8684.8,
        value=2299.33,
        step=1.0
    )

st.divider()

# PREDICTION
submitted = st.button(
    "🔍 Predict Customer Churn",
    use_container_width=True
)

if submitted:

    input_data = pd.DataFrame([{
        "gender": gender,
        "SeniorCitizen": senior,
        "Partner": partner,
        "Dependents": dependents,
        "tenure": tenure,
        "PhoneService": phone,
        "MultipleLines": multiple,
        "InternetService": internet,
        "OnlineSecurity": security,
        "OnlineBackup": backup,
        "DeviceProtection": protection,
        "TechSupport": support,
        "StreamingTV": streaming_tv,
        "StreamingMovies": streaming_movies,
        "Contract": contract,
        "PaperlessBilling": paperless,
        "PaymentMethod": payment,
        "MonthlyCharges": monthly,
        "TotalCharges": total
    }])

    probability = model.predict_proba(input_data)[0][1]
    prediction = int(probability >= threshold)

    st.divider()
    st.header("Prediction Results")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Churn Probability", f"{probability * 100:.2f}%")

    with col2:
        st.metric("Decision Threshold", f"{threshold * 100:.0f}%")

    st.progress(float(probability))

    if prediction == 1:
        st.error("⚠️ Prediction: Customer Likely to Churn")
        st.write("The model predicts that this customer is likely to leave the service.")
        st.warning("Consider customer retention offers and personalized engagement.")

    else:
        st.success("✅ Prediction: Customer Likely to Stay")
        st.write("The model predicts that this customer is likely to remain with the service.")

    st.caption("Balanced Logistic Regression | Classification threshold: 0.55")

    with st.expander("View Customer Input Data"):
        st.dataframe(input_data, use_container_width=True)

# FOOTER
st.divider()
st.caption("Customer Churn Prediction | Machine Learning Project")
