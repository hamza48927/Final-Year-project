import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import yfinance as yf
from sklearn.linear_model import LinearRegression
from yfinance import data

# st.set_page_config(page_title="Oil Price Prediction", page_icon=":oil_drum:")
def display():
    # Title
    st.markdown(
    '<style>h1{font-family: "Bruno Ace SC", cursive; border-bottom: 2px solid red;display: inline-block;}</style>', 
    unsafe_allow_html=True
)

    st.title("Oil Price Prediction ")

    # Read data
    Df = yf.download('CL=F', '2010-01-01', '2026-04-25', auto_adjust=True)

    # Only keep close columns
    Df = Df[['Close']]

    # Drop rows with missing values
    Df = Df.dropna()

    # Define explanatory variables
    Df['S_3'] = Df['Close'].rolling(window=3).mean()
    Df['S_9'] = Df['Close'].rolling(window=9).mean()
    Df['next_day_price'] = Df['Close'].shift(-1)

    Df = Df.dropna()
    X = Df[['S_3', 'S_9']]

    # Define dependent variable
    y = Df['next_day_price']

    t = .8
    t = int(t*len(Df))

    # Train dataset 
    X_train = X[:t]
    y_train = y[:t]

    # Test dataset
    X_test = X[t:]
    y_test = y[t:]

    # Create a linear regression model
    linear = LinearRegression().fit(X_train, y_train)

    # Predicting the Gold ETF prices
    predicted_price = linear.predict(X_test)
    predicted_price = pd.DataFrame(
        predicted_price, index=y_test.index, columns=['Predicted Price'])

    # Combine actual and predicted prices into one DataFrame
    results = pd.concat([y_test, predicted_price], axis=1)
    results.columns = ['Actual Price', 'Predicted Price']

    # R square
    r2_score = linear.score(X[t:], y[t:])*100
    r2_score = float("{0:.2f}".format(r2_score))

    # Plots
    st.subheader("Oil Price Series")
    st.line_chart(Df.Close)

    st.subheader("Predicted vs Actual Oil Prices")
    fig, ax = plt.subplots(figsize=(10, 7))
    plt.plot(y_test)
    plt.plot(predicted_price)
    plt.legend(['Actual Price', 'Predicted Price'])
    plt.xlabel("Date")
    plt.ylabel("Price")
    plt.title("Predicted vs Actual Oil Prices")
    st.pyplot(fig)

    st.subheader(f"R-squared score: {r2_score}%")

    # st.subheader("Actual vs Predicted Prices")
    # st.dataframe(results)
    # Table
    st.subheader("Actual vs Predicted Prices (last 5 days)")
    table = pd.concat([y_test.tail(5), predicted_price.tail(5)], axis=1)
    table.columns = ['Actual Price', 'Predicted Price']
    st.table(table)
    