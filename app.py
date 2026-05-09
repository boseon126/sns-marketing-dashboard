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
    st.header("Add New Campaign")
    campaign = st.text_input("Campaign Name")
    platform = st.selectbox("Platform", ["Instagram", "TikTok", "YouTube"])
    budget = st.number_input("Budget", min_value=0, value=1000)
    followers = st.number_input("Followers", min_value=0, value=1000)
    likes = st.number_input("Likes", min_value=0, value=100)
    shares = st.number_input("Shares", min_value=0, value=50)
    comments = st.number_input("Comments", min_value=0, value=20)
    if st.button("Add Campaign"):
        new_row = {"Campaign": campaign, "Platform": platform, "Budget": budget, "Followers": followers, "Likes": likes, "Shares": shares, "Comments": comments}
        st.session_state.campaigns = pd.concat([st.session_state.campaigns, pd.DataFrame([new_row])], ignore_index=True)
        st.success("Campaign added!")

df = st.session_state.campaigns
df["Engagement Rate"] = ((df["Likes"] + df["Shares"] + df["Comments"]) / df["Followers"] * 100).round(2)
df["ROI"] = ((df["Likes"] * 0.5 - df["Budget"]) / df["Budget"] * 100).round(2)

col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Total Campaigns", len(df))
with col2:
    st.metric("Avg Engagement Rate", f"{df['Engagement Rate'].mean():.2f}%")
with col3:
    st.metric("Avg ROI", f"{df['ROI'].mean():.2f}%")

st.subheader("Campaign Data")
st.dataframe(df, use_container_width=True)

col1, col2 = st.columns(2)
with col1:
    fig1 = px.bar(df, x="Campaign", y="Engagement Rate", color="Platform", title="Engagement Rate by Campaign")
    st.plotly_chart(fig1, use_container_width=True)
with col2:
    fig2 = px.pie(df, names="Platform", title="Platform Distribution")
    st.plotly_chart(fig2, use_container_width=True)

fig3 = px.bar(df, x="Campaign", y="ROI", color="ROI", title="ROI by Campaign", color_continuous_scale=["red", "green"])
st.plotly_chart(fig3, use_container_width=True)
