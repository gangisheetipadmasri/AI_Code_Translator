import streamlit as st
from translator import CodeTranslator

st.set_page_config(
    page_title="AI Code Translator",
    page_icon="💻",
    layout="wide"
)

st.title("💻 AI Code Translator")
st.write("Translate your code from one programming language to another using AI.")

# Supported programming languages
languages = [
    "Python",
    "Java",
    "C",
    "C++",
    "JavaScript",
    "PHP",
    "C#",
    "Go",
    "Ruby"
]

# Select source and target languages
col1, col2 = st.columns(2)

with col1:
    source_language = st.selectbox(
        "Select Source Language",
        languages
    )

with col2:
    target_language = st.selectbox(
        "Select Target Language",
        languages,
        index=1
    )

# Enter source code
st.subheader("Enter Your Code")

source_code = st.text_area(
    "Paste your code here:",
    height=250,
    placeholder="Enter your programming code..."
)

# Translate button
if st.button("🚀 Translate Code", type="primary"):

    if not source_code.strip():
        st.warning("Please enter some code first.")

    elif source_language == target_language:
        st.warning("Please select two different programming languages.")

    else:
        try:
            with st.spinner("Translating your code..."):

                translator = CodeTranslator()

                translated_code = translator.translate_code(
                    source_code,
                    source_language,
                    target_language
                )

            st.success("Code translated successfully!")

            st.subheader("Translated Code")

            st.code(
                translated_code,
                language=target_language.lower()
            )

            st.download_button(
                label="📥 Download Translated Code",
                data=translated_code,
                file_name=f"translated_code.{target_language.lower()}",
                mime="text/plain"
            )

        except Exception as e:
            st.error(f"Translation failed: {e}")
