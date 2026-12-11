import streamlit as st
import plotly.express as px
from python_execution_runtime import dashboard_data

fund_options = dashboard_data["fund_options"]
fund_views = dashboard_data["fund_views"]

st.title("Fund Dashboard")

selected_fund = st.selectbox("Select a Fund", fund_options)

data = fund_views[selected_fund]

summary = data["summary"].iloc[0]

st.subheader("Summary")
col1, col2, col3 = st.columns(3)
col1.metric("Total Amount", f"${summary['Total_Amount']:,.2f}")
col2.metric("Transactions", summary["Transaction_Count"])
col3.metric("Journals", summary["Journal_Count"])

st.subheader("Monthly Total Amount")
fig = px.bar(data["monthly"], x="Month", y="Total_Amount")
st.plotly_chart(fig)

st.subheader("Account Breakdown")
fig = px.bar(
    data["accounts"].sort_values("Total_Amount", ascending=False),
    x="Total_Amount", y="Account", orientation="h"
)
st.plotly_chart(fig)

st.subheader("Program Breakdown")
fig = px.bar(
    data["programs"].sort_values("Total_Amount", ascending=False),
    x="Total_Amount", y="Program", orientation="h"
)
st.plotly_chart(fig)

st.subheader("Detailed Transactions")
st.dataframe(data["detail"])

