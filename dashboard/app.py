"""
Procurement Intelligence Dashboard
Professional Supplier Evaluation and Order Fulfillment Delay Risk Analysis
"""

import os
import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

# ============================================================================
# PAGE CONFIGURATION
# ============================================================================
st.set_page_config(
    page_title="Procurement Intelligence Dashboard",
    page_icon="📦",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ============================================================================
# UTILITY FUNCTIONS
# ============================================================================


def load_cleaned_data():
    """Load cleaned procurement dataset from CSV."""
    path = "data/processed/cleaned_procurement_data.csv"
    if not os.path.exists(path):
        st.error("❌ Cleaned dataset not found. Please run main.py first.")
        st.stop()
    return pd.read_csv(path)


def find_column(df, keywords):
    """Find column in dataframe by keyword matching (case-insensitive)."""
    for col in df.columns:
        for key in keywords:
            if key.lower() in col.lower():
                return col
    return None


def safe_numeric_calc(series, operation="mean"):
    """Safely calculate numeric operations on series, handling missing data."""
    if series.empty or not pd.api.types.is_numeric_dtype(series):
        return None
    try:
        if operation == "mean":
            return series.mean()
        elif operation == "median":
            return series.median()
        elif operation == "sum":
            return series.sum()
    except:
        return None


def format_metric_value(value, decimals=2, suffix=""):
    """Format metric value for display."""
    if value is None:
        return "N/A"
    if isinstance(value, (int, float)):
        if suffix == "%":
            return f"{value:.1f}%"
        else:
            return f"{value:.{decimals}f}{suffix}"
    return str(value)


# ============================================================================
# LOAD DATA
# ============================================================================
df = load_cleaned_data()

# ============================================================================
# CUSTOM CSS & STYLING
# ============================================================================
st.markdown(
    """
<style>
    .metric-card {
        background-color: #f0f2f6;
        border-radius: 8px;
        padding: 15px;
        border-left: 4px solid #0066cc;
    }
    .section-header {
        font-size: 24px;
        font-weight: 600;
        margin-top: 20px;
        margin-bottom: 10px;
        color: #1f1f1f;
    }
</style>
""",
    unsafe_allow_html=True,
)

# ============================================================================
# HEADER & INTRODUCTION
# ============================================================================
col_logo, col_title = st.columns([1, 5])
with col_logo:
    st.markdown("# 📦")
with col_title:
    st.markdown("# Procurement Intelligence Dashboard")

st.markdown("### Supplier Evaluation and Order Fulfillment Delay Risk Prediction")

st.info("""
    **Dashboard Purpose:** This decision-support tool analyzes supply chain metrics to help procurement 
    and logistics teams optimize supplier selection, manage fulfillment risk, and improve order-to-delivery performance.
    
    **Key Capabilities:**
    - Monitor supplier reliability and order fulfillment risk
    - Analyze factors affecting order delays (processing time, shipping distance, inventory levels)
    - Leverage machine learning predictions for proactive risk management
    - Access data-driven recommendations for supply chain optimization
    """)

st.divider()

# ============================================================================
# SIDEBAR FILTERS
# ============================================================================
st.sidebar.markdown("## 🔍 Dashboard Filters")
st.sidebar.markdown("Customize your view by selecting specific segments for analysis")

filtered_df = df.copy()

# Filter by Supplier Reliability Level
if "supplier_reliability_level" in df.columns:
    selected_reliability = st.sidebar.multiselect(
        "🏭 Supplier Reliability Level",
        options=sorted(df["supplier_reliability_level"].unique()),
        default=sorted(df["supplier_reliability_level"].unique()),
        help="Select suppliers by reliability classification",
    )
    filtered_df = filtered_df[
        filtered_df["supplier_reliability_level"].isin(selected_reliability)
    ]

# Filter by Order Risk Level
if "order_risk_level" in df.columns:
    selected_risk = st.sidebar.multiselect(
        "⚠️ Order Risk Level",
        options=sorted(df["order_risk_level"].unique()),
        default=sorted(df["order_risk_level"].unique()),
        help="Segment orders by risk classification",
    )
    filtered_df = filtered_df[filtered_df["order_risk_level"].isin(selected_risk)]

# Filter by Delay Risk
delay_filter = st.sidebar.selectbox(
    "📅 Delay Risk Status",
    options=["All", "Delayed", "On-Time"],
    help="View all orders or filter by delivery status",
)

if delay_filter == "Delayed":
    filtered_df = filtered_df[filtered_df["delay_risk"] == 1]
elif delay_filter == "On-Time":
    filtered_df = filtered_df[filtered_df["delay_risk"] == 0]

# Filter by Urgency Level (if exists)
urgency_col = find_column(df, ["urgency", "priority"])
if urgency_col:
    selected_urgency = st.sidebar.multiselect(
        "🚀 Order Urgency / Priority",
        options=sorted(df[urgency_col].unique()),
        default=sorted(df[urgency_col].unique()),
        help="Select orders by urgency level",
    )
    filtered_df = filtered_df[filtered_df[urgency_col].isin(selected_urgency)]

st.sidebar.divider()
st.sidebar.markdown(f"**Orders in View:** {len(filtered_df):,} of {len(df):,}")

# ============================================================================
# DETECT AVAILABLE COLUMNS FOR ANALYSIS
# ============================================================================
supplier_reliability_col = find_column(
    df, ["supplier_reliability_score", "supplier_reliability", "reliability"]
)
processing_time_col = find_column(df, ["processing_time", "process_time"])
shipping_distance_col = find_column(df, ["shipping_distance", "distance"])
inventory_col = find_column(df, ["inventory", "stock", "warehouse_inventory"])

# ============================================================================
# EXECUTIVE OVERVIEW - KPI CARDS
# ============================================================================
st.markdown("## 📊 Executive Overview")

# Row 1: Primary KPIs
col1, col2, col3, col4 = st.columns(4, gap="medium")

with col1:
    total_orders = len(filtered_df)
    st.metric(
        "📦 Total Orders", f"{total_orders:,}", help="Total orders in current view"
    )

with col2:
    if total_orders > 0:
        delay_risk_pct = (filtered_df["delay_risk"].sum() / total_orders) * 100
    else:
        delay_risk_pct = 0
    st.metric(
        "⚠️ Delay Risk %",
        f"{delay_risk_pct:.1f}%",
        help="Percentage of orders with delivery delays",
    )

with col3:
    on_time_pct = 100 - delay_risk_pct
    st.metric(
        "✅ On-Time %",
        f"{on_time_pct:.1f}%",
        help="Percentage of orders delivered on time",
    )

with col4:
    if supplier_reliability_col:
        avg_reliability = safe_numeric_calc(
            filtered_df[supplier_reliability_col], "mean"
        )
        avg_reliability_display = format_metric_value(avg_reliability, decimals=2)
    else:
        avg_reliability_display = "N/A"
    st.metric(
        "⭐ Avg Supplier Reliability",
        avg_reliability_display,
        help="Average supplier reliability score (0-1 scale)",
    )

# Row 2: Secondary KPIs
col5, col6, col7 = st.columns(3, gap="medium")

with col5:
    if processing_time_col:
        avg_processing = safe_numeric_calc(filtered_df[processing_time_col], "mean")
        avg_processing_display = format_metric_value(
            avg_processing, decimals=1, suffix=" hrs"
        )
    else:
        avg_processing_display = "N/A"
    st.metric(
        "⏱️ Avg Processing Time",
        avg_processing_display,
        help="Average time to process orders (hours)",
    )

with col6:
    if shipping_distance_col:
        avg_distance = safe_numeric_calc(filtered_df[shipping_distance_col], "mean")
        avg_distance_display = format_metric_value(
            avg_distance, decimals=0, suffix=" km"
        )
    else:
        avg_distance_display = "N/A"
    st.metric(
        "🌍 Avg Shipping Distance",
        avg_distance_display,
        help="Average shipping distance (kilometers)",
    )

with col7:
    if inventory_col:
        avg_inventory = safe_numeric_calc(filtered_df[inventory_col], "mean")
        avg_inventory_display = format_metric_value(
            avg_inventory, decimals=0, suffix=" units"
        )
    else:
        avg_inventory_display = "N/A"
    st.metric(
        "📦 Avg Inventory Level",
        avg_inventory_display,
        help="Average warehouse inventory / stock level",
    )

st.divider()

st.divider()

# ============================================================================
# MAIN DASHBOARD TABS
# ============================================================================

tab1, tab2, tab3, tab4, tab5 = st.tabs(
    [
        "📊 Executive Overview",
        "🏢 Supplier Evaluation",
        "⚠️ Order Risk Analysis",
        "🤖 Machine Learning",
        "💡 Recommendations",
    ]
)

# ============================================================================
# TAB 1: EXECUTIVE OVERVIEW
# ============================================================================
with tab1:
    st.markdown("## Executive Overview")
    st.markdown(
        "Comprehensive view of order fulfillment performance and key delivery metrics"
    )

    # Delay Risk Distribution
    st.markdown("### 📈 Order Delay Risk Distribution")

    delay_counts = filtered_df["delay_risk"].value_counts().reset_index()
    delay_counts.columns = ["Delay Risk", "Count"]
    delay_counts["Delay Risk"] = delay_counts["Delay Risk"].map(
        {0: "✅ On-Time", 1: "⚠️ Delayed"}
    )
    delay_counts = delay_counts.sort_values("Count", ascending=False)

    fig = px.bar(
        delay_counts,
        x="Delay Risk",
        y="Count",
        title="Order Delivery Status",
        color="Delay Risk",
        color_discrete_map={"✅ On-Time": "#2ecc71", "⚠️ Delayed": "#e74c3c"},
        labels={"Count": "Number of Orders"},
    )
    fig.update_layout(showlegend=False, hovermode="x unified")
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("""
    **📌 Business Interpretation:**
    - The distribution shows how many orders are delivered on time vs. delayed
    - A higher on-time percentage indicates better supply chain efficiency
    - Use this metric to track overall fulfillment performance improvements over time
    """)

    # Delay Risk by Urgency
    if urgency_col:
        st.markdown("### 🚀 Delay Risk by Order Urgency")

        urgency_analysis = (
            filtered_df.groupby(urgency_col)
            .agg(total=("delay_risk", "count"), delayed=("delay_risk", "sum"))
            .reset_index()
        )
        urgency_analysis["delay_risk_pct"] = (
            urgency_analysis["delayed"] / urgency_analysis["total"] * 100
        )
        urgency_analysis = urgency_analysis.sort_values(
            "delay_risk_pct", ascending=False
        )

        fig = px.bar(
            urgency_analysis,
            x=urgency_col,
            y="delay_risk_pct",
            title="Delay Risk % by Order Priority",
            labels={"delay_risk_pct": "Delay Risk %", urgency_col: "Order Priority"},
            color="delay_risk_pct",
            color_continuous_scale="RdYlGn_r",
        )
        fig.update_layout(hovermode="x unified")
        st.plotly_chart(fig, use_container_width=True)

        st.markdown("""
        **📌 Business Interpretation:**
        - High-urgency orders may face higher delay risk due to time constraints
        - Use this analysis to allocate resources strategically for urgent orders
        - Consider risk mitigation strategies for order types with consistently high delays
        """)

    # Risk Level Distribution
    if "order_risk_level" in filtered_df.columns:
        st.markdown("### 🎯 Order Risk Level Distribution")

        risk_dist = filtered_df["order_risk_level"].value_counts().reset_index()
        risk_dist.columns = ["Risk Level", "Count"]

        risk_colors = {
            "Low Risk": "#2ecc71",
            "Medium Risk": "#f39c12",
            "High Risk": "#e74c3c",
        }

        fig = px.pie(
            risk_dist,
            names="Risk Level",
            values="Count",
            title="Order Risk Classification",
            color="Risk Level",
            color_discrete_map={
                k: v
                for k, v in risk_colors.items()
                if k in risk_dist["Risk Level"].values
            },
        )
        st.plotly_chart(fig, use_container_width=True)

        st.markdown("""
        **📌 Business Interpretation:**
        - Orders are classified as Low, Medium, or High Risk based on multiple factors
        - High-risk orders require proactive monitoring and contingency planning
        - Focus on converting high-risk orders to low-risk through process improvements
        """)

# ============================================================================
# TAB 2: SUPPLIER EVALUATION
# ============================================================================
with tab2:
    st.markdown("## Supplier Evaluation")
    st.markdown("Analyze supplier performance and reliability metrics")

    if "supplier_reliability_level" in filtered_df.columns:
        # Supplier Reliability Analysis
        st.markdown("### 🏭 Supplier Performance by Reliability Level")

        supplier_analysis = (
            filtered_df.groupby("supplier_reliability_level")
            .agg(
                total_orders=("delay_risk", "count"),
                delayed_orders=("delay_risk", "sum"),
                avg_processing_time=(
                    (processing_time_col, "mean")
                    if processing_time_col
                    else ("delay_risk", "count")
                ),
            )
            .reset_index()
        )
        supplier_analysis["delay_risk_pct"] = (
            supplier_analysis["delayed_orders"]
            / supplier_analysis["total_orders"]
            * 100
        )
        supplier_analysis = supplier_analysis.sort_values(
            "total_orders", ascending=False
        )

        # Display supplier table
        col_table, col_chart = st.columns([1, 1])

        with col_table:
            st.markdown("#### Supplier Summary Table")
            display_table = supplier_analysis[
                [
                    "supplier_reliability_level",
                    "total_orders",
                    "delayed_orders",
                    "delay_risk_pct",
                ]
            ].copy()
            display_table.columns = [
                "Reliability Level",
                "Total Orders",
                "Delayed Orders",
                "Delay Risk %",
            ]
            display_table["Delay Risk %"] = display_table["Delay Risk %"].apply(
                lambda x: f"{x:.1f}%"
            )
            st.dataframe(display_table, use_container_width=True, hide_index=True)

        with col_chart:
            st.markdown("#### Delay Risk by Supplier Reliability")
            fig = px.bar(
                supplier_analysis,
                x="supplier_reliability_level",
                y="delay_risk_pct",
                title="Delay Risk % by Supplier Reliability",
                labels={
                    "supplier_reliability_level": "Supplier Reliability",
                    "delay_risk_pct": "Delay Risk %",
                },
                color="delay_risk_pct",
                color_continuous_scale="RdYlGn_r",
            )
            st.plotly_chart(fig, use_container_width=True)

        st.markdown("""
        **📌 Business Interpretation:**
        - Low-reliability suppliers correlate with higher delay risk
        - Prioritize monitoring low-reliability suppliers to mitigate fulfillment risk
        - Consider supplier diversification or performance improvement plans for chronically late suppliers
        - High-reliability suppliers should be leveraged for critical or urgent orders
        """)

    # Supplier Reliability Score Distribution
    if supplier_reliability_col:
        st.markdown("### ⭐ Supplier Reliability Score Distribution")

        fig = px.histogram(
            filtered_df,
            x=supplier_reliability_col,
            nbins=20,
            title="Distribution of Supplier Reliability Scores",
            labels={supplier_reliability_col: "Supplier Reliability Score (0-1)"},
            color_discrete_sequence=["#3498db"],
        )
        fig.update_layout(hovermode="x unified")
        st.plotly_chart(fig, use_container_width=True)

        st.markdown("""
        **📌 Business Interpretation:**
        - Shows the spread of supplier reliability across your supplier base
        - A bimodal or clustered distribution may indicate natural supplier tiers
        - Use this to identify improvement opportunities or supplier segmentation strategies
        """)

# ============================================================================
# TAB 3: ORDER RISK ANALYSIS
# ============================================================================
with tab3:
    st.markdown("## Order Risk Analysis")
    st.markdown("Deep dive into factors affecting order fulfillment delay")

    # Processing Time Impact
    if processing_time_col:
        st.markdown("### ⏱️ Processing Time Impact on Delay Risk")

        fig = px.box(
            filtered_df,
            x="delay_risk",
            y=processing_time_col,
            title="Processing Time Distribution by Delay Status",
            labels={
                "delay_risk": "Delivery Status",
                processing_time_col: "Processing Time (hours)",
            },
            color="delay_risk",
            color_discrete_map={0: "#2ecc71", 1: "#e74c3c"},
            category_orders={"delay_risk": [0, 1]},
        )
        fig.for_each_trace(
            lambda t: t.update(name="On-Time" if t.name == "0" else "Delayed")
        )
        st.plotly_chart(fig, use_container_width=True)

        st.markdown("""
        **📌 Business Interpretation:**
        - Orders with longer processing times tend to have higher delay risk
        - Processing bottlenecks directly impact delivery performance
        - Opportunities: Streamline workflows, add capacity, or implement just-in-time processing
        """)

    # Shipping Distance Impact
    if shipping_distance_col:
        st.markdown("### 🌍 Shipping Distance Impact on Delay Risk")

        fig = px.box(
            filtered_df,
            x="delay_risk",
            y=shipping_distance_col,
            title="Shipping Distance Distribution by Delay Status",
            labels={
                "delay_risk": "Delivery Status",
                shipping_distance_col: "Shipping Distance (km)",
            },
            color="delay_risk",
            color_discrete_map={0: "#2ecc71", 1: "#e74c3c"},
            category_orders={"delay_risk": [0, 1]},
        )
        fig.for_each_trace(
            lambda t: t.update(name="On-Time" if t.name == "0" else "Delayed")
        )
        st.plotly_chart(fig, use_container_width=True)

        st.markdown("""
        **📌 Business Interpretation:**
        - Long-distance shipments may face higher delay risk due to transit time and logistics complexity
        - Geographic factors: Consider regional carrier performance, distance tiers, and routing optimization
        - Opportunities: Establish regional distribution centers, use multiple carriers, or negotiate SLAs by distance
        """)

    # Inventory Impact
    if inventory_col:
        st.markdown("### 📦 Inventory Level Impact on Delay Risk")

        fig = px.box(
            filtered_df,
            x="delay_risk",
            y=inventory_col,
            title="Warehouse Inventory Distribution by Delay Status",
            labels={
                "delay_risk": "Delivery Status",
                inventory_col: "Warehouse Inventory Level (units)",
            },
            color="delay_risk",
            color_discrete_map={0: "#2ecc71", 1: "#e74c3c"},
            category_orders={"delay_risk": [0, 1]},
        )
        fig.for_each_trace(
            lambda t: t.update(name="On-Time" if t.name == "0" else "Delayed")
        )
        st.plotly_chart(fig, use_container_width=True)

        st.markdown("""
        **📌 Business Interpretation:**
        - Low inventory levels often correlate with order fulfillment delays
        - Stock-outs or low inventory increase time to source and fulfill orders
        - Opportunities: Improve demand forecasting, increase safety stock, or implement vendor-managed inventory (VMI)
        """)

    # Risk Level Overview
    if "order_risk_level" in filtered_df.columns:
        st.markdown("### 🎯 Risk Factor Analysis")

        risk_summary = (
            filtered_df.groupby("order_risk_level")
            .agg(
                total=("delay_risk", "count"),
                delayed=("delay_risk", "sum"),
            )
            .reset_index()
        )
        risk_summary["delay_rate"] = (
            risk_summary["delayed"] / risk_summary["total"] * 100
        )

        col_a, col_b = st.columns(2)
        with col_a:
            st.markdown("#### Orders by Risk Level")
            st.dataframe(
                risk_summary.rename(
                    columns={
                        "order_risk_level": "Risk Level",
                        "total": "Count",
                        "delayed": "Delayed",
                        "delay_rate": "Delay Rate %",
                    }
                ).drop(columns=[]),
                use_container_width=True,
                hide_index=True,
            )

        with col_b:
            fig = px.pie(
                risk_summary,
                names="order_risk_level",
                values="total",
                title="Order Distribution by Risk Level",
                color="order_risk_level",
                color_discrete_map={
                    "Low Risk": "#2ecc71",
                    "Medium Risk": "#f39c12",
                    "High Risk": "#e74c3c",
                },
            )
            st.plotly_chart(fig, use_container_width=True)

# ============================================================================
# TAB 4: MACHINE LEARNING
# ============================================================================
with tab4:
    st.markdown("## Machine Learning Models")
    st.markdown("Predictive analytics for delay risk classification")

    st.markdown("### 🤖 Model Performance Comparison")

    model_comparison_path = "outputs/tables/model_comparison.csv"
    classification_report_path = "outputs/tables/classification_report.csv"
    confusion_matrix_path = "outputs/tables/confusion_matrix.csv"

    # Model Comparison
    if os.path.exists(model_comparison_path):
        model_comparison = pd.read_csv(model_comparison_path)

        fig = go.Figure(
            data=[
                go.Bar(
                    name="Accuracy",
                    x=model_comparison["Model"],
                    y=model_comparison["Accuracy"],
                ),
                go.Bar(
                    name="Precision",
                    x=model_comparison["Model"],
                    y=model_comparison["Precision"],
                ),
                go.Bar(
                    name="Recall",
                    x=model_comparison["Model"],
                    y=model_comparison["Recall"],
                ),
                go.Bar(
                    name="F1-score",
                    x=model_comparison["Model"],
                    y=model_comparison["F1-score"],
                ),
            ]
        )
        fig.update_layout(
            title="Model Performance Metrics Comparison",
            xaxis_title="Model",
            yaxis_title="Score",
            barmode="group",
            hovermode="x unified",
        )
        st.plotly_chart(fig, use_container_width=True)

        st.markdown("#### Model Comparison Table")
        st.dataframe(model_comparison, use_container_width=True, hide_index=True)

    st.divider()
    st.markdown("### 📊 Classification Report")

    # Classification Report
    if os.path.exists(classification_report_path):
        classification_report = pd.read_csv(classification_report_path)
        st.dataframe(classification_report, use_container_width=True)

    st.divider()
    st.markdown("### 🎯 Machine Learning Metrics Explained")

    col_m1, col_m2 = st.columns(2)

    with col_m1:
        st.markdown("""
        **Accuracy**
        - Percentage of correct predictions overall
        - Best for: Balanced datasets with equal importance on all classes
        
        **Precision**
        - Of predicted delays, how many were correct?
        - Best for: Minimizing false alarms and avoiding over-flagging orders
        """)

    with col_m2:
        st.markdown("""
        **Recall** ⭐ (MOST IMPORTANT FOR DELAYS)
        - Of actual delays, how many did we catch?
        - Best for: Not missing any delays (missing delays = unhappy customers)
        
        **F1-Score**
        - Harmonic mean of precision and recall
        - Best for: Balancing precision and recall trade-offs
        """)

    st.warning("""
        **Why Recall Matters for Delay Prediction:**
        
        In procurement and logistics, missing a delayed order is costlier than a false alarm:
        - ❌ Missing delays → Unhappy customers, damaged reputation, operational disruptions
        - ⚠️ False alarms → Proactive planning, extra inventory, minor inefficiency
        
        A recall of 1.0 (100%) means **zero missed delays** — critical for customer satisfaction.
        """)

    st.success("""
        **Model Usage Recommendation:**
        
        ✅ Use ML predictions as a **decision support tool**, not a replacement for human judgment
        
        ✅ **Tier 1:** Combine model prediction + business rules (e.g., low inventory + high distance)
        
        ✅ **Tier 2:** Alert procurement team for high-risk orders
        
        ✅ **Tier 3:** Trigger automatic mitigation (expedited shipping, supplier backup)
        """)

# ============================================================================
# TAB 5: BUSINESS RECOMMENDATIONS
# ============================================================================
with tab5:
    st.markdown("## 💡 Strategic Recommendations")
    st.markdown("Data-driven actions to optimize supply chain performance")

    st.markdown("### 1️⃣ Supplier Management & Selection")

    col_s1, col_s2 = st.columns([1, 1])
    with col_s1:
        st.info("""
        **Monitor Low-Reliability Suppliers:**
        - Implement weekly performance reviews for suppliers with reliability < 0.75
        - Use ML predictions to flag high-risk orders from these suppliers
        - Create supplier scorecards tracking on-time delivery %
        """)
    with col_s2:
        st.success("""
        **Leverage High-Reliability Partners:**
        - Route critical/urgent orders to high-reliability suppliers
        - Negotiate priority slots or reserved capacity
        - Offer volume discounts to strengthen partnerships
        """)

    st.markdown("### 2️⃣ Inventory Planning & Optimization")

    col_inv1, col_inv2 = st.columns([1, 1])
    with col_inv1:
        st.info("""
        **Increase Stock Availability:**
        - Raise safety stock levels for high-demand items
        - Pre-position inventory near key customers
        - Implement just-in-case (JIC) for critical SKUs
        """)
    with col_inv2:
        st.success("""
        **Forecast Improvements:**
        - Use advanced demand forecasting (AI/ML) to reduce stock-outs
        - Implement vendor-managed inventory (VMI) with key suppliers
        - Create inventory tiers based on order urgency
        """)

    st.markdown("### 3️⃣ Processing Time Reduction")

    col_proc1, col_proc2 = st.columns([1, 1])
    with col_proc1:
        st.info("""
        **Identify Processing Bottlenecks:**
        - Analyze orders where processing_time > 50th percentile
        - Bottleneck analysis by order type or product category
        - Track processing time trends over time
        """)
    with col_proc2:
        st.success("""
        **Streamline Operations:**
        - Automate order fulfillment workflows (picking, packing, labeling)
        - Implement parallel processing for independent steps
        - Invest in warehouse automation for high-volume items
        """)

    st.markdown("### 4️⃣ Logistics & Shipping Optimization")

    col_log1, col_log2 = st.columns([1, 1])
    with col_log1:
        st.info("""
        **Address Long-Distance Delays:**
        - Analyze carrier performance by shipping distance
        - Establish regional distribution centers
        - Use multiple carriers for competitive routing
        """)
    with col_log2:
        st.success("""
        **Implement Smart Routing:**
        - SLA-based carrier selection by distance band
        - Consolidate shipments to reduce per-unit cost
        - Use predictive transit times for better ETA accuracy
        """)

    st.markdown("### 5️⃣ Urgent Order Prioritization")

    st.warning("""
    **High-Priority Order Handling:**
    - Flag high-urgency orders in the system immediately
    - Route through fastest suppliers/carriers
    - Allocate dedicated inventory reserves for urgent orders
    - Consider premium shipping for business-critical deliveries
    """)

    st.markdown("### 6️⃣ Machine Learning-Driven Decision Support")

    st.success("""
    **Operationalize Predictions:**
    - ✅ Export daily ML predictions for operational use
    - ✅ Create alerts for orders predicted as high-delay risk
    - ✅ Use predictions to trigger automated contingencies:
      - Low inventory + High distance = Expedite suppliers notification
      - Low reliability + High urgency = Activate backup supplier
      - High processing time + High urgency = Manual fast-track review
    - ✅ Monitor model performance monthly; retrain as needed
    """)

# ============================================================================
# FOOTER
# ============================================================================
st.divider()

footer_col1, footer_col2, footer_col3 = st.columns([1, 1, 1])

with footer_col1:
    st.caption(
        f"📊 Data Points: {len(df):,} total orders | {len(filtered_df):,} in current view"
    )

with footer_col2:
    st.caption("Last Updated: 2024 | Refresh page for latest data")

with footer_col3:
    st.caption("📦 Procurement Intelligence Dashboard v1.0")
