import streamlit as st
from streamlit_option_menu import option_menu
import importlib
import json

# ---------------------------
# Load Users from JSON
def load_users():
    with open("users.json", "r") as file:
        return json.load(file)

# ---------------------------
# Login Function
def login():
    st.set_page_config(page_title="Login", layout="centered")
    st.title("🔐 Login")

    users = load_users()

    username = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if username in users and users[username] == password:
            st.session_state["authenticated"] = True
            st.session_state["username"] = username
            st.session_state["current_page"] = "Home"
            st.success("Login successful!")
            st.rerun()
        else:
            st.error("Invalid email or password")

    st.markdown("---")
    if st.button("Don't have an account? Sign Up"):
        st.session_state["page"] = "signup"
        st.rerun()

# ---------------------------
# Main App
def run_app():
    st.set_page_config(layout='wide', initial_sidebar_state='collapsed',
                       page_icon="bar-chart", page_title="Forex Predictions")

    if "current_page" not in st.session_state:
        st.session_state["current_page"] = "Home"

    # Menu
    pages = ["Home", "Gold", "Oil", 'Corelation', 'About Us', 'Contact Us']
    selected = option_menu(
        None, pages,
        icons=['house', 'coin', 'droplet', 'diagram-2', 'person-workspace', 'pen-fill'],
        menu_icon="cast",
        default_index=pages.index(st.session_state["current_page"]),
        orientation="horizontal",
        styles={
            "container": {"padding": "0!important", "background-color": "black"},
            "icon": {"color": "white", "font-size": "20px"},
            "nav-link": {"font-size": "20px", "text-align": "left", "margin": "0px",
                         "--hover-color": "blue", "font-family": "'Bruno Ace SC', cursive"},
            "nav-link-selected": {"background-color": "red"},
        }
    )
    st.session_state["current_page"] = selected

    # FX Widget
    fx_widget = """
    <div style="position: relative; width: 100%; height: 85px;">
        <iframe 
            src="https://fxpricing.com/fx-widget/ticker-tape-widget.php?id=1,2,3,5,14,20&border=show&speed=50&click_target=blank&theme=dark&tm-cr=212529&hr-cr=FFFFFF13&by-cr=28A745&sl-cr=DC3545&flags=circle&d_mode=compact-name&column=ask,bid,spread&lang=en&font=Arial, sans-serif" 
            width="100%" 
            height="85" 
            style="border: unset;" 
            frameborder="0"
        ></iframe>
        <div style="position: absolute;top: 0;left: 0;width: 100%;height: 100%;z-index: 10;background: transparent;pointer-events: all;"></div>
    </div>
    """
    st.write(fx_widget, unsafe_allow_html=True)

    module_map = {
        "Home": "home",
        "Gold": "gold2",
        "Oil": "oil2",
        "Corelation": "corelation",
        "About Us": "about_us",
        "Contact Us": "contact_us",
    }

    module_name = module_map.get(selected)
    if module_name:
        try:
            module = importlib.import_module(module_name)
            module.display()
        except Exception as e:
            st.error(f"Failed to load {selected} page: {e}")

    st.markdown("""
        <style>
            .footer {
                background-color: black;
                text-align: center;
                padding: 10px;
                border: 2px solid red;
            }
        </style>
        <div class="footer">
            <p>© 2025 All rights reserved</p>
            <p style="font-family: 'Bruno Ace SC', cursive;">Made with ❤️ by Muhammad Hamza</p>
        </div>
    """, unsafe_allow_html=True)

    if st.sidebar.button("Logout"):
        for key in ["authenticated", "username", "current_page"]:
            st.session_state.pop(key, None)
        st.rerun()

# ---------------------------
# Entry Point
if st.session_state.get("page") == "signup":
    import signup
    signup.display()
elif "authenticated" not in st.session_state:
    login()
elif st.session_state["authenticated"]:
    run_app()
