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
html, body {
    margin: 0 !important;
    padding: 0 !important;
    overflow: hidden !important;
}

.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"] {
    height: 100dvh !important;
    overflow: hidden !important;
}

.block-container {
    padding: 0 !important;
    margin: 0 !important;
    max-width: 100% !important;
}

iframe {
    position: fixed !important;
    top: 0 !important;
    left: 0 !important;
    width: 100vw !important;
    height: 100dvh !important;
    border: none !important;
}

header[data-testid="stHeader"] {
    display: none !important;
}

footer {
    display: none !important;
}
</style>
""", unsafe_allow_html=True)

components.iframe(
    "https://pavangoudchinthala.github.io/PavanGoud_Portfolio/?v=20261218_7",
    height=1000,
    scrolling=True
)
