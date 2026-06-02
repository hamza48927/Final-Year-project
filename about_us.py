
import streamlit as st
from typing import Any
import requests
try:
    from streamlit_lottie import st_lottie
except Exception:
    # Fallback when streamlit_lottie is not installed/available (prevents import error in linters)
    import streamlit as st

    def st_lottie(data: Any, speed: float = 1, width: int | None = None, height: int | None = None, key: str | None = None):
        st.warning("Lottie animation unavailable: streamlit_lottie not installed")
        return None

def load_lottie_url(url:str):
    r = requests.get(url)
    if r.status_code != 200:
        return None
    return r.json()

def display():
    
    # Add page title and set background color
    st.markdown(
    '<style>h1{font-family: "Bruno Ace SC", cursive; border-bottom: 2px solid red;display: inline-block;}</style>', 
    unsafe_allow_html=True
)
    
    st.title('About Us')

    # Create columns
    col1, col2 = st.columns((2, 1))

    # Add text with custom style to the first column
    col1.markdown(f"""
        <div style='text-align: justify; line-height: 1.5em; font-size: 1.1rem;'>
            Welcome to our app!<br><br>
            We are a team of data scientists and developers who are passionate about analyzing financial markets and providing valuable insights to our users. Our goal is to help you make informed decisions when it comes to trading oil, gold, and forex.<br><br>
            Our app uses advanced algorithms to predict the price of oil and gold based on previous data and their correlation with forex. We believe that by providing accurate predictions, we can help traders and investors make better decisions and improve their profitability.<br><br>
            Our team has extensive experience in data analysis and machine learning, and we have spent countless hours refining our models to ensure the best possible accuracy. We are constantly updating and improving our algorithms to provide you with the most up-to-date information.<br><br>
            We understand that trading can be a complex and daunting task, which is why we designed our app to be user-friendly and easy to use. We believe that everyone should have access to reliable financial information, and our app is designed to make that possible.<br><br>
            Thank you for using our app, and we hope that it helps you achieve your financial goals. If you have any questions or feedback, please don't hesitate to contact us.<br><br>
        </div>
        """, unsafe_allow_html=True)

    # Add Lottie animation to the second column
    with col2:
        lottie_url = "https://assets1.lottiefiles.com/packages/lf20_vhs8qxx2.json"
        lottie_json = load_lottie_url(lottie_url)
        st_lottie(lottie_json, speed=1, width=400, height=400, key="animation")

if __name__ == '__main__':
    display()
