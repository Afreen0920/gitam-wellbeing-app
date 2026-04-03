import streamlit as st
import pandas as pd
import datetime
import os

# ------------------ PAGE CONFIG ------------------
st.set_page_config(page_title="GITAM Well-being Platform", layout="wide")

# ------------------ PREMIUM UI STYLING ------------------
st.markdown("""
<style>

/* GLOBAL FONT */
html, body, [class*="css"]  {
    font-size: 20px;
    font-family: 'Segoe UI', sans-serif;
    color: black;
}

/* BACKGROUND */
body {
    background-color: white;
}

/* MAIN CONTAINER */
.block-container {
    padding: 2rem 4rem;
}

/* SIDEBAR */
section[data-testid="stSidebar"] {
    background-color: #0F766E;
    color: white;
}

/* SIDEBAR TEXT */
section[data-testid="stSidebar"] * {
    color: white !important;
}

/* SIDEBAR BUTTONS */
.stSidebar button {
    background-color: transparent;
    color: white;
    border-radius: 8px;
    border: none;
    padding: 12px;
    font-size: 15px;
    text-align: left;
    transition: 0.3s;
}

.stSidebar button:hover {
    background-color: #115E59;
    transform: translateX(5px);
}

/* HEADINGS */
h1 {
    font-size: 30px !important;
    font-weight: 600;
    color: #0F172A;
}

h2 {
    font-size: 24px !important;
    color: #0F172A;
}

h3 {
    font-size: 18px !important;
    color: #1E293B;
}

/* TEXT */
p {
    font-size: 15px;
    color: #334155;   /* brighter text */
}

/* CARDS */
.card {
    padding: 22px;
    border-radius: 14px;
    background: #FFFFFF;
    margin-bottom: 18px;
    transition: 0.3s;
    box-shadow: 0 4px 12px rgba(0,0,0,0.08);
}

.card:hover {
    transform: translateY(-4px);
    box-shadow: 0 8px 20px rgba(0,0,0,0.12);
}

/* BUTTON */
.stButton>button {
    border-radius: 8px;
    background-color: #0F766E;
    color: white;
    font-size: 15px;
    padding: 8px 12px;
    transition: 0.3s;
}

.stButton>button:hover {
    background-color: #0D9488;
    transform: scale(1.03);
}

/* INPUT */
input {
    border-radius: 6px !important;
    font-size: 14px !important;
}

/* DIVIDER */
hr {
    border: 1px solid #E2E8F0;
}

</style>
""", unsafe_allow_html=True)

# ------------------ AUTH ------------------
def is_valid_gitam_email(email):
    return email.endswith("@gitam.in") or email.endswith("@gitam.edu")

def load_users():
    if os.path.exists("users.csv"):
        return pd.read_csv("users.csv")
    else:
        return pd.DataFrame(columns=["name","phone","role","branch","email","password"])

def login_user(email, password):
    df = load_users()
    user = df[(df["email"] == email) & (df["password"] == password)]
    if not user.empty:
        return user.iloc[0]
    return None

# ------------------ SESSION ------------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# ================= LOGIN =================
if not st.session_state.logged_in:

    st.markdown("<h1 style='text-align:center;'>GITAM Well-being Platform</h1>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1,2,1])

    with col2:
        tab1, tab2 = st.tabs(["Login", "Sign Up"])

        # LOGIN
        with tab1:
            email = st.text_input("GITAM Email", key="login_email")
            password = st.text_input("Password", type="password", key="login_pass")

            if st.button("Login", use_container_width=True):
                if not is_valid_gitam_email(email):
                    st.error("Only GITAM emails allowed")
                else:
                    user = login_user(email, password)
                    if user is not None:
                        st.session_state.logged_in = True
                        st.session_state.user = user.to_dict()
                        st.rerun()
                    else:
                        st.error("Invalid credentials")

        # SIGNUP
        with tab2:
            name = st.text_input("Full Name", key="signup_name")
            phone = st.text_input("Phone Number", key="signup_phone")
            role = st.selectbox("Role", ["Student", "Faculty"], key="signup_role")
            branch = st.text_input("Branch", key="signup_branch")
            email = st.text_input("GITAM Email", key="signup_email")
            password = st.text_input("Password", type="password", key="signup_pass")

            if st.button("Sign Up", use_container_width=True):

                if not is_valid_gitam_email(email):
                    st.error("Only @gitam emails allowed")

                elif not (name and phone and branch and email and password):
                    st.warning("Fill all fields")

                else:
                    df = load_users()

                    if email in df["email"].values:
                        st.error("User already exists")
                    else:
                        new_user = pd.DataFrame([[name, phone, role, branch, email, password]],
                                                columns=["name","phone","role","branch","email","password"])
                        df = pd.concat([df, new_user], ignore_index=True)
                        df.to_csv("users.csv", index=False)

                        st.success("Account created successfully")

# ================= MAIN APP =================
else:

    user = st.session_state.user

    # ---------- SIDEBAR ----------
    st.sidebar.markdown("""
    <h2 style='text-align:center;'>GITAM</h2>
    <p style='text-align:center;'>Well-being Platform</p>
    <hr>
    """, unsafe_allow_html=True)

    st.sidebar.write(f"Welcome, **{user['name']}**")

    if "menu" not in st.session_state:
        st.session_state.menu = "Dashboard"

    if st.sidebar.button("Dashboard", use_container_width=True):
        st.session_state.menu = "Dashboard"

    if st.sidebar.button("Mood Tracker", use_container_width=True):
        st.session_state.menu = "Mood Tracker"

    if st.sidebar.button("AI Support", use_container_width=True):
        st.session_state.menu = "AI Support"

    if st.sidebar.button("Study Planner", use_container_width=True):
        st.session_state.menu = "Study Planner"

    if st.sidebar.button("Faculty Wellness", use_container_width=True):
        st.session_state.menu = "Faculty Wellness"

    if st.sidebar.button("Analytics", use_container_width=True):
        st.session_state.menu = "Analytics"

    menu = st.session_state.menu

    # ---------- DASHBOARD ----------
    if menu == "Dashboard":

        st.markdown(f"""
        <h1>Welcome, {user['name']}</h1>
        <p>Manage your mental health, reduce stress, and improve productivity.</p>
        """, unsafe_allow_html=True)

        st.markdown("---")

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("<div class='card'><h3>Mood Tracking</h3><p>Track emotions daily</p></div>", unsafe_allow_html=True)
            st.markdown("<div class='card'><h3>AI Support</h3><p>Instant guidance</p></div>", unsafe_allow_html=True)

        with col2:
            st.markdown("<div class='card'><h3>Study Planner</h3><p>Plan efficiently</p></div>", unsafe_allow_html=True)
            st.markdown("<div class='card'><h3>Faculty Wellness</h3><p>Balance workload</p></div>", unsafe_allow_html=True)

    # ---------- MOOD ----------
    elif menu == "Mood Tracker":

        st.title("Mood Tracker")

        mood = st.selectbox("How are you feeling?", [
            "Very Happy", "Happy", "Neutral",
            "Stressed", "Anxious", "Sad", "Very Sad"
        ])

        if st.button("Submit Mood"):

            messages = {
                "Very Happy": "Keep spreading positivity.",
                "Happy": "Maintain your good habits.",
                "Neutral": "Try something enjoyable today.",
                "Stressed": "Take a short break and relax.",
                "Anxious": "Focus on slow breathing.",
                "Sad": "Reach out to someone.",
                "Very Sad": "Consider professional support."
            }

            st.success(messages[mood])
            st.balloons()

    # ---------- AI SUPPORT ----------
    elif menu == "AI Support":

        st.title("AI Support")

        text = st.text_area("Describe your situation")

        if st.button("Get Help"):

            if "stress" in text.lower():
                st.info("Break work into smaller steps.")
            elif "sad" in text.lower():
                st.info("Talk to someone you trust.")
            else:
                st.info("Stay consistent and positive.")

    # ---------- STUDY ----------
    elif menu == "Study Planner":

        st.title("Study Planner")

        subject = st.text_input("Subject")
        hours = st.slider("Total Hours", 1, 50)
        days = st.slider("Days Left", 1, 10)

        if st.button("Generate Plan"):

            daily = round(hours / days, 2)

            st.write(f"Study {subject} for {daily} hrs/day")

            st.markdown("### Suggested Plan")

            for i in range(days):
                st.write(f"Day {i+1}: 25 min study + 5 min break cycles")

    # ---------- FACULTY ----------
    elif menu == "Faculty Wellness":

        st.title("Faculty Wellness")

        workload = st.slider("Workload Hours", 20, 80)
        stress = st.selectbox("Stress Level", ["Low","Moderate","High"])

        if stress == "High" or workload > 60:
            st.warning("Reduce workload and take breaks")
        else:
            st.success("You are managing well")

    # ---------- ANALYTICS ----------
    elif menu == "Analytics":

        st.title("Analytics")

        st.info("Analytics will improve as data grows")

    # ---------- LOGOUT ----------
    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()