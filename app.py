
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Luxury Retail Intelligence",
    page_icon="💎",
    layout="wide"
)

st.title("💎 Luxury Retail Intelligence")
st.subheader("AI-Powered Analytics for Luxury Fashion Retail")

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select a page",
    ["Dashboard", "Sales Analysis", "Customer Intelligence"]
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

                st.plotly_chart(fig1, use_container_width=True)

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

                st.plotly_chart(fig2, use_container_width=True)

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

                st.plotly_chart(fig3, use_container_width=True)

        else:
            st.warning("The uploaded file needs a Revenue column.")

    else:
        st.info("Upload your sales file to see sales analysis.")

elif page == "Customer Intelligence":

    st.header("Customer Intelligence")

    if df is not None:

        st.write("Your uploaded data is ready.")

        if "Customer_ID" in df.columns:

            total_customers = df["Customer_ID"].nunique()

            st.metric("Total Customers", f"{total_customers:,}")

            st.dataframe(
                df[["Customer_ID"]].drop_duplicates(),
                use_container_width=True
            )

        else:
            st.warning(
                "Your file needs a Customer_ID column "
                "for customer analysis."
            )

    else:
        st.info("Upload your sales file to explore customer intelligence.")

