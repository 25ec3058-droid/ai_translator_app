
import streamlit as st
import os


def load_css():

    file_path = os.path.join(
        os.path.dirname(__file__),
        "..",
        "style.css"
    )

    if os.path.exists(file_path):

        with open(file_path, "r") as f:

            st.markdown(
                f"<style>{f.read()}</style>",
                unsafe_allow_html=True
            )


load_css()
import streamlit as st

st.set_page_config(
    page_title="AI Translator Pro",
    page_icon="🌍",
    layout="wide"
)

st.title("🌍 AI Language Translator Pro")

st.markdown("""
### Welcome to AI Translator App

Use the sidebar to navigate:

- 🌍 Translator
- 📜 History
- 📊 Dashboard
- 👨‍💻 About
""")

st.info("Built by Shivam Soni 🚀")