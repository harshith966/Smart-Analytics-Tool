"""
Smart Analytics Tool
A Streamlit app that lets users upload any CSV and instantly explore it
with dataset info, missing value analysis, statistics, and interactive charts.

Run: streamlit run app.py
"""

import streamlit as st
import pandas as pd
import plotly.express as px

# ── Page Config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Smart Analytics Tool",
    layout="wide"
)

st.title("Smart Analytics Tool")
st.write("Upload a CSV file to begin analysis.")

# ── File Upload ────────────────────────────────────────────────────────────────
uploaded_file = st.file_uploader(
    "Upload CSV File",
    type=["csv"]
)

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    st.success("Dataset uploaded successfully!")
    st.write(f"Rows: {df.shape[0]} | Columns: {df.shape[1]}")

    # ── Dataset Preview ────────────────────────────────────────────────────────
    st.header("Dataset Preview")
    st.dataframe(df.head())

    # ── Dataset Information ────────────────────────────────────────────────────
    st.header("Dataset Information")
    info_df = pd.DataFrame({
        "Column": df.columns,
        "Data Type": df.dtypes.astype(str)
    })
    st.dataframe(info_df)

    # ── Missing Value Analysis ─────────────────────────────────────────────────
    st.header("Missing Value Analysis")
    missing_df = pd.DataFrame({
        "Column": df.columns,
        "Missing Values": df.isnull().sum().values
    })
    st.dataframe(missing_df)
    total_missing = df.isnull().sum().sum()
    st.metric("Total Missing Values", total_missing)

    # ── Statistical Summary ────────────────────────────────────────────────────
    st.header("Statistical Summary")
    numeric_df = df.select_dtypes(include=["number"])
    if not numeric_df.empty:
        st.dataframe(numeric_df.describe())
    else:
        st.warning("No numeric columns available.")

    numeric_cols = numeric_df.columns.tolist()

    # ── Visualization 1: Histogram ─────────────────────────────────────────────
    st.header("Visualization 1: Histogram")
    if len(numeric_cols) > 0:
        hist_col = st.selectbox("Select Column for Histogram", numeric_cols)
        fig1 = px.histogram(df, x=hist_col, title=f"Distribution of {hist_col}")
        st.plotly_chart(fig1, use_container_width=True)

    # ── Visualization 2: Scatter Plot ──────────────────────────────────────────
    st.header("Visualization 2: Scatter Plot")
    if len(numeric_cols) >= 2:
        x_col = st.selectbox("X Axis", numeric_cols, key="scatter_x")
        y_col = st.selectbox("Y Axis", numeric_cols, key="scatter_y")
        fig2 = px.scatter(df, x=x_col, y=y_col, title=f"{x_col} vs {y_col}")
        st.plotly_chart(fig2, use_container_width=True)

    # ── Visualization 3: Bar Chart ─────────────────────────────────────────────
    st.header("Visualization 3: Bar Chart")
    categorical_cols = df.select_dtypes(include=["object"]).columns.tolist()
    if len(categorical_cols) > 0:
        cat_col = st.selectbox("Select Category", categorical_cols)
        value_counts = df[cat_col].value_counts().reset_index()
        value_counts.columns = [cat_col, "Count"]
        fig3 = px.bar(value_counts, x=cat_col, y="Count",
                      title=f"Value Counts — {cat_col}")
        st.plotly_chart(fig3, use_container_width=True)
