import pandas as pd


FEATURE_COLUMNS = [
    "gender",
    "SeniorCitizen",
    "Partner",
    "Dependents",
    "tenure",
    "PhoneService",
    "MultipleLines",
    "InternetService",
    "OnlineSecurity",
    "OnlineBackup",
    "DeviceProtection",
    "TechSupport",
    "StreamingTV",
    "StreamingMovies",
    "Contract",
    "PaperlessBilling",
    "PaymentMethod",
    "MonthlyCharges",
    "TotalCharges"
]


def preprocess_input(data):

    missing_columns = [
        column for column in FEATURE_COLUMNS
        if column not in data
    ]

    if missing_columns:
        raise ValueError(
            f"Missing features: {missing_columns}"
        )

    df = pd.DataFrame([data])

    df = df[FEATURE_COLUMNS].copy()

    numerical_columns = [
        "SeniorCitizen",
        "tenure",
        "MonthlyCharges",
        "TotalCharges"
    ]

    for column in numerical_columns:
        df[column] = pd.to_numeric(
            df[column],
            errors="raise"
        )

    return df