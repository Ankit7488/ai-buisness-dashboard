import streamlit as st
import pandas as pd
import plotly.express as px
import requests

st.set_page_config(page_title="AI Business Dashboard", layout="wide")

st.title("📊 Conversational AI Business Dashboard")

# Query input
query = st.text_input("Enter your query")

# Upload dataset
uploaded_file = st.file_uploader("Upload your dataset (CSV)", type=["csv"])

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    st.subheader("Dataset Preview")
    st.dataframe(df)

    # Show column names
    st.write("Columns in dataset:", list(df.columns))

    # Send query to n8n
    if st.button("Generate Dashboard"):

        if query == "":
            st.warning("Please enter a query first")

        else:
            try:
                url = "http://localhost:5678/webhook-test/ai-dashboard"

                payload = {"query": query}

                response = requests.post(url, json=payload)

                st.success("Query sent to n8n workflow")

            except:
                st.warning("n8n connection failed (dashboard still works)")

        st.subheader("Generated Chart")

        query_lower = query.lower()

        # REGION CHART
        if "region" in query_lower and "Region" in df.columns:

            numeric_cols = df.select_dtypes(include="number").columns

            if len(numeric_cols) > 0:

                grouped = df.groupby("Region")[numeric_cols[0]].sum().reset_index()

                fig = px.bar(
                    grouped,
                    x="Region",
                    y=numeric_cols[0],
                    title=f"{numeric_cols[0]} by Region"
                )

                st.plotly_chart(fig, use_container_width=True)

        # PRODUCT CHART
        elif "product" in query_lower and "Product" in df.columns:

            numeric_cols = df.select_dtypes(include="number").columns

            if len(numeric_cols) > 0:

                grouped = df.groupby("Product")[numeric_cols[0]].sum().reset_index()

                fig = px.bar(
                    grouped,
                    x="Product",
                    y=numeric_cols[0],
                    title=f"{numeric_cols[0]} by Product"
                )

                st.plotly_chart(fig, use_container_width=True)

        # CATEGORY PIE CHART
        elif "category" in query_lower and "Category" in df.columns:

            numeric_cols = df.select_dtypes(include="number").columns

            if len(numeric_cols) > 0:

                grouped = df.groupby("Category")[numeric_cols[0]].sum().reset_index()

                fig = px.pie(
                    grouped,
                    names="Category",
                    values=numeric_cols[0],
                    title=f"{numeric_cols[0]} by Category"
                )

                st.plotly_chart(fig, use_container_width=True)

        # DEFAULT CHART
        else:

            st.warning("Query not recognized. Showing default chart.")

            numeric_cols = df.select_dtypes(include="number").columns
            categorical_cols = df.select_dtypes(exclude="number").columns

            if len(numeric_cols) > 0 and len(categorical_cols) > 0:

                fig = px.bar(
                    df,
                    x=categorical_cols[0],
                    y=numeric_cols[0],
                    title="Default Chart"
                )

                st.plotly_chart(fig, use_container_width=True)

            else:
                st.error("Dataset must contain numeric and categorical columns")