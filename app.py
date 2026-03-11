import streamlit as st
import yfinance as yf

st.title("Stock Market Dashboard")

stock = st.text_input("Enter Stock Symbol","AAPL")

data = yf.download(stock,start="2020-01-01")

if data.empty:
    st.error("Invalid stock symbol")
else:
    st.line_chart(data["Close"])