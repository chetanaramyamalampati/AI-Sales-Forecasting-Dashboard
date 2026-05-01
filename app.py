import streamlit as st
import pandas as pd
from src.forecaster import create_forecast
from src.insight_generator import generate_sales_insights

st.set_page_config(page_title="AI Sales Forecasting Dashboard", layout="wide")

st.title("AI Sales Forecasting Dashboard")

uploaded_file = st.file_uploader("Upload sales CSV with columns: date, sales", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    df["date"] = pd.to_datetime(df["date"])

    st.subheader("Historical Sales")
    st.line_chart(df.set_index("date")["sales"])

    forecast_days = st.slider("Forecast Days", 7, 90, 30)

    if st.button("Generate Forecast"):
        forecast_df = create_forecast(df, forecast_days)
        st.subheader("Forecast")
        st.dataframe(forecast_df, use_container_width=True)
        st.line_chart(forecast_df.set_index("date")["forecast"])

        insights = generate_sales_insights(df, forecast_df)
        st.subheader("AI Insights")
        st.write(insights)
else:
    st.info("Upload a CSV file to begin.")
