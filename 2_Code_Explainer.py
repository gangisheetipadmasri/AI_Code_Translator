
import streamlit as st
from translator import CodeTranslator

st.set_page_config(
    page_title="AI Code Explainer",
    page_icon="📘",
    layout="wide"
)

st.title("📘 AI Code Explainer")
st.write("Understand your programming code easily with AI.")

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

# Select programming language
language = st.selectbox(
    "Select Programming Language",
    languages
)

# Enter code
st.subheader("Enter Your Code")

code = st.text_area(
    "Paste your code here:",
    height=300,
    placeholder="Paste your programming code here..."
)

# Explanation button
if st.button("🔍 Explain Code", type="primary"):

    if not code.strip():
        st.warning("Please enter your code first.")

    else:
        try:
            with st.spinner("Analyzing your code..."):

                translator = CodeTranslator()

                prompt = f"""
                Explain the following {language} code in simple English.

                Include:
                1. Purpose of the code
                2. Explanation of each important line
                3. Functions and variables used
                4. Logic and working process
                5. Expected output
                6. Concepts used in the code

                Code:
                {code}
                """

                response = translator.client.models.generate_content(
                    model=translator.model,
                    contents=prompt
                )

                explanation = response.text

            st.success("Code explanation generated successfully!")

            st.subheader("📖 Code Explanation")
            st.markdown(explanation)

            st.download_button(
                label="📥 Download Explanation",
                data=explanation,
                file_name="code_explanation.txt",
                mime="text/plain"
            )

        except Exception as e:
            st.error(f"Explanation failed: {e}")
