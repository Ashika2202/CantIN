import streamlit as st
import time

# ---------------- Session State ----------------
if "page" not in st.session_state:
    st.session_state.page = "intro"

if "users" not in st.session_state:
    st.session_state.users = {}

if "logged_in_user" not in st.session_state:
    st.session_state.logged_in_user = None

if "order_item" not in st.session_state:
    st.session_state.order_item = None


# ---------------- Functions ----------------
def go_to(page):
    st.session_state.page = page


def signup_user(name, email, phone, password, city, college):
    st.session_state.users[name] = {
        "email": email,
        "phone": phone,
        "password": password,
        "city": city,
        "college": college,
    }
    st.session_state.logged_in_user = name
    go_to("home")


def login_user(name, password):
    if name in st.session_state.users and st.session_state.users[name]["password"] == password:
        st.session_state.logged_in_user = name
        go_to("home")
    else:
        st.error("Invalid username or password")


def update_profile(name, phone, city, college):
    user = st.session_state.users[st.session_state.logged_in_user]
    user["phone"] = phone
    user["city"] = city
    user["college"] = college
    go_to("home")


# ---------------- Pages ----------------
def intro_page():
    st.markdown(
        """
        <h1 style='text-align:center; font-size:80px; filter:blur(8px); animation:clear 2s forwards;'>CANTIN</h1>
        <h3 style='text-align:center; animation:fadein 3s;'>Order food, save time</h3>
        <style>
        @keyframes clear { to { filter: blur(0); } }
        @keyframes fadein { from {opacity:0;} to {opacity:1;} }
        </style>
        """,
        unsafe_allow_html=True
    )
    # wait then redirect
    time.sleep(2)
    st.session_state.page = "signup"
    st.rerun()


def signup_page():
    st.markdown(
        "<h2 style='animation:slideleft 1s;'>Sign Up</h2>",
        unsafe_allow_html=True
    )
    st.markdown("""
    <style>
    @keyframes slideleft { from {transform:translateX(-100%);} to {transform:translateX(0);} }
    </style>
    """, unsafe_allow_html=True)

    name = st.text_input("Name")
    email = st.text_input("Email")
    phone = st.text_input("Phone No.")
    password = st.text_input("Password", type="password")
    city = st.text_input("City")
    college = st.text_input("College Name")

    if st.button("Sign Up"):
        if name and password:
            signup_user(name, email, phone, password, city, college)
        else:
            st.error("Please fill all fields")

    if st.button("Already have an account? Login"):
        go_to("login")


def login_page():
    st.markdown(
        "<h2 style='animation:slideright 1s;'>Login</h2>",
        unsafe_allow_html=True
    )
    st.markdown("""
    <style>
    @keyframes slideright { from {transform:translateX(100%);} to {transform:translateX(0);} }
    </style>
    """, unsafe_allow_html=True)

    name = st.text_input("Name")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        login_user(name, password)


def home_page():
    user = st.session_state.users[st.session_state.logged_in_user]
    st.markdown(
        f"<h1 style='animation:fadezoom 1s;'>{user['college']}</h1>",
        unsafe_allow_html=True
    )
    st.markdown("""
    <style>
    @keyframes fadezoom { from {opacity:0; transform:scale(0.8);} to {opacity:1; transform:scale(1);} }
    </style>
    """, unsafe_allow_html=True)

    if st.button("Profile"):
        go_to("profile")

    st.subheader("Menu")

    menu = {
        "Dosa": 30, "Puffs": 15, "Samosa": 10,
        "Egg Rice": 50, "Chicken Rice": 70, "Meals": 60,
        "Paneer Rice": 65, "Mushroom Rice": 65, "Veg Rice": 40,
        "Parotta": 20, "Chapathi": 25, "Biscuit": 10,
        "Tea": 10, "Coffee": 15, "Beverages": 20,
        "Milkshake": 40, "Fresh Juice": 35
    }

    for item, price in menu.items():
        st.markdown(
            f"<div style='animation:fadeinup 0.5s; margin-bottom:10px;'><b>{item}</b> - ₹{price}</div>",
            unsafe_allow_html=True
        )
        if st.button(f"Buy {item}", key=item):
            st.session_state.order_item = (item, price)
            go_to("payment")

    st.markdown("""
    <style>
    @keyframes fadeinup { from {opacity:0; transform:translateY(20px);} to {opacity:1; transform:translateY(0);} }
    </style>
    """, unsafe_allow_html=True)


def profile_page():
    st.markdown(
        "<h2 style='animation:bouncein 1s;'>Edit Profile</h2>",
        unsafe_allow_html=True
    )
    st.markdown("""
    <style>
    @keyframes bouncein {
      0% { transform: scale(0.5); opacity:0; }
      60% { transform: scale(1.1); opacity:1; }
      100% { transform: scale(1); }
    }
    </style>
    """, unsafe_allow_html=True)

    user = st.session_state.users[st.session_state.logged_in_user]
    name = st.session_state.logged_in_user
    phone = st.text_input("Phone", user["phone"])
    city = st.text_input("City", user["city"])
    college = st.text_input("College", user["college"])

    if st.button("Save & Continue"):
        update_profile(name, phone, city, college)


def payment_page():
    item, price = st.session_state.order_item
    st.markdown(
        f"<h2 style='animation:slideup 1s;'>Payment</h2><p>You selected <b>{item}</b> - ₹{price}</p>",
        unsafe_allow_html=True
    )
    st.markdown("""
    <style>
    @keyframes slideup { from {transform:translateY(50px); opacity:0;} to {transform:translateY(0); opacity:1;} }
    </style>
    """, unsafe_allow_html=True)

    option = st.radio("Choose Payment Method", ["GPay", "PhonePe", "PayTM", "Cash on Pickup"])
    st.write("Pickup Time: Within 15 minutes after order confirmation")

    if st.button("Confirm Order"):
        go_to("success")


def success_page():
    st.markdown(
        """
        <h1 style='text-align:center; font-size:60px; color:green; animation:pulse 1s infinite;'>✅ Order Successful!</h1>
        <style>
        @keyframes pulse {
          0% { transform: scale(1); }
          50% { transform: scale(1.1); }
          100% { transform: scale(1); }
        }
        </style>
        """,
        unsafe_allow_html=True
    )
    st.balloons()
    time.sleep(2)
    st.session_state.page = "home"
    st.rerun()


# ---------------- Page Router ----------------
if st.session_state.page == "intro":
    intro_page()
elif st.session_state.page == "signup":
    signup_page()
elif st.session_state.page == "login":
    login_page()
elif st.session_state.page == "home":
    home_page()
elif st.session_state.page == "profile":
    profile_page()
elif st.session_state.page == "payment":
    payment_page()
elif st.session_state.page == "success":
    success_page()

