# chatgpt task
# provide 2 options to user
# select dark or light theme
# let user selects dark or light theme, the theme and background changes

import streamlit as st
# Page Setup
# demonstrate some demo of an app
st.set_page_config(page_title="My Streamlit App - Una",
layout="wide")

# creating sidebar 
st.sidebar.title("Settings")

# Theme selector
theme = st.sidebar.radio("Theme", ["Light", "Dark"])

# Theme logic
if theme == "Light":
    page_bg = "#ffffff"
    page_font = "#000000"
    sidebar_bg = "#f0f0f0"
    sidebar_font = "#000000"
else:
    page_bg = "#1e1e1e"
    page_font = "#ffffff"
    sidebar_bg = "#2e2e2e"
    sidebar_font = "#ffffff"

# Apply CSS
css = f"""
<style>
/* Main page */
.stApp {{
    background-color: {page_bg} !important;
    color: {page_font} !important;
}}
.stApp h1, .stApp h2, .stApp h3, 
.stApp h4, .stApp h5, .stApp h6, 
.stApp p, .stApp span {{
    color: {page_font} !important;
}}

/* Sidebar */
.stSidebar {{
    background-color: {sidebar_bg} !important;
}}
.stSidebar h1, .stSidebar h2, .stSidebar h3,
.stSidebar h4, .stSidebar h5, .stSidebar h6,
.stSidebar p, .stSidebar span, .stSidebar label {{
    color: {sidebar_font} !important;
}}
</style>
"""

st.markdown(css, unsafe_allow_html=True)

# --- PAGE CONTENT ---
st.title("Full Theme Demo")
st.write(f"Current theme: *{theme}*")
st.write("Sidebar and main page now both follow theme!")