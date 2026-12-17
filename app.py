import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Pavan Goud | Portfolio",
    page_icon="👨‍💻",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
.stApp {
    margin: 0;
    padding: 0;
}

.block-container {
    padding: 0 !important;
    max-width: 100% !important;
}

iframe {
    width: 100% !important;
    height: 100vh !important;
    border: none !important;
}

header[data-testid="stHeader"] {
    display: none;
}
</style>
""", unsafe_allow_html=True)

components.iframe(
    "https://pavangoudchinthala.github.io/PavanGoud_Portfolio/",
    height=1000,
    scrolling=True
)
