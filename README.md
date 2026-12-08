# Customer Churn Prediction & Analytics

An end-to-end Machine Learning project using Python,
Scikit-learn, and Streamlit.

## Applications

### 1. Customer Churn Prediction
- Balanced Logistic Regression
- Customer churn probability prediction
- Classification threshold: 0.55
- Interactive customer input interface

### 2. Customer Churn Analytics
- Executive business overview
- Customer churn analysis
- Interactive visualizations
- Contract and service analysis

## Technology Stack

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Plotly
- Joblib

## Project Structure

```text
customer-churn-prediction/
├── app.py
├── analytics_app.py
├── customer_churn_model.pkl
├── threshold.txt
├── telco_churn_analytics.csv
├── WA_Fn-UseC_-Telco-Customer-Churn.csv
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run Prediction Application

```bash
streamlit run app.py
```

## Run Analytics Dashboard

```bash
streamlit run analytics_app.py
```

Run the applications separately.

## Model Configuration

Model: Balanced Logistic Regression

Classification threshold: 0.55

Predictions at or above the threshold are classified
as likely to churn.

## Project Objective

To identify customers at risk of leaving a telecom
service and support data-driven retention decisions.

## Author

Engr. Muhammad Iqbal

Machine Learning & AI Engineering

## Disclaimer

Educational and portfolio project.
