# Telecom Customer Churn Analysis

**An End-to-End Data Analytics, Machine Learning and Customer Retention Project**

<p align="center">
  <a href="https://github.com/Shreya59422/Telecom-Customer-Churn-Analysis">GitHub Repository</a> |
  <a href="https://telecom-customer-churn-analysis-121026.streamlit.app/">Live Dashboard</a>
</p>

---

## Project Overview

Customer churn is one of the major challenges faced by telecommunications companies. Identifying customers who are likely to discontinue their services helps businesses improve customer retention, understand customer behavior, and reduce potential revenue loss.

This project focuses on analyzing telecom customer data using Python, exploratory data analysis, machine learning, and customer risk segmentation.

The project uses the IBM Telco Customer Churn dataset to identify important churn patterns, develop predictive classification models, segment customers based on churn risk, and estimate potential monthly revenue exposure.

An interactive Streamlit dashboard is developed to present the findings through visualizations, key performance indicators, and actionable business recommendations.

## Live Project Links

| Resource | Link |
|---|---|
| GitHub Repository | [View Source Code](https://github.com/Shreya59422/Telecom-Customer-Churn-Analysis) |
| Streamlit Dashboard | [Open Live Dashboard](https://telecom-customer-churn-analysis-121026.streamlit.app/) |

---

## Project Objectives

- Analyze customer demographics, account information, and subscribed services.
- Identify factors associated with customer churn.
- Perform data cleaning and feature engineering.
- Conduct exploratory data analysis to discover churn patterns.
- Develop and compare multiple machine learning classification models.
- Identify customers with low, medium, and high churn risk.
- Estimate potential revenue exposure across customer segments.
- Develop data-driven customer retention strategies.
- Build an interactive dashboard for business insights and visualization.

---

## Dataset Description

**Dataset:** IBM Telco Customer Churn

The dataset contains customer information, including demographic details, account information, subscribed services, payment methods, contract types, and churn status.

### Dataset Summary

| Description | Value |
|---|---:|
| Total Customers | 7,043 |
| Total Columns | 21 |
| Predictor Variables | 19 |
| Target Variable | Churn |
| Retained Customers | 5,174 |
| Churned Customers | 1,869 |
| Overall Churn Rate | 26.54% |

The target variable is `Churn`, which indicates whether a customer has discontinued the service.

**Dataset availability:** The original dataset is not included in this repository. It must be obtained separately and placed inside:

`data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv`

The raw dataset is excluded from GitHub through `.gitignore`.

---

## Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Manipulation | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn, Plotly |
| Machine Learning | Scikit-learn |
| Advanced Models | XGBoost, LightGBM, CatBoost |
| Dashboard Development | Streamlit |
| Development Environment | Jupyter Notebook, VS Code |
| Version Control | Git, GitHub |
| Deployment | Streamlit Community Cloud |

---

## Project Workflow

The project follows an end-to-end data analytics and machine learning workflow.

1. **Data Ingestion:** Load the IBM Telco Customer Churn dataset and inspect its structure.
2. **Data Cleaning:** Handle missing values, validate data types, and prepare the dataset.
3. **Exploratory Data Analysis:** Analyze churn patterns across customer demographics, contracts, payment methods, and subscribed services.
4. **Feature Engineering:** Prepare numerical and categorical variables for machine learning.
5. **Model Development:** Train multiple classification algorithms.
6. **Model Evaluation:** Compare model performance using accuracy, precision, recall, F1-score, and ROC-AUC.
7. **Hyperparameter Tuning:** Optimize selected machine learning models.
8. **Customer Risk Segmentation:** Generate churn risk scores and classify customers into three risk categories.
9. **Revenue Exposure Analysis:** Estimate probability-weighted monthly revenue exposure.
10. **Business Recommendations:** Develop retention strategies based on customer risk profiles.
11. **Dashboard Development:** Build and deploy an interactive Streamlit dashboard.

---

## Exploratory Data Analysis

Exploratory Data Analysis was performed to understand customer behavior and identify patterns associated with churn.

### Key Findings

- Month-to-month contract customers have a churn rate of approximately 42.71%.
- One-year contract customers have a churn rate of approximately 11.27%.
- Two-year contract customers have a churn rate of approximately 2.83%.
- Customers using electronic check payments have a churn rate of approximately 45.29%.
- Customers with fiber optic internet have a churn rate of approximately 41.89%.
- Customers without Online Security have a churn rate of approximately 41.77%.
- Customers without Tech Support have a churn rate of approximately 41.64%.
- Customers who churn have a median tenure of approximately 10 months, compared with approximately 38 months for retained customers.

These findings indicate that contract type, payment method, tenure, and service subscriptions are important factors associated with customer churn.

---

## Machine Learning Models

Multiple classification algorithms were developed and evaluated to identify customers likely to churn.

### Models Evaluated

- Logistic Regression
- Random Forest Classifier
- Decision Tree Classifier
- Support Vector Machine (SVM)
- Gradient Boosting
- XGBoost
- CatBoost
- LightGBM
- Extra Trees Classifier

### Model Evaluation Metrics

The models were evaluated using:

- Accuracy
- Precision
- Recall
- F1-score
- ROC-AUC

The dataset was divided into an 80:20 stratified training and testing split using `random_state=42`.

The preprocessing pipeline included:

- StandardScaler for numerical features.
- OneHotEncoder for categorical features.

### Tuned Model Comparison

| Model | Accuracy | Precision | Recall | F1-score | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| Logistic Regression | 80.48% | 65.52% | 55.88% | 60.32% | 84.13% |
| Gradient Boosting | 80.48% | 67.13% | 51.87% | 58.52% | 84.63% |
| Random Forest | 75.73% | 52.90% | 78.07% | 63.07% | 84.05% |
| CatBoost | 80.27% | 66.55% | 51.60% | 58.13% | 84.55% |
| XGBoost | 80.55% | 67.24% | 52.14% | 58.73% | 84.84% |
| LightGBM | 80.84% | 67.69% | 53.21% | 59.58% | 84.81% |

### Selected Model: Tuned Random Forest

The tuned Random Forest model was selected for customer risk segmentation because it achieved higher recall and F1-score among the tuned models.

| Metric | Performance |
|---|---:|
| Accuracy | 75.73% |
| Precision | 52.90% |
| Recall | 78.07% |
| F1-score | 63.07% |
| ROC-AUC | 84.05% |

Although LightGBM achieved the highest accuracy among the tuned models, Random Forest was selected because identifying more potentially churning customers is important for a retention-focused business objective.

---

## Customer Risk Segmentation

Customers were categorized into three risk groups based on their predicted churn probabilities.

### Risk Categories

| Risk Category | Probability Range |
|---|---|
| Low Risk | Below 0.30 |
| Medium Risk | 0.30 to below 0.60 |
| High Risk | 0.60 and above |

### Customer Distribution

| Risk Category | Customers | Percentage | Actual Churn Rate |
|---|---:|---:|---:|
| Low Risk | 3,096 | 43.96% | 5.36% |
| Medium Risk | 1,803 | 25.60% | 25.35% |
| High Risk | 2,144 | 30.44% | 58.12% |
| **Total** | **7,043** | **100%** | — |

### Key Risk Insights

**Low-Risk Customers**
- Average tenure: 46.59 months.
- Average monthly charges: $53.95.
- Actual churn rate: 5.36%.
- Most common contract type: Two-year contract.

**Medium-Risk Customers**
- Average tenure: 30.89 months.
- Average monthly charges: $69.41.
- Actual churn rate: 25.35%.
- Most common contract type: Month-to-month.

**High-Risk Customers**
- Average tenure: 13.08 months.
- Average monthly charges: $76.47.
- Actual churn rate: 58.12%.
- Approximately 99.77% have month-to-month contracts.
- Approximately 64.37% use electronic check payments.
- Approximately 88.99% do not have Online Security.
- Approximately 88.15% do not have Tech Support.

The high-risk segment has a substantially higher observed churn rate than the low-risk segment, making it a priority for customer retention activities.

---

## Revenue Exposure Analysis

Revenue exposure was estimated using customer monthly charges and predicted churn risk scores.

**Calculation:**

`Estimated Revenue Exposure = Monthly Charges × Churn Risk Score`

### Revenue Exposure by Risk Category

| Risk Category | Monthly Revenue | Estimated Monthly Exposure |
|---|---:|---:|
| Low Risk | $167,015.65 | $22,760.72 |
| Medium Risk | $125,150.95 | $55,680.08 |
| High Risk | $163,950.00 | $126,151.39 |
| **Total** | **$456,116.60** | **$204,592.18** |

### Business Insights

- Total monthly revenue represented in the dataset is approximately $456,116.60.
- Estimated probability-weighted monthly revenue exposure is approximately $204,592.18.
- The high-risk segment contributes approximately 61.67% of the estimated exposure.
- High-risk customers represent approximately 44.86% of total monthly revenue.

**Note:** Revenue exposure is a probability-weighted analytical estimate, not a guaranteed financial loss or calibrated revenue forecast. The model's predicted probabilities have not been calibrated, and class weighting was used during training.

---

## Customer Retention Recommendations

Based on customer risk profiles, the following retention strategies are recommended.

| Customer Segment | Recommended Strategy | Priority |
|---|---|---|
| Low Risk | Loyalty rewards, renewal benefits, satisfaction surveys | Maintain |
| Medium Risk | Personalized offers, contract upgrade incentives, regular follow-ups | Monitor |
| High Risk | Priority retention calls, targeted discounts, technical support, service reviews | Immediate Attention |

The objective is to prioritize retention activities based on customer churn risk and potential business impact.

---

## Streamlit Dashboard

An interactive Streamlit dashboard was developed to present the analysis and business findings.

The dashboard contains four main sections.

### 1. Executive Overview

- Total customers
- Churned customers
- Retained customers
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
- Customer risk profiles
- Customer-level risk exploration
- Segment-based insights

### 4. Revenue and Retention

- Revenue exposure by customer segment
- Retention recommendations
- Business insights
- Downloadable analysis results

**Live Dashboard:**  
https://telecom-customer-churn-analysis-121026.streamlit.app/

---

## Dashboard Screenshots

The following screenshots showcase the four main sections of the interactive dashboard.

### 1. Executive Overview

![Executive Overview - Part 1](screenshots/01a_executive_overview.png)

![Executive Overview - Part 2](screenshots/01b_executive_overview.png)

### 2. Churn Analysis

![Churn Analysis - Part 1](screenshots/02a_churn_analysis.png)

![Churn Analysis - Part 2](screenshots/02b_churn_analysis.png)

### 3. Customer Risk Segmentation

![Risk Segmentation - Part 1](screenshots/03a_risk_segmentation.png)

![Risk Segmentation - Part 2](screenshots/03b_risk_segmentation.png)

### 4. Revenue and Retention

![Revenue and Retention - Part 1](screenshots/04a_revenue_retention.png)

![Revenue and Retention - Part 2](screenshots/04b_revenue_retention.png)

---

## Repository Structure

```text
Telecom-Customer-Churn-Analysis/
│
├── data/
│   └── raw/
│       └── (Original dataset - not included)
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
├── screenshots/
│   ├── 01a_executive_overview.png
│   ├── 01b_executive_overview.png
│   ├── 02a_churn_analysis.png
│   ├── 02b_churn_analysis.png
│   ├── 03a_risk_segmentation.png
│   ├── 03b_risk_segmentation.png
│   ├── 04a_revenue_retention.png
│   └── 04b_revenue_retention.png
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Installation and Local Setup

### Prerequisites

- Python 3.9 or later
- Git
- Visual Studio Code or Jupyter Notebook

### Step 1: Clone the repository

```bash
git clone https://github.com/Shreya59422/Telecom-Customer-Churn-Analysis.git
```

### Step 2: Navigate to the project directory

```bash
cd Telecom-Customer-Churn-Analysis
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

### Step 4: Activate the virtual environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Add the dataset

Download the IBM Telco Customer Churn dataset separately and place it at:

```text
data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv
```

### Step 7: Run the Streamlit dashboard

```bash
streamlit run app.py
```

The dashboard will usually be available at:

`http://localhost:8501`

---

## Limitations

- The analysis is based on the available IBM Telco Customer Churn dataset.
- The dataset does not contain a dedicated customer complaint column. Online Security and Tech Support were used as service indicators for related analysis.
- Risk thresholds are provisional business rules and not statistically optimized decision boundaries.
- Predicted probabilities have not been calibrated.
- Revenue exposure is an estimate and should not be interpreted as guaranteed financial loss.
- The analysis identifies predictive associations and does not establish causal relationships.

## Future Enhancements

- Probability calibration and decision threshold optimization.
- Cost-sensitive model evaluation.
- Customer lifetime value analysis.
- Automated retention campaign recommendations.
- Model monitoring and periodic retraining.
- Integration with real-time customer data.

---

## References

1. IBM Telco Customer Churn Dataset.
2. Scikit-learn Documentation – https://scikit-learn.org/
3. Pandas Documentation – https://pandas.pydata.org/docs/
4. Streamlit Documentation – https://docs.streamlit.io/
5. XGBoost Documentation – https://xgboost.readthedocs.io/
6. LightGBM Documentation – https://lightgbm.readthedocs.io/

---

## Authors

**Shreya Reddy S**  
**Likitha M S**  
**Meghana M**  
**Tejashwini S**

B.Tech – Computer Science and Engineering (Data Analytics)  
Alliance University, Bengaluru

**Project:** Telecom Customer Churn Analysis

**GitHub Repository:**  
https://github.com/Shreya59422/Telecom-Customer-Churn-Analysis

**Live Dashboard:**  
https://telecom-customer-churn-analysis-121026.streamlit.app/

---

*An academic data analytics and machine learning project combining predictive modeling, customer risk segmentation, and business intelligence for customer retention.*
