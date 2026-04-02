import streamlit as st
import pandas as pd
import datetime
import os

# ------------------ PAGE CONFIG ------------------
st.set_page_config(page_title="GITAM Well-being Platform", layout="wide")

# ------------------ UI STYLING ------------------
st.markdown("""
<style>
.block-container {
    padding-top: 2rem;
    padding-left: 4rem;
    padding-right: 4rem;
}
.card {
    padding: 20px;
    border-radius: 12px;
    background-color: #1E293B;
    margin-bottom: 15px;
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
    st.sidebar.markdown(f"""
    <h2 style='text-align:center;'>GITAM</h2>
    <p style='text-align:center;'>Well-being Platform</p>
    <hr>
    """, unsafe_allow_html=True)

    st.sidebar.write(f"Welcome, **{user['name']}**")

    menu = st.sidebar.radio("Navigation", [
        "Dashboard",
        "Mood Tracker",
        "AI Support",
        "Study Planner",
        "Faculty Wellness",
        "Analytics"
    ])

    # ---------- DASHBOARD ----------
    if menu == "Dashboard":

        st.markdown(f"""
        <h1>Welcome, {user['name']}</h1>
        <p style='color:gray;'>This platform helps you manage stress, track mental health, and improve productivity.</p>
        """, unsafe_allow_html=True)

        st.markdown("---")

        st.markdown("### What this platform offers")

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("<div class='card'><b>Mood Tracking</b><br>Track emotional health daily</div>", unsafe_allow_html=True)
            st.markdown("<div class='card'><b>AI Support</b><br>Instant emotional guidance</div>", unsafe_allow_html=True)

        with col2:
            st.markdown("<div class='card'><b>Study Planning</b><br>Reduce academic stress</div>", unsafe_allow_html=True)
            st.markdown("<div class='card'><b>Faculty Wellness</b><br>Balance workload effectively</div>", unsafe_allow_html=True)

    # ---------- MOOD TRACKER ----------
    elif menu == "Mood Tracker":

        st.title("Mood Tracker")

        mood = st.selectbox("How are you feeling today?", [
            "Very Happy", "Happy", "Neutral",
            "Stressed", "Anxious", "Sad", "Very Sad"
        ])

        if st.button("Submit Mood"):

            messages = {
                "Very Happy": "Keep spreading positivity.",
                "Happy": "Stay consistent with your good habits.",
                "Neutral": "Try doing something you enjoy today.",
                "Stressed": "Take a short break and breathe deeply.",
                "Anxious": "Focus on slow breathing and grounding.",
                "Sad": "Talk to someone you trust.",
                "Very Sad": "Consider seeking professional support."
            }

            st.success(messages[mood])

    # ---------- AI SUPPORT ----------
    elif menu == "AI Support":

        st.title("AI Support")

        text = st.text_area("Talk about your situation")

        if st.button("Get Help"):

            if "stress" in text.lower():
                st.info("Break tasks into smaller steps.")
            elif "sad" in text.lower():
                st.info("Reach out to someone close.")
            else:
                st.info("Focus on positive small actions.")

    # ---------- STUDY PLANNER ----------
    elif menu == "Study Planner":

        st.title("Study Planner")

        subject = st.text_input("Subject")
        hours = st.slider("Total hours", 1, 50)
        days = st.slider("Days left", 1, 10)

        if st.button("Generate Plan"):

            daily = round(hours/days, 2)

            st.write(f"Study {subject} for {daily} hrs/day")

            st.markdown("### Suggested Schedule")
            for i in range(days):
                st.write(f"Day {i+1}: 25 min study + 5 min break cycles")

    # ---------- FACULTY ----------
    elif menu == "Faculty Wellness":

        st.title("Faculty Wellness")

        workload = st.slider("Workload hours", 20, 80)
        stress = st.selectbox("Stress level", ["Low","Moderate","High"])

        if stress == "High" or workload > 60:
            st.warning("Reduce workload and take breaks")
        else:
            st.success("You are managing well")

    # ---------- ANALYTICS ----------
    elif menu == "Analytics":

        st.title("Analytics")

        st.info("Analytics will be available as data grows")

    # ---------- LOGOUT ----------
    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()