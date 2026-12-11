import os
import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(
    page_title="Telecom Customer Churn Intelligence",
    page_icon=None,
    layout="wide",
    initial_sidebar_state="expanded",
)

# ------------------------- Styling -------------------------

st.markdown(
    """
    <style>
    .stApp { background: #F7F9FC; color: #24364B; }
    [data-testid="stHeader"] { background: #F7F9FC; }
    .block-container {
        max-width: 1450px;
        padding-top: 1.15rem;
        padding-bottom: 1.5rem;
        padding-left: 2rem;
        padding-right: 2rem;
    }
    h1, h2, h3, h4 { color: #17365D !important; letter-spacing: -0.02em; }
    h1 { font-size: 2rem !important; margin-bottom: 0.15rem !important; }
    h2 { font-size: 1.35rem !important; }
    h3 { font-size: 1.08rem !important; }
    p, label, .stMarkdown { color: #334155; }
    .page-subtitle { color: #64748B; font-size: .94rem; margin: 0 0 .8rem 0; }
    [data-testid="stMetric"] {
        background: #FFFFFF; border: 1px solid #E1E8F0; border-radius: 11px;
        padding: 12px 15px; min-height: 94px;
        box-shadow: 0 2px 7px rgba(15,40,75,.035);
    }
    [data-testid="stMetricLabel"] { color: #64748B !important; font-size: .82rem !important; }
    [data-testid="stMetricValue"] { color: #17365D !important; font-size: 1.55rem !important; font-weight: 700 !important; }
    [data-testid="stSidebar"] { background: #EDF2F8; border-right: 1px solid #E0E7F0; }
    [data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3, [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] label { color: #17365D !important; }
    [data-testid="stPlotlyChart"] {
        background: #FFFFFF; border: 1px solid #E5EAF1;
        border-radius: 11px; padding: 5px;
    }
    .insight-card {
        background: #FFFFFF; border: 1px solid #E1E8F0;
        border-left: 4px solid #2D6A9F; border-radius: 9px;
        padding: 12px 15px; margin-bottom: 9px;
    }
    .insight-card strong { color: #17365D; }
    .insight-card p { color: #475569; margin: 4px 0 0 0; line-height: 1.45; font-size: .91rem; }
    div[data-testid="stExpander"] { background: #FFFFFF; border: 1px solid #E1E8F0; border-radius: 10px; }
    hr { border-color: #E1E8F0; margin-top: .8rem; margin-bottom: .8rem; }
    @media (max-width: 900px) {
        .block-container { padding-left: 1rem; padding-right: 1rem; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

NAVY, BLUE, TEAL, AMBER, RED = "#17365D", "#367FB5", "#26966B", "#E5A32B", "#D94B4B"
RISK_COLORS = {"Low Risk": TEAL, "Medium Risk": AMBER, "High Risk": RED}


def polish_chart(fig, height=300, showlegend=None):
    fig.update_layout(
        template="plotly_white",
        height=height,
        margin=dict(l=55, r=25, t=55, b=65),
        paper_bgcolor="white",
        plot_bgcolor="white",
        font=dict(family="Arial, sans-serif", color="#334155", size=12),
        title=dict(font=dict(size=15, color=NAVY), x=.02, xanchor="left"),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        hoverlabel=dict(bgcolor="white", font_color=NAVY),
    )
    if showlegend is not None:
        fig.update_layout(showlegend=showlegend)
    # Explicit dark text prevents axis labels fading under browser/Streamlit themes.
    fig.update_xaxes(
        showgrid=False,
        linecolor="#CBD5E1",
        tickfont=dict(color="#334155", size=11),
        title_font=dict(color="#24364B", size=12),
        automargin=True,
    )
    fig.update_yaxes(
        gridcolor="#E8EDF3",
        zerolinecolor="#CBD5E1",
        tickfont=dict(color="#334155", size=11),
        title_font=dict(color="#24364B", size=12),
        automargin=True,
    )
    fig.update_layout(
        font=dict(family="Arial, sans-serif", color="#24364B", size=12),
        title=dict(font=dict(size=15, color="#17365D")),
        legend=dict(font=dict(color="#334155", size=11)),
    )
    return fig


def heading(title, subtitle):
    st.title(title)
    st.markdown(f'<div class="page-subtitle">{subtitle}</div>', unsafe_allow_html=True)


def metric_row(items):
    cols = st.columns(len(items))
    for col, (label, value) in zip(cols, items):
        col.metric(label, value)


# ------------------------- Load project data -------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(BASE_DIR, "outputs")


@st.cache_data
def load_data():
    filenames = {
        "customers": "customer_risk_segments.csv",
        "risk_analysis": "risk_segment_analysis.csv",
        "risk_profile": "consolidated_risk_profile.csv",
        "revenue": "revenue_exposure_analysis.csv",
        "retention": "retention_recommendations.csv",
        "insights": "key_business_insights.csv",
    }
    loaded, missing = {}, []
    for key, filename in filenames.items():
        file_path = os.path.join(OUTPUT_DIR, filename)
        if not os.path.isfile(file_path):
            missing.append(filename)
        else:
            loaded[key] = pd.read_csv(file_path)
    if missing:
        raise FileNotFoundError("Missing files in outputs/: " + ", ".join(missing))
    return loaded


try:
    project_data = load_data()
    customers = project_data["customers"].copy()
    risk_analysis = project_data["risk_analysis"]
    risk_profile = project_data["risk_profile"]
    revenue = project_data["revenue"]
    retention = project_data["retention"]
    insights = project_data["insights"]
except Exception as exc:
    st.error(f"Unable to load project data: {exc}")
    st.info("Check that all six required CSV files are present in the outputs folder.")
    st.stop()

required_columns = [
    "Actual_Churn", "Risk_Segment", "Churn_Risk_Score", "MonthlyCharges",
    "tenure", "Contract", "PaymentMethod", "InternetService",
    "OnlineSecurity", "TechSupport", "Revenue_Exposure",
]
missing_columns = [col for col in required_columns if col not in customers.columns]
if missing_columns:
    st.error("customer_risk_segments.csv is missing: " + ", ".join(missing_columns))
    st.stop()

for col in ["Actual_Churn", "Churn_Risk_Score", "MonthlyCharges", "tenure", "Revenue_Exposure"]:
    customers[col] = pd.to_numeric(customers[col], errors="coerce").fillna(0)

# ------------------------- Shared calculations -------------------------

total_customers = len(customers)
churned_customers = int(customers["Actual_Churn"].sum())
retained_customers = total_customers - churned_customers
churn_rate = churned_customers / total_customers * 100 if total_customers else 0
monthly_revenue = customers["MonthlyCharges"].sum()
high_risk_data = customers[customers["Risk_Segment"] == "High Risk"]
high_risk_customers = len(high_risk_data)
average_risk = customers["Churn_Risk_Score"].mean()
total_exposure = customers["Revenue_Exposure"].sum()
high_risk_exposure = high_risk_data["Revenue_Exposure"].sum()
high_risk_share = high_risk_exposure / total_exposure * 100 if total_exposure else 0
high_risk_churn_rate = high_risk_data["Actual_Churn"].mean() * 100 if len(high_risk_data) else 0

# ------------------------- Sidebar -------------------------

st.sidebar.title("TELECOM ANALYTICS")
st.sidebar.caption("Customer Retention Intelligence")
st.sidebar.divider()
page = st.sidebar.radio(
    "DASHBOARD NAVIGATION",
    ["Executive Overview", "Churn Analysis", "Risk Segmentation", "Revenue and Retention"],
)
st.sidebar.divider()
st.sidebar.markdown("**PROJECT INFORMATION**")
st.sidebar.caption("Project: Telecom Customer Churn Analysis")
st.sidebar.caption("Dataset: IBM Telco Customer Churn")
st.sidebar.caption("Tools: Python, Machine Learning, Streamlit")
st.sidebar.divider()
st.sidebar.caption("Academic Microproject")


# ============================================================
# 1. EXECUTIVE OVERVIEW
# ============================================================

if page == "Executive Overview":
    heading(
        "Telecom Customer Churn Intelligence",
        "A concise view of customer retention, churn risk, and business exposure.",
    )
    metric_row([
        ("Total Customers", f"{total_customers:,}"),
        ("Overall Churn Rate", f"{churn_rate:.2f}%"),
        ("High-Risk Customers", f"{high_risk_customers:,}"),
        ("Monthly Revenue", f"${monthly_revenue:,.2f}"),
    ])

    st.divider()
    st.subheader("Customer Overview")
    left, right = st.columns(2)

    churn_summary = pd.DataFrame({
        "Customer Status": ["Retained", "Churned"],
        "Customers": [retained_customers, churned_customers],
    })
    with left:
        fig = px.pie(
            churn_summary, names="Customer Status", values="Customers",
            hole=.58, color="Customer Status",
            color_discrete_map={"Retained": TEAL, "Churned": RED},
            title="Retained vs Churned Customers",
        )
        fig.update_traces(textposition="inside", textinfo="percent",
                          marker=dict(line=dict(color="white", width=2)))
        st.plotly_chart(polish_chart(fig, 285), width="stretch")

    with right:
        risk_counts = (
            customers["Risk_Segment"].value_counts()
            .reindex(["Low Risk", "Medium Risk", "High Risk"]).fillna(0)
            .rename_axis("Risk Segment").reset_index(name="Customers")
        )
        fig = px.bar(
            risk_counts, x="Risk Segment", y="Customers",
            color="Risk Segment", text="Customers",
            color_discrete_map=RISK_COLORS, title="Customer Risk Distribution",
        )
        fig.update_traces(textposition="outside", cliponaxis=False)
        fig.update_layout(showlegend=False, yaxis_title="Number of customers")
        st.plotly_chart(polish_chart(fig, 285, False), width="stretch")

    st.divider()
    st.subheader("Key Business Findings")
    left_insights, right_insights = st.columns(2)
    findings = [
        ("Customer churn",
         f"{churned_customers:,} of {total_customers:,} customers have churned, "
         f"representing a historical churn rate of {churn_rate:.2f}%."),
        ("High-risk segment",
         f"{high_risk_customers:,} customers are classified as high risk. "
         f"Their observed churn rate is {high_risk_churn_rate:.2f}%."),
        ("Revenue exposure",
         f"Estimated probability-weighted monthly exposure is ${total_exposure:,.2f}. "
         f"The high-risk segment contributes {high_risk_share:.2f}%."),
        ("Retention focus",
         "Prioritize early-tenure customers and review contract, payment, and service "
         "patterns when designing retention activities."),
    ]
    for i, (title, detail) in enumerate(findings):
        with (left_insights if i % 2 == 0 else right_insights):
            st.markdown(
                f'<div class="insight-card"><strong>{title}</strong><p>{detail}</p></div>',
                unsafe_allow_html=True,
            )
    st.caption(
        "Historical patterns and model-based estimates are descriptive; "
        "they do not establish causation or guarantee future outcomes."
    )


# ============================================================
# 2. CHURN ANALYSIS
# ============================================================

elif page == "Churn Analysis":
    heading(
        "Customer Churn Analysis",
        "Explore historical churn patterns across contracts, tenure, payments, charges, and services.",
    )

    with st.container(border=True):
        st.markdown("**Analysis Filters**")
        f1, f2 = st.columns(2)
        contract_options = ["All"] + sorted(customers["Contract"].dropna().unique().tolist())
        internet_options = ["All"] + sorted(customers["InternetService"].dropna().unique().tolist())
        with f1:
            selected_contract = st.selectbox("Contract Type", contract_options)
        with f2:
            selected_internet = st.selectbox("Internet Service", internet_options)

    filtered = customers.copy()
    if selected_contract != "All":
        filtered = filtered[filtered["Contract"] == selected_contract]
    if selected_internet != "All":
        filtered = filtered[filtered["InternetService"] == selected_internet]

    if filtered.empty:
        st.warning("No customers match these filters. Please change your selection.")
        st.stop()

    filtered_churn = filtered["Actual_Churn"].mean() * 100
    metric_row([
        ("Customers in View", f"{len(filtered):,}"),
        ("Historical Churn Rate", f"{filtered_churn:.2f}%"),
        ("Monthly Charges", f"${filtered['MonthlyCharges'].sum():,.2f}"),
    ])
    st.divider()
    st.subheader("Churn Patterns")

    c1, c2 = st.columns(2)
    with c1:
        contract_churn = (
            filtered.groupby("Contract")["Actual_Churn"].mean().mul(100)
            .reset_index(name="Churn Rate")
        )
        fig = px.bar(
            contract_churn, x="Contract", y="Churn Rate", color="Contract",
            text="Churn Rate", title="Churn Rate by Contract",
            color_discrete_sequence=[BLUE, TEAL, AMBER],
        )
        fig.update_traces(texttemplate="%{text:.1f}%", textposition="outside")
        fig.update_layout(showlegend=False, xaxis_title="Contract term", yaxis_title="Customers churned (%)")
        st.plotly_chart(polish_chart(fig, 300, False), width="stretch")

    with c2:
        tenure_data = filtered.copy()
        tenure_data["Tenure Group"] = pd.cut(
            tenure_data["tenure"], bins=[-1, 12, 24, 36, 48, 60, 72],
            labels=["0–12 months", "13–24 months", "25–36 months",
                    "37–48 months", "49–60 months", "61–72 months"],
        )
        tenure_churn = (
            tenure_data.groupby("Tenure Group", observed=False)["Actual_Churn"]
            .mean().mul(100).reset_index(name="Churn Rate")
        )
        fig = px.bar(
            tenure_churn, x="Tenure Group", y="Churn Rate",
            color="Churn Rate", color_continuous_scale="Blues",
            text="Churn Rate", title="Churn Rate by Customer Tenure",
        )
        fig.update_traces(texttemplate="%{text:.1f}%", textposition="outside")
        fig.update_layout(coloraxis_showscale=False, yaxis_title="Churn rate (%)")
        st.plotly_chart(polish_chart(fig, 300), width="stretch")

    c3, c4 = st.columns(2)
    with c3:
        payment_churn = (
            filtered.groupby("PaymentMethod")["Actual_Churn"].mean().mul(100)
            .reset_index(name="Churn Rate")
        )
        fig = px.bar(
            payment_churn, x="PaymentMethod", y="Churn Rate",
            color="Churn Rate", color_continuous_scale="Blues",
            text="Churn Rate", title="Churn by Payment Method",
        )
        fig.update_traces(texttemplate="%{text:.1f}%", textposition="outside")
        fig.update_layout(coloraxis_showscale=False, xaxis_tickangle=-20,
                          yaxis_title="Churn rate (%)")
        st.plotly_chart(polish_chart(fig, 300), width="stretch")

    with c4:
        box_data = filtered.copy()
        box_data["Churn Status"] = box_data["Actual_Churn"].map({0: "Retained", 1: "Churned"})
        fig = px.box(
            box_data, x="Churn Status", y="MonthlyCharges", color="Churn Status",
            color_discrete_map={"Retained": BLUE, "Churned": RED},
            title="Monthly Charges by Churn Status",
        )
        fig.update_layout(showlegend=False, xaxis_title="Customer outcome", yaxis_title="Monthly charges ($)")
        st.plotly_chart(polish_chart(fig, 300, False), width="stretch")

    st.divider()
    st.subheader("Service-Related Churn Patterns")
    st.markdown(
        "Compare churn rates across internet and support services. "
        "The rates describe historical customer groups and should not be interpreted as causal effects."
    )

    service_columns = st.columns(3)

    with service_columns[0]:
        internet_churn = (
            filtered.groupby("InternetService")["Actual_Churn"].mean().mul(100)
            .reset_index(name="Churn Rate")
        )
        fig = px.bar(
            internet_churn, x="InternetService", y="Churn Rate",
            color="InternetService", text="Churn Rate",
            color_discrete_sequence=[BLUE, TEAL, AMBER],
            title="Churn Rate by Internet Service",
        )
        fig.update_traces(texttemplate="%{text:.1f}%", textposition="outside")
        fig.update_layout(showlegend=False, xaxis_title="Internet service",
                          yaxis_title="Customers churned (%)")
        st.plotly_chart(polish_chart(fig, 285, False), width="stretch")

    with service_columns[1]:
        security = (
            filtered.groupby("OnlineSecurity")["Actual_Churn"].mean().mul(100)
            .reset_index(name="Churn Rate")
        )
        fig = px.bar(
            security, x="OnlineSecurity", y="Churn Rate",
            color="OnlineSecurity", text="Churn Rate",
            color_discrete_sequence=[BLUE, TEAL, AMBER],
            title="Churn Rate by Online Security",
        )
        fig.update_traces(texttemplate="%{text:.1f}%", textposition="outside")
        fig.update_layout(showlegend=False, xaxis_title="Online security",
                          yaxis_title="Customers churned (%)")
        st.plotly_chart(polish_chart(fig, 285, False), width="stretch")

    with service_columns[2]:
        support = (
            filtered.groupby("TechSupport")["Actual_Churn"].mean().mul(100)
            .reset_index(name="Churn Rate")
        )
        fig = px.bar(
            support, x="TechSupport", y="Churn Rate",
            color="TechSupport", text="Churn Rate",
            color_discrete_sequence=[BLUE, TEAL, AMBER],
            title="Churn Rate by Tech Support",
        )
        fig.update_traces(texttemplate="%{text:.1f}%", textposition="outside")
        fig.update_layout(showlegend=False, xaxis_title="Technical support",
                          yaxis_title="Customers churned (%)")
        st.plotly_chart(polish_chart(fig, 285, False), width="stretch")

    st.divider()
    st.subheader("What the Analysis Shows")
    contract_leader = contract_churn.sort_values("Churn Rate", ascending=False).iloc[0]
    tenure_leader = tenure_churn.sort_values("Churn Rate", ascending=False).iloc[0]
    payment_leader = payment_churn.sort_values("Churn Rate", ascending=False).iloc[0]
    service_findings = st.columns(3)
    finding_items = [
        (
            "Contract pattern",
            f"{contract_leader['Contract']} customers have the highest observed churn rate "
            f"({contract_leader['Churn Rate']:.1f}%) in the selected data."
        ),
        (
            "Tenure pattern",
            f"The {tenure_leader['Tenure Group']} tenure group has the highest observed "
            f"churn rate ({tenure_leader['Churn Rate']:.1f}%)."
        ),
        (
            "Payment pattern",
            f"{payment_leader['PaymentMethod']} customers have the highest observed "
            f"churn rate ({payment_leader['Churn Rate']:.1f}%)."
        ),
    ]
    for col, (title, detail) in zip(service_findings, finding_items):
        with col:
            st.markdown(
                f'<div class="insight-card"><strong>{title}</strong><p>{detail}</p></div>',
                unsafe_allow_html=True,
            )

    st.caption("All rates are calculated from the currently selected filters. Associations do not establish causation.")


# ============================================================
# 3. RISK SEGMENTATION
# ============================================================

elif page == "Risk Segmentation":
    heading(
        "Customer Risk Segmentation",
        "Understand the size, behavior, and observed churn outcomes of each predicted risk group.",
    )
    low_count = int((customers["Risk_Segment"] == "Low Risk").sum())
    medium_count = int((customers["Risk_Segment"] == "Medium Risk").sum())
    high_count = int((customers["Risk_Segment"] == "High Risk").sum())
    metric_row([
        ("Low-Risk Customers", f"{low_count:,}"),
        ("Medium-Risk Customers", f"{medium_count:,}"),
        ("High-Risk Customers", f"{high_count:,}"),
    ])

    st.divider()
    left, right = st.columns(2)
    risk_counts = (
        customers["Risk_Segment"].value_counts()
        .reindex(["Low Risk", "Medium Risk", "High Risk"]).fillna(0)
        .rename_axis("Risk Segment").reset_index(name="Customers")
    )
    with left:
        fig = px.pie(
            risk_counts, names="Risk Segment", values="Customers",
            hole=.55, color="Risk Segment", color_discrete_map=RISK_COLORS,
            title="Risk Segment Composition",
        )
        fig.update_traces(textposition="inside", textinfo="percent",
                          marker=dict(line=dict(color="white", width=2)))
        st.plotly_chart(polish_chart(fig, 300), width="stretch")

    with right:
        segment_col = "Risk_Segment" if "Risk_Segment" in risk_analysis.columns else "Risk Segment"
        churn_col = "Actual_Churn_Rate" if "Actual_Churn_Rate" in risk_analysis.columns else "Actual Churn Rate"
        fig = px.bar(
            risk_analysis, x=segment_col, y=churn_col, color=segment_col,
            color_discrete_map=RISK_COLORS, text=churn_col,
            title="Actual Churn Rate by Risk Segment",
        )
        fig.update_traces(texttemplate="%{text:.1f}%", textposition="outside", cliponaxis=False)
        fig.update_layout(showlegend=False, yaxis_title="Actual churn rate (%)")
        st.plotly_chart(polish_chart(fig, 300, False), width="stretch")

    st.divider()
    with st.expander("View consolidated risk profile"):
        st.dataframe(risk_profile, width="stretch", hide_index=True)

    st.subheader("Explore a Customer Risk Group")
    selected_risk = st.selectbox("Select risk segment", ["Low Risk", "Medium Risk", "High Risk"])
    selected_customers = customers[customers["Risk_Segment"] == selected_risk]
    metric_row([
        ("Customers", f"{len(selected_customers):,}"),
        ("Average Tenure", f"{selected_customers['tenure'].mean():.2f} months"),
        ("Average Monthly Charges", f"${selected_customers['MonthlyCharges'].mean():.2f}"),
    ])

    with st.expander("View customer-level records (first 100)"):
        display_cols = [
            "Risk_Segment", "Churn_Risk_Score", "Actual_Churn",
            "tenure", "MonthlyCharges", "Contract", "PaymentMethod",
        ]
        st.dataframe(selected_customers[display_cols].head(100),
                     width="stretch", hide_index=True)

    st.caption(
        "Risk thresholds: Low < 0.30, Medium 0.30 to below 0.60, "
        "High 0.60 or above. These are provisional business rules."
    )


# ============================================================
# 4. REVENUE AND RETENTION
# ============================================================

elif page == "Revenue and Retention":
    heading(
        "Revenue Exposure and Retention",
        "Review probability-weighted revenue exposure and recommended actions by customer risk group.",
    )
    total_monthly_revenue = revenue["Monthly_Revenue"].sum()
    total_expected_exposure = revenue["Expected_Revenue_Exposure"].sum()
    high_exposure = revenue.loc[
        revenue["Risk_Segment"] == "High Risk", "Expected_Revenue_Exposure"
    ].sum()

    metric_row([
        ("Total Monthly Revenue", f"${total_monthly_revenue:,.2f}"),
        ("Estimated Revenue Exposure", f"${total_expected_exposure:,.2f}"),
        ("High-Risk Exposure", f"${high_exposure:,.2f}"),
    ])

    st.divider()
    st.subheader("Revenue Exposure by Risk Segment")
    fig = px.bar(
        revenue, x="Risk_Segment", y="Expected_Revenue_Exposure",
        color="Risk_Segment", color_discrete_map=RISK_COLORS,
        text="Expected_Revenue_Exposure",
        title="Probability-Weighted Monthly Revenue Exposure",
    )
    fig.update_traces(texttemplate="$%{text:,.0f}", textposition="outside", cliponaxis=False)
    fig.update_layout(showlegend=False, yaxis_title="Estimated monthly exposure ($)")
    st.plotly_chart(polish_chart(fig, 330, False), width="stretch")

    with st.expander("View revenue analysis table"):
        st.dataframe(revenue, width="stretch", hide_index=True)

    st.divider()
    st.subheader("Customer Retention Recommendations")
    recommendation_columns = st.columns(max(1, min(3, len(retention))))
    for i, (_, row) in enumerate(retention.iterrows()):
        color = RISK_COLORS.get(str(row["Risk_Segment"]), BLUE)
        with recommendation_columns[i % len(recommendation_columns)]:
            st.markdown(
                f"""
                <div class="insight-card" style="border-left-color:{color};">
                    <strong>{row['Risk_Segment']}</strong>
                    <p><b>Customer profile:</b> {row['Customer_Characteristics']}</p>
                    <p><b>Recommended action:</b> {row['Recommended_Actions']}</p>
                    <p><b>Priority:</b> {row['Business_Priority']}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.divider()
    st.subheader("Download Project Analysis")
    download_data = {
        "Customer Risk Segments": customers,
        "Risk Segment Analysis": risk_analysis,
        "Revenue Exposure": revenue,
        "Retention Recommendations": retention,
        "Key Business Insights": insights,
    }
    selected_download = st.selectbox("Select a dataset to download", list(download_data.keys()))
    csv_data = download_data[selected_download].to_csv(index=False).encode("utf-8")
    st.download_button(
        "Download CSV",
        data=csv_data,
        file_name=selected_download.lower().replace(" ", "_") + ".csv",
        mime="text/csv",
        width="content",
    )
    st.caption(
        "Revenue exposure is a probability-weighted estimate, not a guaranteed "
        "forecast of future revenue loss. Model probabilities have not been calibrated."
    )


# ------------------------- Footer -------------------------

st.divider()
st.markdown(
    """
    <div style="text-align:center;color:#64748B;padding:8px 0 2px 0;font-size:.8rem;">
        Telecom Customer Churn Analysis | Academic Data Analytics Microproject
    </div>
    """,
    unsafe_allow_html=True,
)
