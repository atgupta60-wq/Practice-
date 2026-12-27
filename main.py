import streamlit as st
import pandas as pd 
import time
st.set_page_config(
    page_title="Streamlit demo for new batch",
    page_icon=" ",
    layout="wide"
)
st.title("Streamlit intractive Demo")
st.write(
    "This application demonstrates different Streamlit's "
    "functions and interactive widgets"
)
st.header("Text and heading")
st.subheader("streamlit function")
st.write("this is created using **st.write().**")
st.text("this is created using **st.text().**")
st.caption("this is created using *st.caption().*")
st.markdown("this is markdown text")
st.divider()

st.header("Input widgets")

name = st.text_input("Enter your name", placeholder="Type your name here...")
message = st.text_area("Enter your feedback", placeholder="Type your message here...")
age = st.number_input(
    "Enter Your Age",
    min_value=1,
    max_value=100,
    value=1,
    step=5  
)

gender = st.radio(
    "select gender",
    ["male","Female","Other"]
)
city = st.selectbox(
    "select city",
    ["mumbai","Delhi","Pune","Banglore"]
)

skills = st.multiselect(
    "select your skill",
    ["Python","Sql","Excel","Power Bi","ML","Deep Learning"]
)

experience = st.slider(
    "Years of experience",
   min_value=0,
   max_value=20,
   value=1,
   steps=1  
)

dob = st.date_input("Select your date of birth")

meeting_time = st.time_input("select meeting time")

color = st.color_picker("choose a colour")
uploaded_file = st.file_uploader(
    "Upload a CSV or Excel file",
    type=["csv","py","xlsx"]
)
audio = st.audio_input("record your audio")
feedback = st.feedback("faces")
if st.button("submit"):
    st.balloons()

st.divider()
st.header("Button")
is st.button("submit Imformation")