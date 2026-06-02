import streamlit as st
import pandas as pd
import yfinance as yf
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from sklearn.linear_model import LinearRegression


def display():

    # Custom title styling
    st.markdown(
        """
        <style>
        h1{
            font-family: "Bruno Ace SC", cursive;
            border-bottom: 2px solid red;
            display: inline-block;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    st.title("Gold Price Prediction")

    # Download Gold Data
    data = yf.download(
        "GC=F",
        start="2010-01-01",
        end="2026-04-25",
        auto_adjust=True,
        progress=False
    )

    if data.empty:
        st.error("Data not available.")
        return

    # Keep only Close price
    data = data[["Close"]].copy()

    # Ensure datetime index
    data.index = pd.to_datetime(data.index)

    # Feature Engineering
    data["S_3"] = data["Close"].rolling(window=3).mean()
    data["S_9"] = data["Close"].rolling(window=9).mean()

    # Next day target
    data["next_day_price"] = data["Close"].shift(-1)

    # Remove NaN values
    data.dropna(inplace=True)

    # Features and Target
    X = data[["S_3", "S_9"]]
    y = data["next_day_price"]

    # 80% Train - 20% Test Split
    split_index = int(len(X) * 0.8)

    X_train = X[:split_index]
    X_test = X[split_index:]

    y_train = y[:split_index]
    y_test = y[split_index:]

    # Train Model
    model = LinearRegression()
    model.fit(X_train, y_train)

    # Predictions
    predictions = model.predict(X_test)

    pred_df = pd.DataFrame(
        predictions,
        index=y_test.index,
        columns=["Predicted Price"]
    )

    # Accuracy
    r2_score = model.score(X_test, y_test) * 100

    # Show Historical Gold Prices
    st.subheader("Historical Gold Prices")

    st.line_chart(data["Close"])

    # Prediction Graph
    st.subheader("Actual vs Predicted Gold Prices")

    fig, ax = plt.subplots(figsize=(12, 6))

    ax.plot(
        y_test.index,
        y_test.values,
        label="Actual"
    )

    ax.plot(
        pred_df.index,
        pred_df["Predicted Price"].values,
        label="Predicted"
    )

    ax.set_title("Gold Price Prediction")
    ax.set_xlabel("Date")
    ax.set_ylabel("Gold Price")

    ax.legend()

    # Better date formatting
    ax.xaxis.set_major_locator(
        mdates.MonthLocator(interval=4)
    )

    ax.xaxis.set_major_formatter(
        mdates.DateFormatter("%Y-%m")
    )

    plt.xticks(rotation=45)
    plt.tight_layout()

    st.pyplot(fig)

    # Accuracy Display
    st.subheader("Model Performance")
    st.success(f"R² Score: {r2_score:.2f}%")

    # Latest Predictions Table
    st.subheader("Latest Predictions")

    result_df = pd.concat(
        [
            y_test.rename("Actual Price"),
            pred_df
        ],
        axis=1
    )

    st.dataframe(result_df.tail(10))