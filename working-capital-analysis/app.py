import streamlit as st
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression

st.title("Working Capital Efficiency Dashboard")

st.write("Analyze and optimize Cash Conversion Cycle (CCC)")

st.header("Input Financial Data")

revenue = st.number_input("Revenue", value=200.0)
cogs = st.number_input("COGS", value=120.0)

accounts_receivable = st.number_input("Accounts Receivable", value=40.0)
inventory = st.number_input("Inventory", value=50.0)
accounts_payable = st.number_input("Accounts Payable", value=30.0)

sales_growth = st.slider("Sales Growth (%)", -5, 20, 10) / 100

# Calculate metrics
dso = (accounts_receivable / revenue) * 365
dio = (inventory / cogs) * 365
dpo = (accounts_payable / cogs) * 365

ccc = dso + dio - dpo

st.subheader("Current Metrics")
st.write(f"DSO: {dso:.2f} days")
st.write(f"DIO: {dio:.2f} days")
st.write(f"DPO: {dpo:.2f} days")
st.write(f"CCC: {ccc:.2f} days")

st.header("Scenario Analysis")

ar_change = st.slider("Change in Accounts Receivable (%)", -30, 30, 0) / 100
inv_change = st.slider("Change in Inventory (%)", -30, 30, 0) / 100
ap_change = st.slider("Change in Accounts Payable (%)", -30, 30, 0) / 100

new_ar = accounts_receivable * (1 + ar_change)
new_inv = inventory * (1 + inv_change)
new_ap = accounts_payable * (1 + ap_change)

new_dso = (new_ar / revenue) * 365
new_dio = (new_inv / cogs) * 365
new_dpo = (new_ap / cogs) * 365

new_ccc = new_dso + new_dio - new_dpo

st.subheader("Updated CCC After Changes")
st.write(f"New CCC: {new_ccc:.2f} days")

improvement = ccc - new_ccc
st.write(f"Improvement: {improvement:.2f} days")

st.header("Insights")

if inv_change < 0:
    st.write("Reducing inventory improves efficiency significantly.")

if ar_change < 0:
    st.write("Faster collections reduce CCC.")

if ap_change > 0:
    st.write("Delaying payments improves liquidity.")

if improvement > 20:
    st.success("Strong improvement strategy!")