import streamlit as st

# Title of App
st.title("Web Development Labs 03 & 04")

# Assignment Data
# TODO: Fill out your team number, section, and team members

st.header("CS 1301")
st.subheader("Team 55, Web Development - Section D/FAD")
st.subheader("Angel Otoo, Umar Salman")

# TODO (optional): Add a group photo to the images folder and show it here, for example:
# st.image("images/group_photo.jpg")
st.image("WebDevLabs3_4/images/technology.jpg", width=500, caption="Technology is the future")

# Introduction
# TODO: Write a quick description for all of your pages in this lab below, in the form:
#       1. **Page Name**: Description
#       2. **Page Name**: Description
#       3. **Page Name**: Description

st.write("""
Welcome to our Technology News app! You can navigate between the pages using the sidebar to the left. The following pages are:



1. Electricity Trends in USA: Change of 'Power Grid and Energy Production Manager'. News stations need to research certain statistics so added this page. Technology relies on energy production. So this information is relevant for people who intend on expanding the scope of their technology use. i.e. AI Data Centers, Electric Cars, etc. This page shows data from an external dataset, processed with our own Python code.
2. TechNewsBot: AI Chatbot that answers questions about technology news and trends. It uses a Pydantic AI Agent with instructions that fit our project's theme.
3. Agent: Z Agent helping you with electricity data and career recommendations!
""")
