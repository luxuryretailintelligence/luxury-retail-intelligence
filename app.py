
import streamlit as st
import pandas as pd
import plotly.express as px

# Luxury Chart Theme

px.defaults.template = "plotly_white"
px.defaults.color_discrete_sequence = [
    "#A88950",
    "#252525",
    "#C9B99A",
    "#77716A",
    "#DED5C6"
]

st.set_page_config(
    page_title="Luxury Retail Intelligence",
    page_icon="💎",
    layout="wide"
)

    st.markdown("""
    <div class="hero">

        <div class="brand">
            ◉ LUXURY RETAIL INTELLIGENCE
        </div>

        <div class="eyebrow">
            AI-POWERED LUXURY FASHION ANALYTICS
        </div>

        <h1>
            Your Data.<br>
            Your Customers.<br>
            Your Intelligence.
        </h1>

        <div class="gold-line"></div>

        <p>
            Transform luxury retail data into intelligent
            business decisions. Understand your customers,
            discover opportunities and grow your business.
        </p>

    </div>
    """, unsafe_allow_html=True)

</style>
""", unsafe_allow_html=True)

# ==============================
# LUXURY LANDING PAGE
# ==============================

if "entered_dashboard" not in st.session_state:
    st.session_state.entered_dashboard = False

if not st.session_state.entered_dashboard:

    st.markdown("""
    <style>

    .stApp {
        background-color: #111111;
    }

    [data-testid="stHeader"] {
        background: transparent;
    }

    [data-testid="stSidebar"] {
        display: none;
    }

    .hero {
        background:
            radial-gradient(
                ellipse at 80% 90%,
                #66502b 0%,
                transparent 40%
            ),
            linear-gradient(
                135deg,
                #111111,
                #24221e 60%,
                #111111
            );

        padding: 65px 55px;
        border: 1px solid #66502b;
        border-radius: 18px;
        min-height: 480px;
        display: flex;
        flex-direction: column;
        justify-content: center;
        margin-top: 35px;
    }

    .brand {
        color: #C9B99A;
        font-family: Georgia, serif;
        font-size: 17px;
        letter-spacing: 3px;
        margin-bottom: 65px;
    }

    .eyebrow {
        color: #C9B99A;
        font-size: 11px;
        letter-spacing: 3px;
        margin-bottom: 20px;
    }

    .hero h1 {
        color: #F7F4EE;
        font-family: Georgia, serif;
        font-size: 52px;
        line-height: 1.2;
        max-width: 750px;
        font-weight: 400;
    }

    .hero p {
        color: #C9C1B3;
        font-size: 16px;
        max-width: 580px;
        line-height: 1.8;
    }

    .gold-line {
        width: 75px;
        height: 2px;
        background: #A88950;
        margin: 20px 0;
    }

    </style>

    <div class="hero">

        <div class="brand">
            ◉ LUXURY RETAIL INTELLIGENCE
        </div>

        <div class="eyebrow">
            AI-POWERED LUXURY FASHION ANALYTICS
        </div>

        <h1>
            Your Data.<br>
            Your Customers.<br>
            Your Intelligence.
        </h1>

        <div class="gold-line"></div>

        <p>
            Transform luxury retail data into intelligent
            business decisions. Understand your customers,
            discover opportunities and grow your business.
        </p>

    </div>

    """, unsafe_allow_html=True)

    st.write("")

    col1, col2, col3 = st.columns([1, 1.4, 1])

    with col2:

        if st.button(
            "ENTER DASHBOARD  →",
            use_container_width=True
        ):

            st.session_state.entered_dashboard = True
            st.rerun()

    st.stop()

# END LANDING PAGE


# END LANDING PAGE

st.title("💎 Luxury Retail Intelligence")
st.subheader("AI-Powered Analytics for Luxury Fashion Retail")


st.sidebar.title("💎 LUXURY RETAIL")
if st.sidebar.button("← HOME", use_container_width=True):
    st.session_state.entered_dashboard = False
    st.rerun()
page = st.sidebar.radio(
    "EXPLORE",
    [
        "Dashboard",
        "Sales Analysis",
        "Customer Intelligence",
        "RFM Customer Segmentation",
        "Customer Retention & Loyalty"
    ]
)

st.sidebar.markdown("---")
st.sidebar.subheader("Upload Your Sales Data")

uploaded_file = st.sidebar.file_uploader(
    "Upload Excel or CSV",
    type=["csv", "xlsx"]
)

df = None

if uploaded_file is not None:
    try:
        if uploaded_file.name.endswith(".csv"):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)

        st.sidebar.success("File uploaded successfully!")

    except Exception as e:
        st.sidebar.error(f"Could not read file: {e}")

if page == "Dashboard":

    st.header("Executive Dashboard")

    if df is not None:

        st.success("Your sales data is ready for analysis.")

        required_columns = ["Revenue", "Order_ID"]

        if all(col in df.columns for col in required_columns):

            total_revenue = df["Revenue"].sum()
            total_orders = df["Order_ID"].nunique()

            col1, col2, col3 = st.columns(3)

            col1.metric("Total Revenue", f"{total_revenue:,.2f}")
            col2.metric("Total Orders", f"{total_orders:,}")
            col3.metric("Total Records", f"{len(df):,}")

            st.subheader("Sales Data Preview")
            st.dataframe(df.head(10), use_container_width=True)

        else:
            st.warning(
                "Your file must contain Revenue and Order_ID columns."
            )
            st.write("Available columns:", list(df.columns))

    else:
        st.info("Upload your sales file from the sidebar to get started.")


elif page == "Sales Analysis":

    st.header("Sales Analysis")

    if df is not None:

        if "Revenue" in df.columns:

            total_revenue = df["Revenue"].sum()

            col1, col2 = st.columns(2)

            col1.metric("Total Revenue", f"{total_revenue:,.2f}")

            if "Order_ID" in df.columns:
                total_orders = df["Order_ID"].nunique()
                average_order = total_revenue / total_orders
                col2.metric("Average Order Value", f"{average_order:,.2f}")

            st.markdown("---")

            # Revenue by Category
            if "Category" in df.columns:

                st.subheader("Revenue by Product Category")

                category_sales = (
                    df.groupby("Category")["Revenue"]
                    .sum()
                    .reset_index()
                    .sort_values("Revenue", ascending=False)
                )

                fig1 = px.bar(
                    category_sales,
                    x="Category",
                    y="Revenue",
                    color="Category",
                    title="Revenue by Category"
                )

                st.plotly_chart(fig1, use_container_width=True, theme=None)
                

            # Monthly Revenue Trend
            if "Order_Date" in df.columns:

                st.subheader("Monthly Revenue Trend")

                df["Order_Date"] = pd.to_datetime(
                    df["Order_Date"], errors="coerce"
                )

                monthly_sales = (
                    df.dropna(subset=["Order_Date"])
                    .assign(Month=lambda x: x["Order_Date"].dt.to_period("M").astype(str))
                    .groupby("Month")["Revenue"]
                    .sum()
                    .reset_index()
                )

                fig2 = px.line(
                    monthly_sales,
                    x="Month",
                    y="Revenue",
                    markers=True,
                    title="Monthly Revenue Trend"
                )

                st.plotly_chart(fig2, use_container_width=True, theme=None)

            # Top 10 Products
            if "Product_Name" in df.columns:

                st.subheader("Top 10 Products by Revenue")

                top_products = (
                    df.groupby("Product_Name")["Revenue"]
                    .sum()
                    .nlargest(10)
                    .reset_index()
                )

                fig3 = px.bar(
                    top_products,
                    x="Revenue",
                    y="Product_Name",
                    orientation="h",
                    title="Top 10 Products"
                )

                st.plotly_chart(fig3, use_container_width=True, theme=None)

        else:
            st.warning("The uploaded file needs a Revenue column.")

    else:
        st.info("Upload your sales file to see sales analysis.")


elif page == "Customer Intelligence":

    st.header("Customer Intelligence")

    if df is not None:

        if "Customer_ID" in df.columns and "Revenue" in df.columns:

            # Customer KPIs
            total_customers = df["Customer_ID"].nunique()

            customer_revenue = (
                df.groupby("Customer_ID")["Revenue"]
                .sum()
                .reset_index()
            )

            average_customer_revenue = customer_revenue["Revenue"].mean()

            col1, col2 = st.columns(2)

            col1.metric("Total Customers", f"{total_customers:,}")

            col2.metric(
                "Average Customer Revenue",
                f"{average_customer_revenue:,.2f}"
            )

            st.markdown("---")

            # Top 10 Customers
            st.subheader("Top 10 Customers by Revenue")

            top_customers = (
                customer_revenue
                .nlargest(10, "Revenue")
                .sort_values("Revenue", ascending=True)
            )

            fig = px.bar(
                top_customers,
                x="Revenue",
                y="Customer_ID",
                orientation="h",
                title="Top 10 Customers",
                labels={
                    "Revenue": "Total Revenue",
                    "Customer_ID": "Customer"
                }
            )

            st.plotly_chart(fig, use_container_width=True, theme=None)

            # Customer Revenue Table
            st.subheader("Customer Revenue Ranking")

            customer_revenue = customer_revenue.sort_values(
                "Revenue", ascending=False
            )

            st.dataframe(
                customer_revenue,
                use_container_width=True
            )

         
        else:
            st.warning(
                "Your file needs Customer_ID and Revenue columns."
            )

    else:
        st.info(
            "Upload your sales file to explore customer intelligence."
        )

elif page == "RFM Customer Segmentation":

    st.header("RFM Customer Segmentation")

    if df is not None:

        if all(col in df.columns for col in [
            "Customer_ID", "Revenue", "Order_ID", "Order_Date"
        ]):

            df["Order_Date"] = pd.to_datetime(
                df["Order_Date"], errors="coerce"
            )

            rfm = df.groupby("Customer_ID").agg(
                Recency=("Order_Date", lambda x: (
                    df["Order_Date"].max() - x.max()
                ).days),
                Frequency=("Order_ID", "nunique"),
                Monetary=("Revenue", "sum")
            ).reset_index()

            rfm["R_Score"] = pd.qcut(
                rfm["Recency"].rank(method="first"),
                5,
                labels=[5, 4, 3, 2, 1]
            ).astype(int)

            rfm["F_Score"] = pd.qcut(
                rfm["Frequency"].rank(method="first"),
                5,
                labels=[1, 2, 3, 4, 5]
            ).astype(int)

            rfm["M_Score"] = pd.qcut(
                rfm["Monetary"].rank(method="first"),
                5,
                labels=[1, 2, 3, 4, 5]
            ).astype(int)

            rfm["RFM_Score"] = (
                rfm["R_Score"] +
                rfm["F_Score"] +
                rfm["M_Score"]
            )

            def segment_customer(row):
                if row["RFM_Score"] >= 13:
                    return "Champions"
                elif row["RFM_Score"] >= 10:
                    return "Loyal Customers"
                elif row["RFM_Score"] >= 7:
                    return "Potential Loyalists"
                else:
                    return "At Risk"

            rfm["Segment"] = rfm.apply(
                segment_customer, axis=1
            )

            segment_summary = (
                rfm["Segment"].value_counts().reset_index()
            )

            segment_summary.columns = [
                "Customer Segment", "Number of Customers"
            ]

            st.subheader("Customer Segment Distribution")

            fig = px.pie(
                segment_summary,
                names="Customer Segment",
                values="Number of Customers",
                title="RFM Customer Segments"
            )

            st.plotly_chart(fig, use_container_width=True, theme=None)

            st.subheader("RFM Customer Details")

            st.dataframe(
                rfm.sort_values("RFM_Score", ascending=False),
                use_container_width=True
            )

        else:
            st.warning(
                "Your file needs Customer_ID, Revenue, Order_ID and Order_Date columns."
            )

    else:
        st.info(
            "Upload your sales file to explore RFM Customer Segmentation."
        )


elif page == "Customer Retention & Loyalty":

    st.header("Customer Retention & Loyalty")

    if df is not None:

        if all(col in df.columns for col in [
            "Customer_ID", "Order_ID", "Order_Date", "Revenue"
        ]):

            st.subheader("Customer Purchase Behavior")

            customer_orders = df.groupby("Customer_ID").agg(
                Total_Orders=("Order_ID", "nunique"),
                Total_Revenue=("Revenue", "sum")
            ).reset_index()

            total_customers = len(customer_orders)

            repeat_customers = (
                customer_orders["Total_Orders"] > 1
            ).sum()

            repeat_rate = (
                repeat_customers / total_customers * 100
                if total_customers > 0 else 0
            )

            col1, col2, col3 = st.columns(3)

            col1.metric("Total Customers", total_customers)

            col2.metric(
                "Repeat Customers",
                repeat_customers
            )

            col3.metric(
                "Repeat Purchase Rate",
                f"{repeat_rate:.1f}%"
            )

            st.markdown("---")

            st.subheader("Customer Loyalty Distribution")

            loyalty_data = pd.DataFrame({
                "Customer Type": [
                    "Repeat Customers",
                    "One-Time Customers"
                ],
                "Number of Customers": [
                    repeat_customers,
                    total_customers - repeat_customers
                ]
            })

            fig = px.pie(
                loyalty_data,
                names="Customer Type",
                values="Number of Customers",
                hole=0.5,
                title="Repeat vs One-Time Customers"
            )

            st.plotly_chart(
                fig,
                use_container_width=True, theme=None
            )

        else:
            st.warning(
                "Your file needs Customer_ID, Order_ID, Order_Date and Revenue columns."
            )

    else:
        st.info(
            "Upload your sales file to explore Customer Retention & Loyalty."
        )
