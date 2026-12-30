from pathlib import Path

import pandas as pd
import streamlit as st

from model.predict import inference


# Page Configuration
st.set_page_config(
    page_title="Customer Churn Prediction",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


# Custom Styling
st.markdown("""
<style>

[data-testid="stMetric"] {
    background-color: #14243b;
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #294361;
}

[data-testid="stMetric"] * {
    color: white;
}

.stButton > button {
    background-color: #2563eb;
    color: white;
    border-radius: 10px;
    height: 50px;
    font-size: 18px;
    font-weight: bold;
    width: 100%;
}

.stButton > button:hover {
    background-color: #1d4ed8;
    color: white;
}

</style>
""", unsafe_allow_html=True)


# Load Dataset
@st.cache_data
def load_data():
    path = Path(__file__).parent / "data" / "churn.csv"
    return pd.read_csv(path)


df = load_data()


# Sidebar
st.sidebar.title("📊 Churn Analytics")

st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Home",
        "🔍 Customer Prediction",
        "📊 Analytics Dashboard",
        "📈 Model Performance",
        "👥 About Us"
    ]
)

st.sidebar.markdown("---")

st.sidebar.caption("Route Academy")
st.sidebar.caption("AI & Machine Learning")
st.sidebar.caption("Final Project")


# Home Page
if page == "🏠 Home":

    st.title("Customer Churn Prediction")

    st.markdown(
        "### AI-Powered Customer Retention Analytics"
    )

    st.write(
        "Explore customer behavior, identify churn "
        "patterns, and predict customer churn using "
        "machine learning."
    )

    st.divider()

    total_customers = len(df)

    churned_customers = (
        df["Churn"] == "Yes"
    ).sum()

    retained_customers = (
        df["Churn"] == "No"
    ).sum()

    churn_rate = (
        churned_customers / total_customers
    ) * 100

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Customers",
        f"{total_customers:,}"
    )

    col2.metric(
        "Retained Customers",
        f"{retained_customers:,}"
    )

    col3.metric(
        "Churned Customers",
        f"{churned_customers:,}"
    )

    col4.metric(
        "Churn Rate",
        f"{churn_rate:.2f}%"
    )

    st.divider()

    st.subheader("Application Features")

    left, right = st.columns(2)

    with left:

        st.info("""
        🔍 Customer Prediction

        Predict customer churn using account
        details and service information.
        """)

        st.info("""
        📊 Interactive Analytics

        Explore customer behavior and
        subscription patterns.
        """)

    with right:

        st.info("""
        📈 Model Performance

        Review classification metrics
        and evaluation results.
        """)

        st.info("""
        💡 Business Insights

        Identify customer groups that
        may require retention strategies.
        """)

    st.divider()

    st.subheader("Dataset Preview")

    st.dataframe(
        df.head(10),
        use_container_width=True
    )


# Customer Prediction Page
elif page == "🔍 Customer Prediction":

    st.title("🔍 Customer Churn Prediction")

    st.write(
        "Enter customer information to estimate "
        "the likelihood of customer churn."
    )

    st.divider()

    st.subheader("Personal Information")

    col1, col2, col3 = st.columns(3)

    with col1:

        gender = st.selectbox(
            "Gender",
            ["Male", "Female"]
        )

        senior = st.selectbox(
            "Senior Citizen",
            ["No", "Yes"]
        )

    with col2:

        partner = st.selectbox(
            "Partner",
            ["No", "Yes"]
        )

        dependents = st.selectbox(
            "Dependents",
            ["No", "Yes"]
        )

    with col3:

        tenure = st.slider(
            "Tenure (Months)",
            0, 72, 12
        )

    st.divider()

    st.subheader("Subscription Information")

    col1, col2, col3 = st.columns(3)

    with col1:

        phone = st.selectbox(
            "Phone Service",
            ["Yes", "No"]
        )

        if phone == "Yes":

            multiple = st.selectbox(
                "Multiple Lines",
                ["No", "Yes"]
            )

        else:
            multiple = "No phone service"

    with col2:

        internet = st.selectbox(
            "Internet Service",
            ["DSL", "Fiber optic", "No"]
        )

        contract = st.selectbox(
            "Contract Type",
            [
                "Month-to-month",
                "One year",
                "Two year"
            ]
        )

    with col3:

        paperless = st.selectbox(
            "Paperless Billing",
            ["Yes", "No"]
        )

        payment = st.selectbox(
            "Payment Method",
            [
                "Electronic check",
                "Mailed check",
                "Bank transfer (automatic)",
                "Credit card (automatic)"
            ]
        )

    st.divider()

    st.subheader("Additional Services")

    if internet != "No":

        col1, col2, col3 = st.columns(3)

        with col1:

            security = st.selectbox(
                "Online Security",
                ["No", "Yes"]
            )

            backup = st.selectbox(
                "Online Backup",
                ["No", "Yes"]
            )

        with col2:

            protection = st.selectbox(
                "Device Protection",
                ["No", "Yes"]
            )

            support = st.selectbox(
                "Technical Support",
                ["No", "Yes"]
            )

        with col3:

            tv = st.selectbox(
                "Streaming TV",
                ["No", "Yes"]
            )

            movies = st.selectbox(
                "Streaming Movies",
                ["No", "Yes"]
            )

    else:

        security = "No internet service"
        backup = "No internet service"
        protection = "No internet service"
        support = "No internet service"
        tv = "No internet service"
        movies = "No internet service"

        st.info("No internet services available.")

    st.divider()

    st.subheader("Billing Information")

    col1, col2 = st.columns(2)

    with col1:

        monthly = st.number_input(
            "Monthly Charges ($)",
            min_value=0.0,
            value=65.0,
            step=1.0
        )

    with col2:

        total = st.number_input(
            "Total Charges ($)",
            min_value=0.0,
            value=780.0,
            step=10.0
        )

    st.divider()

    if st.button("Predict Customer Churn"):

        customer_data = {
            "gender": gender,
            "SeniorCitizen": 1 if senior == "Yes" else 0,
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
            "StreamingTV": tv,
            "StreamingMovies": movies,
            "Contract": contract,
            "PaperlessBilling": paperless,
            "PaymentMethod": payment,
            "MonthlyCharges": monthly,
            "TotalCharges": total
        }

        result = inference(customer_data)

        st.subheader("Prediction Results")

        col1, col2 = st.columns(2)

        col1.metric(
            "Churn Score",
            f"{result['churn_probability']:.2%}"
        )

        col2.metric(
            "Retention Score",
            f"{result['retention_probability']:.2%}"
        )

        st.progress(result["churn_probability"])

        if result["prediction"] == 1:

            st.error(
                "High Churn Risk — Customer is "
                "predicted to leave the company."
            )

            st.warning(
                "Consider a personalized retention offer."
            )

        else:

            st.success(
                "Low Churn Risk — Customer is "
                "predicted to remain with the company."
            )

        st.caption(
            "Scores are model estimates and have "
            "not been calibrated as real-world probabilities."
        )


# Analytics Dashboard
elif page == "📊 Analytics Dashboard":

    st.title("📊 Analytics Dashboard")

    st.write("Explore customer behavior and churn patterns.")

    st.divider()

    st.subheader("Filter Customers")

    col1, col2, col3 = st.columns(3)

    with col1:
        gender_filter = st.multiselect(
            "Gender",
            df["gender"].unique().tolist(),
            default=df["gender"].unique().tolist()
        )

    with col2:
        contract_filter = st.multiselect(
            "Contract Type",
            df["Contract"].unique().tolist(),
            default=df["Contract"].unique().tolist()
        )

    with col3:
        internet_filter = st.multiselect(
            "Internet Service",
            df["InternetService"].unique().tolist(),
            default=df["InternetService"].unique().tolist()
        )

    filtered_df = df[
        df["gender"].isin(gender_filter)
        & df["Contract"].isin(contract_filter)
        & df["InternetService"].isin(internet_filter)
    ].copy()

    if filtered_df.empty:
        st.warning("No customers match the selected filters.")
        st.stop()

    total = len(filtered_df)

    churn_count = (filtered_df["Churn"] == "Yes").sum()

    churn_rate = churn_count / total * 100

    avg_charges = filtered_df["MonthlyCharges"].mean()

    avg_tenure = filtered_df["tenure"].mean()

    st.divider()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Customers", f"{total:,}")
    col2.metric("Churn Rate", f"{churn_rate:.2f}%")
    col3.metric("Avg. Monthly Charges", f"${avg_charges:.2f}")
    col4.metric("Avg. Tenure", f"{avg_tenure:.1f} Months")

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Churn Distribution")

        st.bar_chart(
            filtered_df["Churn"].value_counts(),
            color="#3498DB"
        )

    with col2:

        st.subheader("Churn Rate by Contract (%)")

        contract_data = (
            filtered_df["Churn"]
            .eq("Yes")
            .groupby(filtered_df["Contract"])
            .mean()
            .mul(100)
            .round(2)
        )

        st.bar_chart(contract_data, color="#E74C3C")

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Churn Rate by Internet (%)")

        internet_data = (
            filtered_df["Churn"]
            .eq("Yes")
            .groupby(filtered_df["InternetService"])
            .mean()
            .mul(100)
            .round(2)
        )

        st.bar_chart(internet_data, color="#2ECC71")

    with col2:

        st.subheader("Average Monthly Charges ($)")

        charges_data = filtered_df.groupby(
            "Churn"
        )["MonthlyCharges"].mean()

        st.bar_chart(charges_data, color="#9B59B6")

    st.divider()

    st.subheader("Churn Rate by Payment Method (%)")

    payment_data = (
        filtered_df["Churn"]
        .eq("Yes")
        .groupby(filtered_df["PaymentMethod"])
        .mean()
        .mul(100)
        .round(2)
    )

    st.bar_chart(payment_data, color="#F39C12")

    st.divider()

    st.subheader("Churn Rate by Tenure (%)")

    tenure_data = (
        filtered_df["Churn"]
        .eq("Yes")
        .groupby(filtered_df["tenure"])
        .mean()
        .mul(100)
        .round(2)
    )

    st.line_chart(tenure_data, color="#3498DB")

    st.divider()

    st.subheader("Filtered Customer Data")

    st.dataframe(filtered_df, use_container_width=True)

    csv = filtered_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Filtered Dataset",
        data=csv,
        file_name="filtered_customers.csv",
        mime="text/csv"
    ) 

    # Model Performance Page
elif page == "📈 Model Performance":

    st.title("📈 Model Performance")

    st.write(
        "Evaluation results of the final machine learning model."
    )

    st.divider()

    st.subheader("Selected Model")

    st.success("Logistic Regression")

    col1, col2, col3 = st.columns(3)

    col1.metric("Accuracy", "74.10%")
    col2.metric("Precision", "50.78%")
    col3.metric("Recall", "78.61%")

    col4, col5 = st.columns(2)

    col4.metric("F1-Score", "61.70%")
    col5.metric("ROC-AUC", "84.10%")

    st.divider()

    st.subheader("Performance Metrics (%)")

    metrics_df = pd.DataFrame({
        "Metric": [
            "Accuracy",
            "Precision",
            "Recall",
            "F1-Score",
            "ROC-AUC"
        ],
        "Score": [
            74.10,
            50.78,
            78.61,
            61.70,
            84.10
        ]
    })

    st.bar_chart(
        metrics_df.set_index("Metric"),
        color="#3498DB"
    )

    st.divider()

    st.subheader("Model Configuration")

    parameters = pd.DataFrame({
        "Parameter": [
            "Algorithm",
            "C",
            "Class Weight",
            "Solver",
            "Max Iterations",
            "Random State",
            "Cross Validation",
            "Training Split",
            "Testing Split"
        ],
        "Value": [
            "Logistic Regression",
            "0.1",
            "Balanced",
            "Liblinear",
            "1000",
            "42",
            "5-Fold Stratified",
            "80%",
            "20%"
        ]
    })

    st.dataframe(
        parameters,
        hide_index=True,
        use_container_width=True
    )

    st.divider()

    st.subheader("Model Evaluation Insights")

    st.info("""
    The model successfully identified approximately
    79% of customers who actually churned.
    """)

    st.success("""
    The ROC-AUC score of 84.10% indicates useful
    discrimination between churned and retained
    customers.
    """)

    st.warning("""
    Precision remains an area for improvement
    to reduce false positive predictions.
    """)

    st.divider()

    st.subheader("Algorithms Evaluated")

    st.write("✅ Logistic Regression")
    st.write("✅ Decision Tree")
    st.write("✅ Random Forest")

    st.caption(
        "Results are based on the held-out test dataset."
    )