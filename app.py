import streamlit as st
import os
from dotenv import load_dotenv
from google import genai

# Load API key
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

# Page configuration
st.set_page_config(
    page_title="AI Code Translator",
    page_icon="💻",
    layout="wide"
)

# Application title
st.title("💻 AI Code Translator")
st.subheader("Translate Code From One Programming Language to Another")

st.write(
    "This application uses Google Gemini AI "
    "to translate programming code easily."
)

# Sidebar
st.sidebar.title("Project Menu")

st.sidebar.info(
    "AI Code Translator\n\n"
    "Convert code between programming languages."
)

# Programming languages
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

# Input section
st.header("1. Enter Your Source Code")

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

source_code = st.text_area(
    "Enter Your Code Here",
    height=250,
    placeholder="Enter your programming code..."
)

# Translation function
def translate_code(code, source, target):

    if not API_KEY:
        st.error("Gemini API key not found. Please configure your .env file.")
        return None

    try:
        client = genai.Client(api_key=API_KEY)

        prompt = f"""
        You are an expert programming code translator.

        Translate the following {source} code into {target}.

        Requirements:
        1. Generate correct and executable code.
        2. Preserve the original functionality.
        3. Use proper syntax and indentation.
        4. Do not change the program logic.
        5. Return only the translated code.

        Source Code:
        {code}
        """

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        return response.text

    except Exception as e:
        st.error(f"Translation failed: {e}")
        return None


# Translate button
if st.button("🚀 Translate Code", type="primary"):

    if not source_code.strip():
        st.warning("Please enter your source code.")

    elif source_language == target_language:
        st.warning("Please select two different programming languages.")

    else:
        with st.spinner("AI is translating your code..."):

            translated_code = translate_code(
                source_code,
                source_language,
                target_language
            )

        if translated_code:
            st.session_state["translated_code"] = translated_code

# Output section
st.header("2. Translated Code")

if "translated_code" in st.session_state:

    st.code(
        st.session_state["translated_code"],
        language=st.session_state.get(
            "target_language", "text"
        ).lower()
    )

    st.download_button(
        label="⬇️ Download Translated Code",
        data=st.session_state["translated_code"],
        file_name="translated_code.txt",
        mime="text/plain"
    )

else:
    st.info("Your translated code will appear here.")

# Footer
st.divider()
st.caption("AI Code Translator | Powered by Google Gemini AI")
