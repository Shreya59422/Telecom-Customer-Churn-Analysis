
import streamlit as st
import pandas as pd
import plotly.express as px
import os

# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Telecom Customer Churn Analytics",
    page_icon=None,
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# PROFESSIONAL DASHBOARD STYLING
# =====================================================

st.markdown("""
<style>
    .stApp {
        background-color: #F4F7FB;
    }

    [data-testid="stHeader"] {
        background-color: #F4F7FB;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }

    h1, h2, h3 {
        color: #17365D !important;
        font-weight: 700 !important;
    }

    p, label, .stMarkdown {
        color: #334155;
    }

    [data-testid="stMetric"] {
        background-color: #FFFFFF;
        border: 1px solid #DCE5F0;
        border-radius: 12px;
        padding: 18px;
        box-shadow: 0 3px 8px rgba(15, 40, 75, 0.05);
    }

    [data-testid="stMetricLabel"] {
        color: #475569 !important;
        font-size: 14px !important;
    }

    [data-testid="stMetricValue"] {
        color: #17365D !important;
        font-size: 27px !important;
        font-weight: 700 !important;
    }

    [data-testid="stSidebar"] {
        background-color: #EAF0F8;
    }

    [data-testid="stSidebar"] * {
        color: #17365D;
    }

    .insight-card {
        background-color: #FFFFFF;
        border: 1px solid #DCE5F0;
        border-left: 5px solid #2563A6;
        border-radius: 10px;
        padding: 18px;
        margin-bottom: 13px;
        color: #24364B !important;
        box-shadow: 0 2px 6px rgba(15, 40, 75, 0.04);
    }

    .insight-card h4 {
        color: #17365D !important;
        margin-top: 0;
        margin-bottom: 8px;
        font-size: 16px;
    }

    .insight-card p {
        color: #334155 !important;
        margin-bottom: 0;
        line-height: 1.6;
    }

    .section-subtitle {
        color: #64748B !important;
        font-size: 15px;
    }

    div[data-testid="stPlotlyChart"] {
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 12px;
        padding: 10px;
    }

    hr {
        border-color: #DCE5F0;
    }
</style>
""", unsafe_allow_html=True)


# =====================================================
# DATA LOADING
# =====================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(BASE_DIR, "outputs")


@st.cache_data
def load_data():

    customers = pd.read_csv(
        os.path.join(OUTPUT_DIR, "customer_risk_segments.csv")
    )

    risk_analysis = pd.read_csv(
        os.path.join(OUTPUT_DIR, "risk_segment_analysis.csv")
    )

    risk_profile = pd.read_csv(
        os.path.join(OUTPUT_DIR, "consolidated_risk_profile.csv")
    )

    revenue = pd.read_csv(
        os.path.join(OUTPUT_DIR, "revenue_exposure_analysis.csv")
    )

    retention = pd.read_csv(
        os.path.join(OUTPUT_DIR, "retention_recommendations.csv")
    )

    insights = pd.read_csv(
        os.path.join(OUTPUT_DIR, "key_business_insights.csv")
    )

    return customers, risk_analysis, risk_profile, revenue, retention, insights


try:
    (
        customers,
        risk_analysis,
        risk_profile,
        revenue,
        retention,
        insights
    ) = load_data()

except Exception as e:
    st.error(f"Unable to load project data: {e}")
    st.info("Check that the required CSV files are available in the outputs folder.")
    st.stop()


# =====================================================
# COMMON CALCULATIONS
# =====================================================

total_customers = len(customers)

churned_customers = int(customers["Actual_Churn"].sum())

retained_customers = total_customers - churned_customers

churn_rate = churned_customers / total_customers * 100

retention_rate = retained_customers / total_customers * 100

monthly_revenue = customers["MonthlyCharges"].sum()

high_risk_customers = (
    customers["Risk_Segment"] == "High Risk"
).sum()

medium_risk_customers = (
    customers["Risk_Segment"] == "Medium Risk"
).sum()

low_risk_customers = (
    customers["Risk_Segment"] == "Low Risk"
).sum()

average_risk = customers["Churn_Risk_Score"].mean()

total_exposure = customers["Revenue_Exposure"].sum()

high_risk_data = customers[
    customers["Risk_Segment"] == "High Risk"
]

high_risk_churn_rate = (
    high_risk_data["Actual_Churn"].mean() * 100
)

high_risk_exposure = high_risk_data["Revenue_Exposure"].sum()

high_risk_share = (
    high_risk_exposure / total_exposure * 100
    if total_exposure else 0
)

risk_colors = {
    "Low Risk": "#26966B",
    "Medium Risk": "#E5A32B",
    "High Risk": "#D94B4B"
}

# =====================================================
# SIDEBAR
# =====================================================

st.sidebar.title("TELECOM ANALYTICS")

st.sidebar.markdown("---")

page = st.sidebar.radio(
    "DASHBOARD NAVIGATION",
    [
        "Executive Overview",
        "Churn Analysis",
        "Risk Segmentation",
        "Revenue and Retention"
    ]
)

st.sidebar.markdown("---")

st.sidebar.markdown("PROJECT INFORMATION")
st.sidebar.caption("Project: Telecom Customer Churn Analysis")
st.sidebar.caption("Dataset: IBM Telco Customer Churn")
st.sidebar.caption("Technology: Python, Machine Learning and Streamlit")

st.sidebar.markdown("---")
st.sidebar.caption("Academic Microproject")


# =====================================================
# PAGE 1: EXECUTIVE OVERVIEW
# =====================================================

if page == "Executive Overview":

    st.title("Telecom Customer Churn Analysis")

    st.markdown(
        '<p class="section-subtitle">'
        'Executive Overview | Customer Retention and Business Intelligence'
        '</p>',
        unsafe_allow_html=True
    )

    st.divider()

    st.subheader("Key Performance Indicators")

    # Eight KPI cards

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Customers", f"{total_customers:,}")
    c2.metric("Churned Customers", f"{churned_customers:,}")
    c3.metric("Retained Customers", f"{retained_customers:,}")
    c4.metric("Overall Churn Rate", f"{churn_rate:.2f}%")

    c5, c6, c7, c8 = st.columns(4)

    c5.metric("High-Risk Customers", f"{high_risk_customers:,}")
    c6.metric("Average Predicted Risk", f"{average_risk:.2%}")
    c7.metric("Monthly Revenue", f"${monthly_revenue:,.2f}")
    c8.metric("Revenue Exposure", f"${total_exposure:,.2f}")

    st.divider()

    # Customer distribution

    st.subheader("Customer Overview")

    col1, col2 = st.columns(2)

    churn_data = pd.DataFrame({
        "Customer Status": ["Retained", "Churned"],
        "Customers": [retained_customers, churned_customers]
    })

    with col1:

        fig = px.pie(
            churn_data,
            names="Customer Status",
            values="Customers",
            hole=0.55,
            color="Customer Status",
            color_discrete_map={
                "Retained": "#26966B",
                "Churned": "#D94B4B"
            },
            title="Retained vs Churned Customers"
        )

        fig.update_layout(
            template="plotly_white",
            height=380
        )

        st.plotly_chart(fig, width="stretch")

    with col2:

        risk_counts = (
            customers["Risk_Segment"]
            .value_counts()
            .reindex(["Low Risk", "Medium Risk", "High Risk"])
            .fillna(0)
            .rename_axis("Risk Segment")
            .reset_index(name="Customers")
        )

        fig = px.bar(
            risk_counts,
            x="Risk Segment",
            y="Customers",
            color="Risk Segment",
            text="Customers",
            color_discrete_map=risk_colors,
            title="Customer Risk Distribution"
        )

        fig.update_layout(
            template="plotly_white",
            height=380,
            showlegend=False
        )

        st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # Written business insights

    st.subheader("Key Business Insights")

    written_insights = [
        (
            "1. Customer Churn",
            f"Out of {total_customers:,} customers, {churned_customers:,} have discontinued "
            f"the service. The overall historical churn rate is {churn_rate:.2f}%, "
            "indicating that customer retention is an important business priority."
        ),
        (
            "2. High-Risk Customer Group",
            f"{high_risk_customers:,} customers ({high_risk_customers / total_customers * 100:.2f}% "
            "of the customer base) are classified as high risk. Their observed historical "
            f"churn rate is {high_risk_churn_rate:.2f}%."
        ),
        (
            "3. Contract Type",
            "Month-to-month contracts dominate the high-risk segment. Approximately "
            "99.77% of high-risk customers belong to this contract category. "
            "Contract upgrade incentives may be worth testing."
        ),
        (
            "4. Customer Tenure",
            f"High-risk customers have an average tenure of "
            f"{high_risk_data['tenure'].mean():.2f} months. This suggests that "
            "the early customer relationship is an important period for retention efforts."
        ),
        (
            "5. Payment Method",
            "Electronic check is the dominant payment method among high-risk customers. "
            "Approximately 64.37% of this group use electronic checks."
        ),
        (
            "6. Additional Services",
            "Approximately 88.99% of high-risk customers do not have Online Security, "
            "while 88.15% do not have Tech Support. These service indicators can help "
            "identify opportunities for targeted support."
        ),
        (
            "7. Revenue Exposure",
            f"The total probability-weighted monthly revenue exposure is "
            f"${total_exposure:,.2f}. The high-risk segment contributes "
            f"${high_risk_exposure:,.2f}, or {high_risk_share:.2f}% of this exposure."
        )
    ]

    for heading, description in written_insights:

        st.markdown(
            f"""
            <div class="insight-card">
                <h4>{heading}</h4>
                <p>{description}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.caption(
        "Insights describe observed patterns and model-based estimates. "
        "They do not establish causation or guarantee future outcomes."
    )


# =====================================================
# PAGE 2: CHURN ANALYSIS
# =====================================================

elif page == "Churn Analysis":

    st.title("Customer Churn Analysis")

    st.markdown(
        "Explore historical churn patterns across contracts, tenure, "
        "payment methods, charges and service indicators."
    )

    st.divider()

    st.subheader("Analysis Filters")

    f1, f2 = st.columns(2)

    with f1:

        contract_options = ["All"] + sorted(
            customers["Contract"].dropna().unique().tolist()
        )

        selected_contract = st.selectbox(
            "Contract Type",
            contract_options
        )

    with f2:

        internet_options = ["All"] + sorted(
            customers["InternetService"].dropna().unique().tolist()
        )

        selected_internet = st.selectbox(
            "Internet Service",
            internet_options
        )

    filtered = customers.copy()

    if selected_contract != "All":
        filtered = filtered[
            filtered["Contract"] == selected_contract
        ]

    if selected_internet != "All":
        filtered = filtered[
            filtered["InternetService"] == selected_internet
        ]

    st.info(f"Customers matching filters: {len(filtered):,}")

    st.divider()

    st.subheader("Historical Churn by Contract Type")

    contract_churn = (
        filtered.groupby("Contract")["Actual_Churn"]
        .mean()
        .mul(100)
        .reset_index()
    )

    contract_churn.columns = ["Contract", "Churn Rate"]

    fig = px.bar(
        contract_churn,
        x="Contract",
        y="Churn Rate",
        color="Contract",
        text_auto=".2f",
        title="Churn Rate by Contract"
    )

    fig.update_layout(
        template="plotly_white",
        yaxis_title="Churn Rate (%)"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    st.subheader("Historical Churn by Tenure")

    tenure_data = filtered.copy()

    tenure_data["Tenure Group"] = pd.cut(
        tenure_data["tenure"],
        bins=[-1, 12, 24, 36, 48, 60, 72],
        labels=[
            "0-12 Months",
            "13-24 Months",
            "25-36 Months",
            "37-48 Months",
            "49-60 Months",
            "61-72 Months"
        ]
    )

    tenure_churn = (
        tenure_data.groupby("Tenure Group", observed=False)["Actual_Churn"]
        .mean()
        .mul(100)
        .reset_index()
    )

    tenure_churn.columns = ["Tenure Group", "Churn Rate"]

    fig = px.bar(
        tenure_churn,
        x="Tenure Group",
        y="Churn Rate",
        color="Churn Rate",
        text_auto=".2f",
        color_continuous_scale="Blues",
        title="Churn Rate by Customer Tenure"
    )

    fig.update_layout(
        template="plotly_white",
        yaxis_title="Churn Rate (%)"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        payment_churn = (
            filtered.groupby("PaymentMethod")["Actual_Churn"]
            .mean()
            .mul(100)
            .reset_index()
        )

        payment_churn.columns = ["Payment Method", "Churn Rate"]

        fig = px.bar(
            payment_churn,
            x="Payment Method",
            y="Churn Rate",
            color="Churn Rate",
            title="Churn by Payment Method"
        )

        fig.update_layout(
            template="plotly_white",
            xaxis_tickangle=-25,
            yaxis_title="Churn Rate (%)"
        )

        st.plotly_chart(fig, use_container_width=True)

    with col2:

        fig = px.box(
            filtered,
            x="Actual_Churn",
            y="MonthlyCharges",
            color="Actual_Churn",
            title="Monthly Charges by Churn Status",
            labels={
                "Actual_Churn": "Churn Status",
                "MonthlyCharges": "Monthly Charges"
            }
        )

        fig.update_layout(
            template="plotly_white",
            xaxis=dict(
                tickmode="array",
                tickvals=[0, 1],
                ticktext=["Retained", "Churned"]
            )
        )

        st.plotly_chart(fig, use_container_width=True)

    st.divider()

    st.subheader("Service Indicators")

    s1, s2 = st.columns(2)

    with s1:

        security = (
            filtered.groupby("OnlineSecurity")["Actual_Churn"]
            .mean()
            .mul(100)
            .reset_index()
        )

        security.columns = ["Online Security", "Churn Rate"]

        fig = px.bar(
            security,
            x="Online Security",
            y="Churn Rate",
            title="Churn by Online Security"
        )

        fig.update_layout(template="plotly_white")

        st.plotly_chart(fig, use_container_width=True)

    with s2:

        support = (
            filtered.groupby("TechSupport")["Actual_Churn"]
            .mean()
            .mul(100)
            .reset_index()
        )

        support.columns = ["Tech Support", "Churn Rate"]

        fig = px.bar(
            support,
            x="Tech Support",
            y="Churn Rate",
            title="Churn by Tech Support"
        )

        fig.update_layout(template="plotly_white")

        st.plotly_chart(fig, use_container_width=True)

    st.caption(
        "These results show historical associations, not proof of causation."
    )


# =====================================================
# PAGE 3: RISK SEGMENTATION
# =====================================================

elif page == "Risk Segmentation":

    st.title("Customer Risk Segmentation")

    st.markdown(
        "Classification of customers into low, medium and high churn-risk groups."
    )

    st.divider()

    low_count = (customers["Risk_Segment"] == "Low Risk").sum()
    medium_count = (customers["Risk_Segment"] == "Medium Risk").sum()
    high_count = (customers["Risk_Segment"] == "High Risk").sum()

    c1, c2, c3 = st.columns(3)

    c1.metric("Low-Risk Customers", f"{low_count:,}")
    c2.metric("Medium-Risk Customers", f"{medium_count:,}")
    c3.metric("High-Risk Customers", f"{high_count:,}")

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        risk_counts = (
            customers["Risk_Segment"]
            .value_counts()
            .reindex(["Low Risk", "Medium Risk", "High Risk"])
            .fillna(0)
            .rename_axis("Risk Segment")
            .reset_index(name="Customers")
        )

        fig = px.pie(
            risk_counts,
            names="Risk Segment",
            values="Customers",
            hole=0.5,
            color="Risk Segment",
            color_discrete_map=risk_colors,
            title="Risk Segment Composition"
        )

        fig.update_layout(template="plotly_white")

        st.plotly_chart(fig, use_container_width=True)

    with col2:

        fig = px.bar(
            risk_analysis,
            x="Risk_Segment",
            y="Actual_Churn_Rate",
            color="Risk_Segment",
            text="Actual_Churn_Rate",
            color_discrete_map=risk_colors,
            title="Actual Churn Rate by Risk Segment"
        )

        fig.update_traces(
            texttemplate="%{text:.2f}%",
            textposition="outside"
        )

        fig.update_layout(
            template="plotly_white",
            showlegend=False,
            yaxis_title="Actual Churn Rate (%)"
        )

        st.plotly_chart(fig, use_container_width=True)

    st.divider()

    st.subheader("Consolidated Risk Profile")

    st.dataframe(
        risk_profile,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    st.subheader("Explore Risk Groups")

    selected_risk = st.selectbox(
        "Select Risk Segment",
        ["Low Risk", "Medium Risk", "High Risk"]
    )

    selected_customers = customers[
        customers["Risk_Segment"] == selected_risk
    ]

    a, b, c = st.columns(3)

    a.metric("Customers", f"{len(selected_customers):,}")

    b.metric(
        "Average Tenure",
        f"{selected_customers['tenure'].mean():.2f} months"
    )

    c.metric(
        "Average Monthly Charges",
        f"${selected_customers['MonthlyCharges'].mean():.2f}"
    )

    st.dataframe(
        selected_customers[
            [
                "Risk_Segment",
                "Churn_Risk_Score",
                "Actual_Churn",
                "tenure",
                "MonthlyCharges",
                "Contract",
                "PaymentMethod"
            ]
        ].head(100),
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Risk thresholds: Low < 0.30, Medium 0.30 to below 0.60, "
        "High 0.60 or above. Thresholds are provisional business rules."
    )


# =====================================================
# PAGE 4: REVENUE AND RETENTION
# =====================================================

elif page == "Revenue and Retention":

    st.title("Revenue Exposure and Retention Strategy")

    st.markdown(
        "Evaluate model-based revenue exposure and identify "
        "retention actions for each customer risk group."
    )

    st.divider()

    total_monthly_revenue = revenue["Monthly_Revenue"].sum()

    total_expected_exposure = revenue[
        "Expected_Revenue_Exposure"
    ].sum()

    high_exposure = revenue.loc[
        revenue["Risk_Segment"] == "High Risk",
        "Expected_Revenue_Exposure"
    ].sum()

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Total Monthly Revenue",
        f"${total_monthly_revenue:,.2f}"
    )

    c2.metric(
        "Total Revenue Exposure",
        f"${total_expected_exposure:,.2f}"
    )

    c3.metric(
        "High-Risk Revenue Exposure",
        f"${high_exposure:,.2f}"
    )

    st.divider()

    st.subheader("Revenue Exposure by Risk Segment")

    fig = px.bar(
        revenue,
        x="Risk_Segment",
        y="Expected_Revenue_Exposure",
        color="Risk_Segment",
        text_auto=",.2f",
        color_discrete_map=risk_colors,
        title="Probability-Weighted Monthly Revenue Exposure"
    )

    fig.update_layout(
        template="plotly_white",
        showlegend=False,
        yaxis_title="Revenue Exposure"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Revenue Analysis Details")

    st.dataframe(
        revenue,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    st.subheader("Customer Retention Strategy")

    for _, row in retention.iterrows():

        with st.container(border=True):

            st.markdown(f"### {row['Risk_Segment']}")

            st.write(
                "**Customer Characteristics:** "
                + str(row["Customer_Characteristics"])
            )

            st.write(
                "**Recommended Actions:** "
                + str(row["Recommended_Actions"])
            )

            st.write(
                "**Business Priority:** "
                + str(row["Business_Priority"])
            )

    st.divider()

    st.subheader("Download Project Analysis")

    download_data = {
        "Customer Risk Segments": customers,
        "Risk Segment Analysis": risk_analysis,
        "Revenue Exposure": revenue,
        "Retention Recommendations": retention,
        "Key Business Insights": insights
    }

    selected_download = st.selectbox(
        "Select a dataset",
        list(download_data.keys())
    )

    csv_data = download_data[selected_download].to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        "Download CSV",
        data=csv_data,
        file_name=selected_download.lower().replace(" ", "_") + ".csv",
        mime="text/csv"
    )

    st.info(
        "Revenue exposure is a probability-weighted estimate, not a "
        "guaranteed forecast of future revenue loss. Model probabilities "
        "have not been calibrated."
    )


# =====================================================
# FOOTER
# =====================================================

st.divider()

st.markdown(
    """
    <div style="
        text-align:center;
        color:#64748B;
        padding:15px;
    ">
        <b>Telecom Customer Churn Analysis</b><br>
        Academic Microproject | Python | Machine Learning | Streamlit
    </div>
    """,
    unsafe_allow_html=True
)
