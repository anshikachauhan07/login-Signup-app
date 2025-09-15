import streamlit as st

st.set_page_config(page_title="Login & Signup", layout="centered")

# ---- Custom CSS ----
st.markdown("""
<style>
.card {
    background: #1e1e1e;
    padding: 24px;  
    border-radius: 12px;
    box-shadow: 0 10px 30px rgba(0,0,0,0.4);
    max-width: 480px;
    margin: 40px auto;
    color: white;
}
.title {
    text-align: center;
    margin-bottom: 10px;
    font-size: 26px;
}
</style>
""", unsafe_allow_html=True)

# st.markdown('<div class="card">', unsafe_allow_html=True)
st.markdown('<h2 class="title">🔐 Login / Signup</h2>', unsafe_allow_html=True)

# Tabs
login_tab, signup_tab = st.tabs(["Login", "Signup"])

# ---- Signup Tab ----
with signup_tab:
    st.subheader("Sign Up")
    signup_method = st.radio("Sign up with", ["Email", "Phone"], key="signup_method")

    with st.form("signup_form", clear_on_submit=True):
        email, phone = None, None

        if signup_method == "Email":
            email = st.text_input("Email")
        else:
            phone = st.text_input("Phone Number")

        password = st.text_input("Password", type="password")
        confirm_password = st.text_input("Confirm Password", type="password")
        aadhaar = st.text_input("Aadhaar Number (last 4 digits)")

        signup_btn = st.form_submit_button("Sign Up")

        if signup_btn:
            errors = []
            if signup_method == "Email" and (not email or "@" not in email):
                errors.append("Enter a valid email.")
            if signup_method == "Phone" and (not phone or not phone.isdigit() or len(phone) != 10):
                errors.append("Enter a valid 10-digit phone number.")
            if len(password) < 8:
                errors.append("Password must be at least 8 characters.")
            if password != confirm_password:
                errors.append("Passwords do not match.")
            if not aadhaar.isdigit() or len(aadhaar) != 4:
                errors.append("Aadhaar must be exactly 4 digits (last 4).")

            if errors:
                for e in errors:
                    st.error(e)
            else:
                masked_aadhaar = "*"*8 + aadhaar[-4:]
                if signup_method == "Email":
                    st.success(f"✅ Signup Successful with Email: {email}\nAadhaar: {masked_aadhaar}")
                else:
                    st.success(f"✅ Signup Successful with Phone: {phone}\nAadhaar: {masked_aadhaar}")

# ---- Login Tab ----
with login_tab:
    st.subheader("Login")
    login_method = st.radio("Login with", ["Email", "Phone"], key="login_method")

    with st.form("login_form", clear_on_submit=True):
        email, phone = None, None

        if login_method == "Email":
            email = st.text_input("Enter your Email")
        else:
            phone = st.text_input("Enter your Phone Number")

        password = st.text_input("Password", type="password")
        login_submit = st.form_submit_button("Login")

        if login_submit:
            if login_method == "Email" and email and len(password) >= 8:
                st.success(f"🎉 Logged in with Email: {email}")
            elif login_method == "Phone" and phone and len(password) >= 8:
                st.success(f"🎉 Logged in with Phone: {phone}")
            else:
                st.error("❌ Invalid credentials or missing fields.")

st.markdown('</div>', unsafe_allow_html=True)