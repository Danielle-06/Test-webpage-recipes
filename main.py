import streamlit as st

def page2():
    st.title("Second page")

pg = st.navigation([
    st.Page("Landing page.py", title="Landing page", icon="🔥"),
    st.Page("Blackbean taco's.py", title="Blackbean taco's", icon="🔥"),
    st.Page("Linzen curry.py", title="Linzen curry", icon=":material/favorite:"),
    st.Page(
        "https://docs.streamlit.io",
        title="Streamlit Docs",
        icon=":material/open_in_new:"
    ),
])
pg.run()