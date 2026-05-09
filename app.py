import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="SNS Marketing Analytics", layout="wide")
st.title("📱 SNS Marketing Analytics")
st.write("Track and analyze your social media campaigns!")

if "campaigns" not in st.session_state:
    st.session_state.campaigns = pd.DataFrame([
        {"Campaign": "Summer Sale", "Platform": "Instagram", "Budget": 1000, "Followers": 5000, "Likes": 3000, "Shares": 500, "Comments": 200},
        {"Campaign": "New Launch", "Platform": "TikTok", "Budget": 2000, "Followers": 10000, "Likes": 8000, "Shares": 1200, "Comments": 600},
        {"Campaign": "Brand Awareness", "Platform": "YouTube", "Budget": 3000, "Followers": 20000, "Likes": 15000, "Shares": 2000, "Comments": 1000},
    ])

with st.sidebar:
    st.header("➕ Add New Campaign")
    campaign = st.text_input("Campaign Name")
    platform = st.selectbox("Platform", ["Instagram", "TikTok", "YouTube"])
    budget = st.number_input("Budget ($)", min_value=0, value=10
