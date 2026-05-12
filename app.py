import streamlit as st
from deep_translator import GoogleTranslator

# App title
st.title("🌐 Language Translation Tool")

# Input text
text = st.text_area("Enter text to translate")

# Language options
languages = {
    "English": "en",
    "Hindi": "hi",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Telugu": "te",
    "Tamil": "ta"
}

# Source language
source_lang = st.selectbox(
    "Select Source Language",
    list(languages.keys())
)

# Target language
target_lang = st.selectbox(
    "Select Target Language",
    list(languages.keys())
)

# Translate button
if st.button("Translate"):

    if text.strip() == "":
        st.warning("Please enter text")

    else:
        translated = GoogleTranslator(
            source=languages[source_lang],
            target=languages[target_lang]
        ).translate(text)

        st.success("Translation Completed ✅")

        st.text_area(
            "Translated Text",
            translated,
            height=150
        )