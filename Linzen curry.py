import streamlit as st
import numpy as np

st.title("Danielle's recipes")
st.header("Black bean taco's")

st.markdown(
    """ 
    Probeer deze lekkere linzen curry met wat rijst
    """
)

array = np.array([100, 1, 100, 1, 0.25, 2, 200, 25, 5, 15])
col1, col2, col3 = st.columns(3)

with col1:
    if st.button("2 x"):
        array = array * 2
with col2:
    if st.button("1 x"):
        array = array
with col3:
    if st.button("0.5 x"):
        array = array * 0.5
st.header("Ingredienten:")
st.subheader("Tacos:")
st.checkbox(f"{array[0]} g droge linzen")
st.checkbox(f"{array[1]} el patak curry pasta")
st.checkbox(f"{array[2]} ml koksmelk")
st.checkbox(f"{array[3]} rode uien")
st.checkbox(f"{array[4]} bloemkool")
st.checkbox(f"{array[5]} tomaten")
st.checkbox(f"{array[6]} g witte rijst")



st.markdown(
    """ 
Kook de linzen totdat ze beetgaar zijn. 

Snipper een ui. Snijd de wortelen en de tomaten in blokjes van 1 cm. Snijd de bloemkool in kleine roosjes.

Bak de uien en de wortelen op op een hoog vuur. Voeg na 5 minuten de kruidenpasta mee en laat kort meebakken. Voeg de bloemkool en tomaten toe. En bak 5 minuut mee.

Kook de rijst volgens de verpakking.

Voeg de kokosmelk en de linzen toe en laat doorkoken totdat alles beetgaar en lekker is

    """
)