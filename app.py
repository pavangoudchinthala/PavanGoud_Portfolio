import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Pavan Goud | Portfolio",
    page_icon="👨‍💻",
    layout="wide",
    initial_sidebar_state="collapsed"
)

components.iframe(
    "https://pavangoudchinthala.github.io/PavanGoud_Portfolio/",
    height=1000,
    scrolling=True
)
