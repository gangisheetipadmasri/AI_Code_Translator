import re
import ast
import keyword


class CodeProcessor:
    """
    Processes source code before and after AI translation.
    """

    def __init__(self):
        self.supported_languages = [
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

    # Check supported programming language
    def check_language(self, language):

        if language not in self.supported_languages:
            raise ValueError(
                f"{language} is not supported."
            )

        return True

    # Clean source code
    def clean_code(self, code):

        if not isinstance(code, str):
            raise TypeError("Code must be a string.")

        code = code.strip()

        if not code:
            raise ValueError("Please enter source code.")

        return code

    # Remove Markdown code blocks from AI response
    def extract_code(self, response):

        if not response:
            return ""

        response = response.strip()

        pattern = r"```(?:[\w#+.-]+)?\s*\n?(.*?)```"

        matches = re.findall(
            pattern,
            response,
            re.DOTALL
        )

        if matches:
            return matches[0].strip()

        return response

    # Count lines in source code
    def count_lines(self, code):

        code = self.clean_code(code)

        lines = code.splitlines()

        total_lines = len(lines)

        blank_lines = sum(
            1 for line in lines if not line.strip()
        )

        code_lines = total_lines - blank_lines

        return {
            "total_lines": total_lines,
            "code_lines": code_lines,
            "blank_lines": blank_lines
        }

    # Calculate code statistics
    def analyze_code(self, code, language):

        code = self.clean_code(code)

        self.check_language(language)

        line_details = self.count_lines(code)

        return {
            "language": language,
            "characters": len(code),
            "total_lines": line_details["total_lines"],
            "code_lines": line_details["code_lines"],
            "blank_lines": line_details["blank_lines"],
            "words": len(code.split())
        }

    # Check Python syntax
    def validate_python_code(self, code):

        try:
            ast.parse(code)

            return {
                "valid": True,
                "message": "Python syntax is correct."
            }

        except SyntaxError as error:

            return {
                "valid": False,
                "message": (
                    f"Syntax Error at line "
                    f"{error.lineno}: {error.msg}"
                )
            }

    # Get programming language file extension
    def get_file_extension(self, language):

        extensions = {
            "Python": ".py",
            "Java": ".java",
            "C": ".c",
            "C++": ".cpp",
            "JavaScript": ".js",
            "PHP": ".php",
            "C#": ".cs",
            "Go": ".go",
            "Ruby": ".rb"
        }

        self.check_language(language)

        return extensions[language]

    # Generate downloadable file name
    def generate_filename(self, language):

        extension = self.get_file_extension(language)

        return f"translated_code{extension}"


# Test code processor
if __name__ == "__main__":

    processor = CodeProcessor()

    sample_code = """
print("Hello World")
print("AI Code Translator")
"""

    print("CODE ANALYSIS")

    result = processor.analyze_code(
        sample_code,
        "Python"
    )

    for key, value in result.items():
        print(f"{key}: {value}")

    print("\nPYTHON SYNTAX CHECK")

    syntax_result = processor.validate_python_code(
        sample_code
    )

    print(syntax_result)

    print("\nFILE NAME")

    print(
        processor.generate_filename("Java")
    )
