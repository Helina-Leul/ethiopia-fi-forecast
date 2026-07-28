import streamlit as st
import pandas as pd
import plotly.express as px


# ----------------------------
# Page Configuration
# ----------------------------

st.set_page_config(
    page_title="Forecasting Financial Inclusion in Ethiopia",
    page_icon="📊",
    layout="wide"
)


# ----------------------------
# Load Data
# ----------------------------

@st.cache_data
def load_data():

    df = pd.read_csv(
        "data/processed/ethiopia_fi_enriched.csv"
    )

    access_forecast = pd.read_csv(
        "data/processed/access_forecast.csv"
    )

    usage_forecast = pd.read_csv(
        "data/processed/usage_forecast.csv"
    )

    forecast_summary = pd.read_csv(
        "data/processed/forecast_summary.csv"
    )

    return (
        df,
        access_forecast,
        usage_forecast,
        forecast_summary
    )


df, access_forecast, usage_forecast, forecast_summary = load_data()



# ----------------------------
# Title
# ----------------------------

st.title(
    "📊 Forecasting Financial Inclusion in Ethiopia"
)

st.markdown(
"""
This dashboard presents Ethiopia's financial inclusion analysis,
including historical trends, event impacts, and forecasts for 2025–2027.
"""
)



# ----------------------------
# Sidebar Navigation
# ----------------------------

st.sidebar.title("Navigation")


page = st.sidebar.radio(
    "Go to",
    [
        "Overview",
        "Trends",
        "Forecasts",
        "Inclusion Projections"
    ]
)



# =====================================================
# OVERVIEW PAGE
# =====================================================

if page == "Overview":

    st.header("Overview")


    col1, col2, col3 = st.columns(3)


    col1.metric(
        "Account Ownership (2024)",
        "49%"
    )


    col2.metric(
        "Telebirr Users",
        "54.84 Million"
    )


    col3.metric(
        "M-Pesa Users",
        "10.8 Million"
    )


    st.subheader(
        "Dataset Preview"
    )


    st.dataframe(
        df.head(10)
    )


    st.download_button(
        label="Download Enriched Dataset",
        data=df.to_csv(index=False),
        file_name="ethiopia_fi_enriched.csv",
        mime="text/csv"
    )



# =====================================================
# TRENDS PAGE
# =====================================================

elif page == "Trends":

    st.header(
        "Financial Inclusion Trends"
    )


    # Access trend

    access = df[
        (df["indicator_code"] == "ACC_OWNERSHIP")
        &
        (df["record_type"] == "observation")
    ].copy()


    access["observation_date"] = pd.to_datetime(
        access["observation_date"]
    )


    access = access.sort_values(
        "observation_date"
    )


    fig_access = px.line(
        access,
        x="observation_date",
        y="value_numeric",
        markers=True,
        title="Account Ownership Rate Trend"
    )


    st.plotly_chart(
        fig_access,
        use_container_width=True
    )



    # Usage trend

    usage = df[
        (df["indicator_code"] == "USG_P2P_COUNT")
        &
        (df["record_type"] == "observation")
    ].copy()


    usage["observation_date"] = pd.to_datetime(
        usage["observation_date"]
    )


    usage = usage.sort_values(
        "observation_date"
    )


    fig_usage = px.line(
        usage,
        x="observation_date",
        y="value_numeric",
        markers=True,
        title="Digital Payment Usage Trend (P2P Transactions)"
    )


    st.plotly_chart(
        fig_usage,
        use_container_width=True
    )



# =====================================================
# FORECAST PAGE
# =====================================================

elif page == "Forecasts":

    st.header(
        "Forecast Results (2025-2027)"
    )


    st.subheader(
        "Access Forecast"
    )


    fig1 = px.line(
        access_forecast,
        x="Year",
        y="Forecast (%)",
        markers=True,
        title="Account Ownership Forecast"
    )


    st.plotly_chart(
        fig1,
        use_container_width=True
    )



    st.subheader(
        "Usage Forecast"
    )


    fig2 = px.line(
        usage_forecast,
        x="Year",
        y="Forecast",
        markers=True,
        title="Digital Payment Usage Forecast"
    )


    st.plotly_chart(
        fig2,
        use_container_width=True
    )



    st.subheader(
        "Forecast Summary Table"
    )


    st.dataframe(
        forecast_summary
    )



    st.download_button(
        label="Download Forecast Summary",
        data=forecast_summary.to_csv(index=False),
        file_name="forecast_summary.csv",
        mime="text/csv"
    )



# =====================================================
# INCLUSION PROJECTION PAGE
# =====================================================

elif page == "Inclusion Projections":

    st.header(
        "Financial Inclusion Projection"
    )


    st.markdown(
    """
    Scenario analysis showing Ethiopia's expected financial
    inclusion progress between 2025 and 2027.
    """
    )


    st.dataframe(
        forecast_summary
    )


    progress = access_forecast.iloc[-1]["Forecast (%)"]


    st.metric(
        "Projected Account Ownership 2027",
        f"{progress:.2f}%"
    )


    fig3 = px.bar(
        access_forecast,
        x="Year",
        y="Forecast (%)",
        title="Progress Toward Financial Inclusion Target"
    )


    st.plotly_chart(
        fig3,
        use_container_width=True
    )
