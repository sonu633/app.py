import streamlit as st
from data_loader import load_data

st.title("Market Data")
df = load_data()
st.dataframe(df)