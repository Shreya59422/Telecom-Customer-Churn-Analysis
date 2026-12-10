# Telecom Customer Churn Analysis

An end-to-end data analytics and machine learning project that analyzes telecom customer churn, identifies customers at risk of leaving, estimates potential revenue exposure, and provides actionable customer retention strategies through an interactive Streamlit dashboard.

<p align="center">
  <a href="https://telecom-customer-churn-analysis-121026.streamlit.app/">Live Dashboard</a> •
  <a href="https://github.com/Shreya59422/Telecom-Customer-Churn-Analysis">GitHub Repository</a>
</p>

---

## Project Overview

Customer churn is a major challenge for telecommunications companies. Understanding why customers leave and identifying those who are likely to discontinue their services can help businesses improve customer retention and reduce potential revenue loss.

This project uses the IBM Telco Customer Churn dataset to perform exploratory data analysis, feature engineering, machine learning model development, customer risk segmentation, and revenue exposure analysis.

The final solution includes an interactive Streamlit dashboard with four sections:

- Executive Overview
- Churn Analysis
- Risk Segmentation
- Revenue and Retention

## Objectives

- Analyze customer demographics, account information, and subscribed services.
- Identify important factors associated with customer churn.
- Perform data preprocessing and feature engineering.
- Build and compare multiple machine learning classification models.
- Identify customers with low, medium, and high churn risk.
- Estimate potential monthly revenue exposure.
- Develop data-driven customer retention recommendations.
- Present findings through an interactive dashboard.

## Dataset

**Dataset:** IBM Telco Customer Churn

The dataset contains information about telecommunications customers, including demographic details, account information, subscribed services, contract types, payment methods, and churn status.

| Dataset characteristic | Value |
|---|---:|
| Total records | 7,043 |
| Total columns | 21 |
| Predictor variables | 19 |
| Target variable | Churn |
| Existing customers (No churn) | 5,174 |
| Churned customers | 1,869 |
| Overall churn rate | 26.54% |

The original dataset is not included in this repository. Obtain the IBM Telco Customer Churn dataset separately and place it at:

`data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv`

**Note:** The raw dataset is excluded through `.gitignore`. The exported analysis results required by the dashboard are included in the repository.

## Technologies Used

| Category | Tools and Technologies |
|---|---|
| Programming | Python |
| Data manipulation | Pandas, NumPy |
| Data visualization | Matplotlib, Seaborn, Plotly |
| Machine learning | Scikit-learn |
| Advanced models | XGBoost, LightGBM, CatBoost |
| Dashboard | Streamlit |
| Development environment | Jupyter Notebook, VS Code |
| Version control | Git, GitHub |
| Deployment | Streamlit Community Cloud |

## Project Workflow

1. **Data Ingestion:** Load the dataset and examine its structure, data types, and quality.
2. **Data Cleaning:** Handle missing values, validate records, and prepare the dataset for analysis.
3. **Exploratory Data Analysis:** Study churn patterns across customer demographics, services, contracts, and payment methods.
4. **Feature Engineering:** Separate numerical and categorical variables and prepare them for machine learning.
5. **Model Development:** Train and evaluate multiple classification algorithms.
6. **Model Optimization:** Tune model hyperparameters and compare performance.
7. **Risk Segmentation:** Generate customer churn risk scores and categorize customers into three risk groups.
8. **Business Analysis:** Estimate revenue exposure and develop customer retention recommendations.
9. **Dashboard Development:** Build and deploy an interactive Streamlit application.

## Machine Learning Models

The project evaluates multiple classification algorithms:

- Logistic Regression
- Random Forest
- Decision Tree
- Support Vector Machine (SVM)
- Gradient Boosting
- XGBoost
- CatBoost
- LightGBM
- Extra Trees Classifier

The preprocessing pipeline uses `StandardScaler` for numerical variables and `OneHotEncoder` for categorical variables.

A stratified 80:20 train-test split with `random_state=42` was used. Hyperparameter tuning was also performed for selected models.

### Selected Model: Tuned Random Forest

The tuned Random Forest model was selected for customer risk segmentation because of its recall and F1-score performance, which are important when identifying customers who may leave.

| Evaluation metric | Score |
|---|---:|
| Accuracy | 75.73% |
| Precision | 52.90% |
| Recall | 78.07% |
| F1-score | 63.07% |
| ROC-AUC | 84.05% |

**Model selection consideration:** LightGBM achieved the highest accuracy among the tuned models at 80.84%. Random Forest was selected for its higher recall of 78.07%, supporting a retention-focused objective of identifying more potentially churning customers.

## Customer Risk Segmentation

Customers were grouped using their predicted churn risk scores.

| Risk category | Customers | Percentage | Actual churn rate |
|---|---:|---:|---:|
| Low Risk | 3,096 | 43.96% | 5.36% |
| Medium Risk | 1,803 | 25.60% | 25.35% |
| High Risk | 2,144 | 30.44% | 58.12% |

Risk thresholds used:

- **Low Risk:** Probability below 0.30
- **Medium Risk:** Probability from 0.30 to below 0.60
- **High Risk:** Probability of 0.60 or higher

### Key Risk Insights

- High-risk customers have an average tenure of approximately 13 months.
- Approximately 99.77% of high-risk customers have month-to-month contracts.
- Approximately 64.37% use electronic check payments.
- Approximately 88.99% do not have Online Security.
- Approximately 88.15% do not have Tech Support.
- The high-risk segment has an actual churn rate of 58.12%, compared with 5.36% for the low-risk segment.

## Revenue Exposure Analysis

A probability-weighted monthly revenue exposure estimate was calculated using:

`Monthly Revenue Exposure = Monthly Charges × Churn Risk Score`

| Risk category | Monthly revenue | Estimated exposure |
|---|---:|---:|
| Low Risk | $167,015.65 | $22,760.72 |
| Medium Risk | $125,150.95 | $55,680.08 |
| High Risk | $163,950.00 | $126,151.39 |
| **Total** | **$456,116.60** | **$204,592.18** |

The high-risk segment accounts for approximately 61.67% of the estimated monthly revenue exposure.

**Important:** This is a probability-weighted analytical estimate, not a guaranteed financial loss or a calibrated revenue forecast. Model probabilities may be affected by the use of class weighting during training.

## Business Recommendations

| Customer segment | Recommended strategy |
|---|---|
| Low Risk | Loyalty rewards, renewal benefits, and customer satisfaction surveys. |
| Medium Risk | Personalized offers, contract upgrade incentives, and regular follow-ups. |
| High Risk | Priority retention calls, targeted discounts, technical support, and service reviews. |

The objective is to prioritize retention efforts based on customer risk and potential business impact.

## Streamlit Dashboard

The project includes an interactive dashboard with four main pages:

### 1. Executive Overview
- Total customers
- Churned and retained customers
- Overall churn rate
- High-risk customer count
- Average predicted risk
- Monthly revenue
- Estimated revenue exposure

### 2. Churn Analysis
- Customer churn distribution
- Contract-based churn patterns
- Payment method analysis
- Service-related churn patterns

### 3. Risk Segmentation
- Low, medium, and high-risk customer distribution
- Risk segment profiles
- Customer-level risk exploration
- Segment-based business insights

### 4. Revenue and Retention
- Revenue exposure by risk category
- Retention recommendations
- Business insights
- Downloadable analysis results

**Explore the live dashboard:**

https://telecom-customer-churn-analysis-121026.streamlit.app/

## Repository Structure

```text
Telecom-Customer-Churn-Analysis/
│
├── data/
│   └── raw/
│       └── (Place the original dataset here)
│
├── notebooks/
│   ├── 01_Data_Ingestion.ipynb
│   ├── 02_Feature_engineering.ipynb
│   ├── 03_Random Forest Classifier.ipynb
│   ├── 04_Advanced_Models.ipynb
│   ├── 05_boosting_algorithms.ipynb
│   └── 06_Customer_Risk_Segmentation.ipynb
│
├── outputs/
│   ├── consolidated_risk_profile.csv
│   ├── customer_risk_segments.csv
│   ├── key_business_insights.csv
│   ├── model_comparison.csv
│   ├── random_forest_feature_importance.png
│   ├── random_forest_roc_curve.png
│   ├── retention_recommendations.csv
│   ├── revenue_exposure_analysis.csv
│   └── risk_segment_analysis.csv
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Local Setup

### Prerequisites

- Python 3.9 or later
- Git
- Visual Studio Code or Jupyter Notebook

### 1. Clone the repository

```bash
git clone https://github.com/Shreya59422/Telecom-Customer-Churn-Analysis.git
```

### 2. Navigate to the project folder

```bash
cd Telecom-Customer-Churn-Analysis
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Streamlit dashboard

```bash
streamlit run app.py
```

The dashboard will open in your browser, usually at:

`http://localhost:8501`

## Limitations

- The analysis is based on the available IBM Telco Customer Churn dataset.
- The dataset does not contain a dedicated customer complaint column. Service indicators such as Online Security and Tech Support were used for service-related analysis.
- Risk thresholds are provisional business rules rather than statistically optimized decision boundaries.
- The model's predicted probabilities have not been calibrated. Revenue exposure should therefore be interpreted as an estimate.
- The analysis identifies associations and predictive patterns; it does not establish causal relationships.

## Future Enhancements

- Probability calibration and threshold optimization.
- Cost-sensitive model evaluation.
- More advanced customer lifetime value analysis.
- Automated retention campaign recommendations.
- Model monitoring and periodic retraining.
- Integration with real-time customer data.

## References

1. IBM Telco Customer Churn Dataset.
2. Scikit-learn Documentation: https://scikit-learn.org/
3. Pandas Documentation: https://pandas.pydata.org/docs/
4. Streamlit Documentation: https://docs.streamlit.io/
5. XGBoost Documentation: https://xgboost.readthedocs.io/
6. LightGBM Documentation: https://lightgbm.readthedocs.io/

## Authors

**Shreya Reddy S**
**Likitha M S**
**Meghana M**
**Tejashwini S**

B.Tech – Computer Science and Engineering (Data Analytics)

Alliance University, Bengaluru

**Project:** Telecom Customer Churn Analysis

**GitHub:** https://github.com/Shreya59422/Telecom-Customer-Churn-Analysis

**Live Dashboard:** https://telecom-customer-churn-analysis-121026.streamlit.app/

---

*This project was developed as an academic data analytics and machine learning project, combining predictive modeling with practical business insights.*
