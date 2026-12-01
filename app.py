import streamlit as st
import pandas as pd

st.title("Churn baby Churn 😁😁")

df=pd.read_csv("Telco_customer_churn.csv")

#add a filter
contract = st.selectbox("Contract type", df["Contract"].unique())

filtered = df[df["Contract"] == contract]

#write metrics
st.write("Customers:", len(filtered))
st.write("Churn rate:", round(filtered["Churn Value"].mean(), 3))
st.write("I made you smile")

st.dataframe(filtered)

#Add Barchart
churn_by_internet = filtered.groupby("Internet Service")["Churn Value"].mean()
st.bar_chart(churn_by_internet)

#Add Linechart
churn_by_tenure = filtered.groupby("Tenure Months")["Churn Value"].mean()
st.line_chart(churn_by_tenure)
