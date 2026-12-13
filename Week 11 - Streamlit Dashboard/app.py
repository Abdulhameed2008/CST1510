import streamlit as st

st.title("Ops Console")
st.write("This app monitors real repository data.")

st.title("Widgets - text_input...")
name = st.text_input("Your Name: ")
age = st.slider("Enter your Age",0,100,0,1)

if st.button("Click"):
    st.write(f"Hello {name}")
    st.write(f"You are {age} years old!")

