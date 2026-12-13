import streamlit as st
import time

l, r = st.columns(2)
l.metric("Logged in",11)
r.metric("Logged out",1)

st.sidebar.selectbox("Region", ["UK", "EU", "US"])

@st.cache_data
def slow_square(n):
    time.sleep(2)   
    return n * n

num = st.number_input("Pick a number", value=4, step=1)

start = time.time()
result = slow_square(num)
elapsed = time.time() - start

st.write(f"{num} squared = {result}")
st.write(f"Took {elapsed:.2f}s")