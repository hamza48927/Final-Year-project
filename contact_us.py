import streamlit as st
import smtplib
try:
    from streamlit_lottie import st_lottie
except ImportError:
    st_lottie = None
import requests

def load_lottie_url(url:str):
    r = requests.get(url)
    if r.status_code != 200:
        return None
    return r.json()

def send_email(name, email, subject, message):
    email_server   = 'smtp.gmail.com'
    email_port     = 587
    email_address  = 'hamza35703571@gmail.com'
    email_password = 'ewwqzatdlrtoqscs'        # ← App Password

    body    = f"Name: {name}\nEmail: {email}\nSubject: {subject}\nMessage: {message}"
    msg_str = f"From: {email}\nTo: {email_address}\nSubject: New query from your web app\n\n{body}"

    try:
        server = smtplib.SMTP(email_server, email_port)
        server.starttls()
        server.login(email_address, email_password)
        server.sendmail(email, email_address, msg_str)
        server.quit()
        return True
    except Exception as e:
        return str(e)


def display():
    st.markdown(
        '<style>h1{font-family: "Bruno Ace SC", cursive; border-bottom: 2px solid red;'
        'display: inline-block;}</style>',
        unsafe_allow_html=True
    )
    st.title('Contact Us')
    col1, col2 = st.columns((2, 1))

    with col1:
        name    = st.text_input('Name')
        email   = st.text_input('Email')
        subject = st.text_input('Subject')
        message = st.text_area('Message')

        if st.button('Submit'):
            if email == "":
                st.error("⚠️ Please enter your email address.")
            elif name == "":
                st.error("⚠️ Please enter your name.")
            elif message == "":
                st.error("⚠️ Please enter a message.")
            else:
                result = send_email(name, email, subject, message)
                if result == True:
                    st.success("✅ Thank you! We will get back to you shortly.")
                else:
                    st.error(f"❌ Failed to send message: {result}")

    with col2:
        lottie_url  = "https://assets5.lottiefiles.com/packages/lf20_9W7N8f.json"
        lottie_json = load_lottie_url(lottie_url)
        st_lottie(lottie_json, speed=1, width=400, height=400, key="animation")