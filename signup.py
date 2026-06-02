import streamlit as st
import json
import os

USERS_FILE = "users.json"
PROFILES_FILE = "profiles.json"

# -------------------- Helpers TO DO FIX ERRORS --------------------
def load_users():
    if not os.path.exists(USERS_FILE):
        with open(USERS_FILE, "w") as f:
            json.dump({}, f)
    with open(USERS_FILE, "r") as f:
        return json.load(f)

def save_users(users):
    with open(USERS_FILE, "w") as f:
        json.dump(users, f, indent=4)

def load_profiles():
    if not os.path.exists(PROFILES_FILE):
        with open(PROFILES_FILE, "w") as f:
            json.dump({}, f)
    with open(PROFILES_FILE, "r") as f:
        return json.load(f)

def save_profiles(profiles):
    with open(PROFILES_FILE, "w") as f:
        json.dump(profiles, f, indent=4)

# -------------------- UI --------------------
def display():
    st.set_page_config(page_title="Sign Up", layout="centered")
    st.title("📝 Create an Account")

    # ----- Payment Instructions -----
    st.markdown("### 📢 Payment Instructions")
    st.markdown("""
    Please make payment to one of the following **dummy crypto wallets**:

    - **USDT (TRC20)**: `TQWj1b2Y9F7E1m5gYQyVpN3z8vKDZK9LkN`  
    - **BTC**: `1BoatSLRHtKNngkdXEeobR76b53LETtpyT`  
    - **ETH**: `0x742d35Cc6634C0532925a3b844Bc454e4438f44e`

    📸 After payment, send a screenshot to WhatsApp: **+92 300 1234567**
    """)

    st.markdown("---")
    st.subheader("📦 Choose Your Package")

    package = st.radio(
        "Select Your Plan",
        ["Silver - $19/month", "Gold - $49/month", "Platinum - $99/month"]
    )

    package_name = package.split(" - ")[0]

    # ----- Package Details added -----
    if package_name == "Silver":
        st.info("""
        🥈 **Silver Package - $19/month**

        - ✅ Basic Forecasting Tools  
        - 📉 Limited Chart Access  
        - 📩 Email Support Only  
        - 🔄 Weekly Market Insights  
        - 🛡️ Access to Educational Content
        """)
    elif package_name == "Gold":
        st.success("""
        🥇 **Gold Package - $49/month**

        - ✅ All Silver Features  
        - 📊 Advanced Forecasting Models  
        - 📈 Full Access to All Charts & Reports  
        - 🕒 Daily Market Signals  
        - ✉️ Priority Email Support  
        - 💾 Downloadable Reports & Data  
        - 📚 Premium Learning Resources
        """)
    elif package_name == "Platinum":
        st.warning("""
        💎 **Platinum Package - $99/month**

        - ✅ All Gold Features  
        - 🧠 1-on-1 Personal Consultation (Monthly)  
        - 📱 Dedicated WhatsApp Support  
        - 🧪 Early Access to Beta Features  
        - 🔔 Real-Time Signal Alerts  
        - 🛠️ Custom Forecasting Tool Access  
        - 🎯 Portfolio Review & Strategy Guidance
        """)

    # ----- Signup Form with package selection-----
    st.markdown("---")
    st.subheader("👤 Fill Your Signup Details")

    name = st.text_input("Full Name")
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Create Account"):
        if not name or not email or not password:
            st.error("⚠️ All fields are required.")
            return

        users = load_users()
        if email in users:
            st.error("🚫 This email is already registered.")
            return

        # Save user credentials
        users[email] = password
        save_users(users)

        # Save user profile
        profiles = load_profiles()
        profiles[email] = {
            "name": name,
            "package": package_name
        }
        save_profiles(profiles)

        st.success(f"🎉 Account created for {name} with **{package_name}** package.")
        st.session_state["page"] = "login"
        st.rerun()
