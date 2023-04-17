import streamlit as st
st.markdown("<h1>user registration</h1",unsafe_allow_html=True)
form=st.form("form 1")
form.text_input("first name")
form.form_submit_button("submit")
st.sidebar.write("hello this is my side bar")