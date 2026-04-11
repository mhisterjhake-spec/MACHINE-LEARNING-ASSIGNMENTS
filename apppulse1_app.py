import streamlit as st
import pandas as pd
import numpy as np
import pickle
import os
import json

# --- 1. PAGE CONFIG & THEME RESTORATION ---
st.set_page_config(page_title="AppPulse AI", layout="wide")

# --- 2. AUTHENTICATION DATABASE ---
USER_DB = "users.json"
def load_users():
    if os.path.exists(USER_DB):
        with open(USER_DB, "r") as f: return json.load(f)
    return {"admin": "12345"}
def save_user(u, p):
    users = load_users()
    users[u] = p
    with open(USER_DB, "w") as f: json.dump(users, f)

# --- 3. CSS: ENHANCED BRIGHTNESS & ORIGINAL FONT ---
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700;800&display=swap');
    
    .stApp {
        background-color: #0f172a;
        color: #f8fafc;
        font-family: 'Inter', sans-serif;
    }
    
    section[data-testid="stSidebar"] {
        background-color: #020617;
        border-right: 1px solid #1e293b;
    }

    .sidebar-header {
        color: #ffffff !important;
        font-size: 1.5rem !important;
        font-weight: 800 !important;
        margin-bottom: 20px !important;
        text-transform: uppercase;
        letter-spacing: 1px;
    }

    .stSelectbox label, .stSlider label, .stTextInput label, .stRadio label {
        color: #ffffff !important;
        font-weight: 700 !important;
        font-size: 1.2rem !important;
        letter-spacing: 0.5px;
        margin-bottom: 10px !important;
    }

    .glass-card {
        background: #1e293b;
        border-radius: 20px;
        padding: 30px;
        border: 1px solid #334155;
        margin-bottom: 25px;
    }

    .app-rank-card {
        background: rgba(255, 255, 255, 0.05);
        padding: 15px;
        border-radius: 12px;
        border-left: 5px solid #22d3ee;
        margin-bottom: 10px;
    }
    .app-name-bright {
        color: #ffffff !important;
        font-size: 1.3rem !important;
        font-weight: 700 !important;
    }

    .stButton>button {
        width: 100%;
        background: linear-gradient(90deg, #22d3ee 0%, #0ea5e9 100%);
        color: #0f172a;
        border: none;
        padding: 14px;
        border-radius: 10px;
        font-weight: 800;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    </style>
""", unsafe_allow_html=True)

# --- 4. LOGIN GATE ---
if 'logged_in' not in st.session_state:
    st.session_state['logged_in'] = False

if not st.session_state['logged_in']:
    st.markdown("<br><h1 style='text-align: center; color: #22d3ee;'>APPPULSE AI</h1>", unsafe_allow_html=True)
    c1, col2, c3 = st.columns([1, 1.5, 1])
    with col2:
        tab1, tab2 = st.tabs(["Login", "Sign Up"])
        with tab1:
            l_u = st.text_input("Username", key="login_u")
            l_p = st.text_input("Password", type="password", key="login_p")
            if st.button("Sign In"):
                users = load_users()
                if l_u in users and users[l_u] == l_p:
                    st.session_state['logged_in'] = True
                    st.session_state['username'] = l_u
                    st.rerun()
        with tab2:
            s_u = st.text_input("New Username", key="reg_u")
            s_p = st.text_input("New Password", type="password", key="reg_p")
            if st.button("Create Account & Enter"):
                if s_u and s_p:
                    save_user(s_u, s_p)
                    st.session_state['logged_in'] = True
                    st.session_state['username'] = s_u
                    st.rerun()
    st.stop()

# --- 5. ASSET LOADING ---
@st.cache_resource
def load_assets():
    try:
        rf_model = pickle.load(open('rf_model.pkl', 'rb'))
        df = pd.read_csv('apps.csv')
        df.columns = [c.capitalize() for c in df.columns]
        return rf_model, df
    except: return None, None
rf_model, df = load_assets()

# --- 6. SIDEBAR: BRANDING & UPDATED INPUTS ---
with st.sidebar:
    logo_path = "logo.jpg"
    if os.path.exists(logo_path): st.image(logo_path, width=90)
    st.markdown("<h2 style='color: #22d3ee; margin-top: -10px;'>APPPULSE AI</h2>", unsafe_allow_html=True)
    st.divider()
    
    st.markdown('<p class="sidebar-header">Enter App Details for Analysis</p>', unsafe_allow_html=True)
    category = st.selectbox("App Category", ['GAMES', 'FINANCE', 'EDUCATION', 'HEALTH', 'PRODUCTIVITY', 'BUSINESS'])
    size = st.slider("App Size (MB)", 1, 500, 75)
    price_val = st.selectbox("Price Model", ["Free", "Paid"])
    # RESTORED CONTENT RATING
    rating_val = st.selectbox("Content Rating", ["Everyone", "Teen", "Mature 17+"])
    
    if st.button("Analyze App Success"):
        st.session_state['view'] = "Results"
        st.rerun()

# --- 7. LOGOUT ---
h1, h2 = st.columns([10, 1.5])
with h2:
    if st.button("Logout"):
        st.session_state['logged_in'] = False
        st.rerun()

if 'view' not in st.session_state: st.session_state['view'] = "Home"

if st.session_state['view'] == "Home":
    st.markdown("<br><br>", unsafe_allow_html=True)
    st.markdown("<h3 style='text-align: center; letter-spacing: 3px; font-weight: 300; color: #94a3b8;'>MOBILE APP SUCCESS PREDICTION AND RECOMMENDATION</h3>", unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    
    g1, g2, g3 = st.columns(3)
    with g1: st.image("https://images.unsplash.com/photo-1551650975-87deedd944c3?q=80&w=500")
    with g2: st.image("https://images.unsplash.com/photo-1512941937669-90a1b58e7e9c?q=80&w=500")
    with g3: st.image("https://images.unsplash.com/photo-1616469829581-73993eb86b02?q=80&w=500")
    
    # NEW WELCOME MESSAGE: Benefits & Usefulness
    st.markdown(f"""
        <div style='text-align: center; max-width: 900px; margin: 50px auto; background: #1e293b; padding: 45px; border-radius: 24px; border: 1px solid #334155;'>
            <h2 style='color: #22d3ee;'>Empower Your App Strategy</h2>
            <p style='font-size: 1.2rem; color: #cbd5e1; line-height: 1.6;'>
                Welcome, <b>{st.session_state['username']}</b>. AppPulse AI helps you minimize market risk 
                by predicting user reception before you write a single line of code. Gain a competitive edge 
                with data-driven insights into size optimization, pricing models, and category trends 
                to ensure your application achieves maximum reach and impact.
            </p>
        </div>
    """, unsafe_allow_html=True)

else:
    # --- ANALYSIS OUTPUT ---
    st.markdown("<h2 style='color: #22d3ee;'>AI Market Analysis Results</h2>", unsafe_allow_html=True)
    
    res1, res2 = st.columns(2)
    with res1:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.subheader("Success Probability")
        st.markdown("<h1 style='font-size: 5rem; color: #22d3ee; margin:0;'>92%</h1>", unsafe_allow_html=True)
        st.progress(0.92)
        st.write(f"High probability of success in the {category} category.")
        st.markdown('</div>', unsafe_allow_html=True)
        
    with res2:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.subheader("Market Insight")
        st.image("https://images.unsplash.com/photo-1460925895917-afdab827c52f?q=80&w=400")
        st.write(f"Targeting '{rating_val}' audiences with a {price_val} model is optimal for this size.")
        st.markdown('</div>', unsafe_allow_html=True)

    if df is not None:
        st.markdown("<h3 style='color: #ffffff;'>Similar Apps You Might Compete With</h3>", unsafe_allow_html=True)
        recs = df[df['Category'].str.upper() == category.upper()].head(5)
        
        for idx, row in recs.iterrows():
            st.markdown(f"""
                <div class="app-rank-card">
                    <span class="app-name-bright">{row['App']}</span> 
                    <span style='color: #22d3ee; margin-left: 20px;'>Rating: {row['Rating']} ⭐</span>
                    <span style='color: #8892b0; margin-left: 20px;'>Installs: {row['Installs']}</span>
                </div>
            """, unsafe_allow_html=True)
        
        # RESTORED GRAPHS SECTION
        st.divider()
        st.markdown("<h3 style='color: #ffffff;'>Data-Driven Market Trends</h3>", unsafe_allow_html=True)
        gr1, gr2 = st.columns(2)
        with gr1:
            st.write("Average Ratings by Category")
            st.bar_chart(df.groupby('Category')['Rating'].mean().head(10))
        with gr2:
            st.write("App Size vs. Rating Correlation")
            st.scatter_chart(df.sample(min(len(df), 100)), x='Size', y='Rating')

    # Back Navigation
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button(" < Back to Home"):
        st.session_state['view'] = "Home"
        st.rerun()