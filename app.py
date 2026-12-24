
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Supply Chain Intelligence",
    page_icon="📦",
    layout="wide"
)

st.title("📦 Supply Chain Intelligence Dashboard")
st.markdown("### Demand, Inventory & Shortage Intelligence")

uploaded_file = st.file_uploader(
    "Upload Supply Chain Excel Dataset",
    type=["xlsx"]
)

if uploaded_file:
    df = pd.read_excel(uploaded_file)

    st.success("Dataset loaded successfully!")

    st.subheader("Dataset Overview")
    st.dataframe(df.head(10), use_container_width=True)

    st.subheader("Dataset Statistics")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Records", len(df))
    col2.metric("Total Columns", len(df.columns))
    col3.metric("Missing Values", int(df.isnull().sum().sum()))

    st.subheader("Column Analysis")

    numeric_columns = df.select_dtypes(
        include="number"
    ).columns.tolist()

    if numeric_columns:
        selected_column = st.selectbox(
            "Select a metric",
            numeric_columns
        )

        fig = px.histogram(
            df,
            x=selected_column,
            title=f"Distribution of {selected_column}"
        )

        st.plotly_chart(fig, use_container_width=True)

else:
    st.info("Please upload your supply chain dataset to begin analysis.")
