import streamlit as st
import numpy as np

st.title("Danielle's recipes")

st.markdown(
    """ 
    Probeer deze lekkere recepten door erop te klikken.
    """
)

col1, col2 = st.columns(2)

with col1:
    st.page_link("Linzen curry.py", label="Linzen curry")
with col2:
    st.page_link("Blackbean taco's.py", label="black bean taco's")

