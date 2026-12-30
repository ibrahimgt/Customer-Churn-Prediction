# Customer Churn Prediction

### Route Academy | AI & Machine Learning Final Project

An end-to-end machine learning project that predicts customer
churn in the telecommunications industry using classification
algorithms and an interactive Streamlit application.

---

## Project Overview

Customer churn is a major challenge for telecommunications
companies. Identifying customers who are likely to leave
can help businesses develop effective retention strategies.

This project combines exploratory data analysis, machine
learning, and interactive visualization to support
data-driven business decisions.

## Project Objectives

- Predict whether a customer is likely to churn.
- Identify patterns associated with customer churn.
- Compare multiple machine learning algorithms.
- Address class imbalance.
- Optimize model performance.
- Develop an interactive prediction application.

---

## Dataset

**IBM Telco Customer Churn Dataset**

[Download Dataset from Kaggle](https://www.kaggle.com/datasets/blastchar/telco-customer-churn)

| Property | Value |
|----------|-------|
| Total Customers | 7,043 |
| Original Columns | 21 |
| Input Features | 19 |
| Retained Customers | 5,174 |
| Churned Customers | 1,869 |
| Churn Rate | 26.54% |
| Target Variable | Churn |
| Problem Type | Binary Classification |

---

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib
- Streamlit
- Jupyter Notebook

---

## Machine Learning Workflow

1. Data Collection
2. Exploratory Data Analysis
3. Data Visualization
4. Data Cleaning
5. Feature Preprocessing
6. Train-Test Split
7. Feature Scaling and Encoding
8. Class Imbalance Handling
9. Model Training
10. Cross-Validation
11. Hyperparameter Tuning
12. Model Evaluation
13. Model Export
14. Streamlit Integration

---

## Data Preprocessing

- Converted TotalCharges to numerical values.
- Handled missing values.
- Removed the customerID identifier.
- Encoded the target variable.
- Applied One-Hot Encoding to categorical features.
- Applied StandardScaler to numerical features.
- Used a Scikit-learn Pipeline to prevent data leakage
  during preprocessing and cross-validation.

---

## Machine Learning Models

The following algorithms were evaluated:

- Dummy Classifier (Baseline)
- Logistic Regression
- Decision Tree Classifier
- Random Forest Classifier

Balanced and unweighted configurations were compared using
Stratified 5-Fold Cross-Validation.

GridSearchCV was used for hyperparameter optimization,
with F1-score as the primary selection metric.

---

## Final Model

**Logistic Regression**

| Hyperparameter | Value |
|----------------|-------|
| C | 0.1 |
| Class Weight | Balanced |
| Solver | Liblinear |
| Max Iterations | 1000 |
| Random State | 42 |
| Training Split | 80% |
| Testing Split | 20% |

---

## Model Performance

The following results were obtained on the held-out
test dataset.

| Evaluation Metric | Score |
|-------------------|-------|
| Accuracy | 74.10% |
| Precision | 50.78% |
| Recall | 78.61% |
| F1-Score | 61.70% |
| ROC-AUC | 84.10% |

The final model identified approximately 79% of actual
churn cases. Precision remains an area for improvement,
particularly for reducing false positive predictions.

---

## Application Features

### Home

- Customer statistics
- Churn overview
- Dataset preview

### Customer Prediction

- Interactive customer information form
- Churn classification
- Churn and retention scores
- Retention recommendations

### Analytics Dashboard

- Interactive customer filters
- Churn distribution
- Contract analysis
- Internet service analysis
- Payment method analysis
- Tenure analysis
- Filtered dataset download

### Model Performance

- Classification metrics
- Model configuration
- Performance visualization
- Evaluation insights

### About Us

- Project overview
- Team information
- Technologies used
- Dataset information

---

## Project Structure

```text
Customer-Churn-Prediction/
│
├── data/
│   └── churn.csv
│
├── model/
│   ├── __init__.py
│   ├── preprocess.py
│   ├── predict.py
│   └── churn_model.pkl
│
├── app.py
├── churn_analysis.ipynb
├── requirements.txt
├── CONTRIBUTIONS.md
├── README.md
└── .gitignore
```

---

## Installation and Setup

### 1. Download the Repository

Clone or download this repository and open the project
directory in your terminal.

### 2. Create a Virtual Environment

Python 3.13 is recommended to match the development
environment.

```bash
python -m venv .venv
```

### 3. Activate the Virtual Environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

macOS and Linux:

```bash
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Prepare the Dataset

If the dataset is not included, download it from Kaggle
and save it as `data/churn.csv`.

Ensure that the trained pipeline exists at
`model/churn_model.pkl`.

To reproduce the training process, run all cells in
`churn_analysis.ipynb` in order.

### 6. Run the Application

```bash
python -m streamlit run app.py
```

Open the following URL in your browser:

http://localhost:8501

---

## Key Findings

- Month-to-month contracts showed higher churn rates.
- Customers who churned had higher average monthly charges.
- Customers with shorter tenure showed higher churn rates.
- Fiber optic customers showed higher churn rates.
- Electronic check users showed higher churn rates.

---

## Future Improvements

- Explore advanced classification algorithms.
- Improve model precision.
- Optimize classification thresholds.
- Investigate probability calibration.
- Monitor model performance on new customer data.

---

## Team Members

- Ibrahim Galal Taha Ahmed
- Nourhan Ali Mahgoub Elghrawy

For detailed contributions, see
[Team Contributions](CONTRIBUTIONS.md).

---

## Acknowledgments

- Route Academy
- IBM Telco Customer Churn Dataset
- Kaggle
- Scikit-learn
- Streamlit

---

Developed as part of the Route Academy
AI & Machine Learning Final Project.