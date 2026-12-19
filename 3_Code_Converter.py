import streamlit as st
from translator import CodeTranslator

st.set_page_config(
    page_title="AI Code Converter",
    page_icon="🔄",
    layout="wide"
)

st.title("🔄 AI Code Converter")
st.write("Convert your programming code into another language using AI.")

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

# Language selection
col1, col2 = st.columns(2)

with col1:
    source_language = st.selectbox(
        "Convert From",
        languages
    )

with col2:
    target_language = st.selectbox(
        "Convert To",
        languages,
        index=1
    )

# Code input
st.subheader("Enter Source Code")

source_code = st.text_area(
    "Paste your code:",
    height=250,
    placeholder="Enter your source code here..."
)

# Conversion button
if st.button("🔄 Convert Code", type="primary"):

    if not source_code.strip():
        st.warning("Please enter your source code.")

    elif source_language == target_language:
        st.warning("Please select different source and target languages.")

    else:
        try:
            with st.spinner("Converting your code..."):

                translator = CodeTranslator()

                converted_code = translator.translate_code(
                    source_code,
                    source_language,
                    target_language
                )

            st.success("Code converted successfully!")

            st.subheader("Converted Code")

            st.code(
                converted_code,
                language=target_language.lower()
            )

            st.download_button(
                label="📥 Download Converted Code",
                data=converted_code,
                file_name=f"converted_code.{target_language.lower()}",
                mime="text/plain"
            )

        except Exception as e:
            st.error(f"Code conversion failed: {e}")
