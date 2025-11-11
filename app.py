import streamlit as st
import pandas as pd
import numpy as np

st.sidebar.title("Sidebar")
st.sidebar.slider("Adjust slider", 0, 100)

st.header("this is a header")
st.title("this is title")
st.sidebar.title("sidebar")
st.write("This can be used in multiple occassion")

name = st.text_input("Enter your name:")
if name:
    st.write(f"Hello, {name}!")