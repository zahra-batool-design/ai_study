import streamlit as st
from pathlib import Path

# ===== PAGE CONFIG =====
st.set_page_config(
    page_title="AI Study Planner",
    layout="wide"
)

# ===== SAFE BASE PATH (IMPORTANT FIX) =====
BASE_DIR = Path(__file__).resolve().parent.parent
logo_path = BASE_DIR / "assets" / "logo.png"

# ===== LOGO DISPLAY =====
st.image(str(logo_path), width=150)

# ===== UI CONTENT =====
st.title("AI Smart Study Planner 🚀")
st.subheader("Your Intelligent AI-Based Learning Assistant")

st.markdown("---")

st.write("Welcome to your dashboard. Manage subjects, view analytics, and generate AI study plans.")