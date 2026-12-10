import streamlit as st
import numpy as np

st.title("Danielle's recipes")
st.header("Black bean taco's")

st.markdown(
    """ 
    Probeer deze verukkelijke black bean taco's


    """
)

array = np.array([2, 20, 100, 120, 5,25, 1, 0.25, 25, 5, 15])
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
st.checkbox(f"{array[0]} medium tortillas")
st.checkbox(f"{array[1]} g walnuts")
st.checkbox(f"{array[2]} g mushrooms")
st.checkbox(f"{array[3]} g of cooked black beans")
st.checkbox(f"{array[4]} g of taco spices")
st.checkbox(f"{array[5]} g of salsa")
st.subheader("Toppings:")
st.checkbox(f"{array[6]} tomatoes")
st.checkbox(f"{array[7]} cucumber")
st.checkbox(f"{array[8]} g of salad")
st.checkbox(f"{array[9]} g Sambal oelek")
st.checkbox(f"{array[10]} g Pickeled jalapenoes")

st.markdown(
    """ 
Rooster de walnoten in een pan op middelhoog vuur.
Blitz in een foodprocessor de champigions walnoten en zwarte bonen samen tot een fijne pasta.
Bak de pasta in een pan op middelhoog vuur en voeg de salsa toe met de taco kruiden.
Verspreid de vulling over je tortilla's vouw ze dubbel en bak in een pan met wat olie. 
Snij gedurende het opbakken van de tortilla's de toppings.
Eetsmakelijk.
    """
)
