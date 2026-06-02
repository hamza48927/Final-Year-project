import streamlit as st
import pandas as pd

# gold
data = {
    'Currency': ['US Dollar (USD)', 'Australian Dollar (AUD)', 'Canadian Dollar (CAD)', 'South African Rand (ZAR)', 'Swiss Franc (CHF)', 'Euro (EUR)', 'Japanese Yen (JPY)', 'British Pound (GBP)', 'Indian Rupee (INR)', 'Chinese Yuan (CNY)'],
    'Correlation with Gold Price': ['Negative', 'Positive', 'Positive', 'Positive', 'Positive', 'Mixed', 'Mixed', 'Mixed', 'Mixed', 'Mixed']
}
df = pd.DataFrame(data)

# oil
data1 = {
    'Currency': ['Canadian Dollar (CAD)', 'Norwegian Krone (NOK)', 'Russian Ruble (RUB)', 'Mexican Peso (MXN)', 'Australian Dollar (AUD)', 'Brazilian Real (BRL)', 'US Dollar (USD)', 'Japanese Yen (JPY)', 'Euro (EUR)', 'Swiss Franc (CHF)'],
    'Correlation with Oil Price': ['Strongly Positive', 'Strongly Positive', 'Strongly Positive', 'Positive', 'Positive', 'Positive', 'Negative', 'Negative', 'Negative', 'Negative']
}
df1 = pd.DataFrame(data1)

def display():
    st.markdown(
        '<style>h1{font-family: "Bruno Ace SC", cursive; border-bottom: 2px solid red;display: inline-block;}</style>', 
        unsafe_allow_html=True
    )
    st.title('Currencies and their correlation with Oil Price')
    st.table(df1.style.set_properties(**{'text-align': 'center'}))
    st.title('Currencies and their correlation with Gold Price')
    st.table(df.style.set_properties(**{'text-align': 'center'}))

if __name__ == '__main__':
    display()
